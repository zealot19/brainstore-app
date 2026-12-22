# Destructive only to this disposable hosted CI installation; never run on an agency server.
param([Parameter(Mandatory)][string]$Installer)
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
if (-not $IsWindows -or $env:GITHUB_ACTIONS -ne 'true' -or $env:RUNNER_ENVIRONMENT -ne 'github-hosted') {
    throw 'Installer smoke qualification requires a disposable GitHub-hosted Windows runner'
}
$app = "$env:ProgramFiles\BrainStore\Agency"
$data = "$env:ProgramData\BrainStore\Agency"
$db = "$env:ProgramData\BrainStore\AgencyDatabase\data"
if ((Test-Path $app) -or (Test-Path $data) -or (Test-Path $db)) { throw 'Smoke runner must start without an agency installation' }
function Invoke-SilentInstaller([string]$Executable, [switch]$ExpectFailure) {
    $process = Start-Process -FilePath $Executable -ArgumentList '/S' -PassThru
    if (-not $process.WaitForExit(600000)) {
        & taskkill.exe /PID $process.Id /T /F | Out-Null
        throw 'Silent installer exceeded the ten minute qualification limit'
    }
    if ($ExpectFailure) {
        if ($process.ExitCode -eq 0) { throw 'Expected installer refusal returned success' }
        return
    }
    if ($process.ExitCode -ne 0) {
        $diagnostic = Join-Path $app 'setup-failure.log'
        if (Test-Path $diagnostic) {
            Copy-Item $diagnostic "$Installer.setup-failure.txt"
            Get-Content $diagnostic | Write-Host
        }
        throw "Silent installer returned $($process.ExitCode)"
    }
}
Invoke-SilentInstaller $Installer
& "$app\BrainStoreAgency.exe" health --data-dir $data
if ($LASTEXITCODE) { throw 'Installed runtime health failed' }
foreach ($name in @('BrainStoreDatabase','BrainStoreAgencyWeb','BrainStoreAgencySync')) {
    $service = Get-CimInstance Win32_Service -Filter "Name='$name'"
    if (-not $service -or $service.StartMode -ne 'Auto' -or $service.StartName -ne "NT SERVICE\$name") {
        throw "Unexpected service identity/startup for $name"
    }
}
$response = $null
for ($attempt = 0; $attempt -lt 30; $attempt++) {
    try { $response = Invoke-WebRequest 'http://localhost:8790/setup/' -TimeoutSec 5; break }
    catch { Start-Sleep -Seconds 1 }
}
if (-not $response -or $response.StatusCode -ne 200 -or $response.Content -notmatch 'Brainstore') { throw 'Installed local wizard unavailable' }
if (-not (Test-Path "$env:PUBLIC\Desktop\Brainstore.url")) { throw 'Desktop browser shortcut missing' }
# Exercise the configuration transition without inventing a license or pairing.
# This fixture creates no login-capable employee and business access must stay locked.
$servicePids = @{}
foreach ($name in @('BrainStoreAgencyWeb','BrainStoreAgencySync')) {
    $servicePids[$name] = (Get-CimInstance Win32_Service -Filter "Name='$name'").ProcessId
}
& python "$PSScriptRoot\qualify_ready_restart.py" $data
if ($LASTEXITCODE) { throw 'Synthetic readiness fixture failed' }
Start-Sleep -Seconds 40
foreach ($name in @('BrainStoreAgencyWeb','BrainStoreAgencySync')) {
    $service = Get-CimInstance Win32_Service -Filter "Name='$name'"
    if ($service.State -ne 'Running' -or $service.ProcessId -ne $servicePids[$name]) {
        throw "Service lost supervision after configuration transition: $name"
    }
}
$login = Invoke-WebRequest 'http://localhost:8790/connexion/' -TimeoutSec 10
if ($login.StatusCode -ne 200) { throw 'Login unavailable after configuration transition' }
$locked = Invoke-WebRequest 'http://localhost:8790/administration/' -SkipHttpErrorCheck -TimeoutSec 10
if ($locked.StatusCode -ne 423) { throw 'Synthetic READY without a licence must remain locked' }
Restart-Service BrainStoreAgencyWeb
Start-Sleep -Seconds 3
& "$app\BrainStoreAgency.exe" health --data-dir $data
if ($LASTEXITCODE) { throw 'Runtime unhealthy after service restart' }
$identityDigest = (Get-FileHash "$data\instance.json").Hash
Invoke-SilentInstaller -Executable $Installer -ExpectFailure
if ((Get-FileHash "$data\instance.json").Hash -ne $identityDigest) { throw 'Refused reinstallation changed instance identity' }
Invoke-SilentInstaller "$app\Uninstall.exe"
Start-Sleep -Seconds 3
if (-not (Test-Path "$data\instance.json") -or -not (Test-Path "$db\PG_VERSION")) { throw 'Uninstall did not preserve private instance/database files' }
@{ installed=$true; health=$true; privateVirtualServiceIdentities=$true; localWizard=$true;
   desktopShortcut=$true; syntheticReadyRestart=$true; serviceRestart=$true; silentReinstallRefusal=$true; uninstallPreservedData=$true;
   actualReboot='not-tested'; pairedBusinessJourneys='not-tested' } | ConvertTo-Json |
    Set-Content "$Installer.windows-smoke.json"

# Publish the measured lifecycle result only after every check above succeeds.
$manifestPath = "$Installer.manifest.json"
$manifest = Get-Content -Raw $manifestPath | ConvertFrom-Json
$manifest.windowsQualification = 'installed-service-lifecycle-passed'
$manifest | ConvertTo-Json -Depth 8 | Set-Content $manifestPath
