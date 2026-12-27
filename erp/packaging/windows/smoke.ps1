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
    $arguments = @('/S')
    if ($Executable -eq $Installer) { $arguments += '/UPLINK=https://localhost:8843' }
    $process = Start-Process -FilePath $Executable -ArgumentList $arguments -PassThru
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
# Exercise actual CSRF wizard pairing against a migrated, TLS-verified disposable cloud.
$servicePids = @{}
foreach ($name in @('BrainStoreAgencyWeb','BrainStoreAgencySync')) {
    $servicePids[$name] = (Get-CimInstance Win32_Service -Filter "Name='$name'").ProcessId
}
& python "$PSScriptRoot\qualify_paired_tls.py" --instance $data --report "$Installer.paired-tls-http.json" --installer $Installer
if ($LASTEXITCODE) { throw 'Actual paired TLS/employee HTTP qualification failed' }
Start-Sleep -Seconds 40
foreach ($name in @('BrainStoreAgencyWeb','BrainStoreAgencySync')) {
    $service = Get-CimInstance Win32_Service -Filter "Name='$name'"
    if ($service.State -ne 'Running' -or $service.ProcessId -ne $servicePids[$name]) {
        throw "Service lost supervision after configuration transition: $name"
    }
}
$login = Invoke-WebRequest 'http://localhost:8790/connexion/' -TimeoutSec 10
if ($login.StatusCode -ne 200) { throw 'Login unavailable after configuration transition' }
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
# The cleaner must leave nothing behind, so a fresh install and pairing can follow.
Invoke-SilentInstaller (Join-Path $PSScriptRoot 'BrainStore-Agency-Cleanup.exe')
if ((Test-Path "$env:ProgramFiles\BrainStore") -or (Test-Path "$env:ProgramData\BrainStore") -or @(Get-Service 'BrainStore*' -ErrorAction SilentlyContinue).Count -or
    @(Get-NetFirewallRule -DisplayName 'BrainStore Agency (local network)' -ErrorAction SilentlyContinue).Count) {
    throw 'Cleaner left BrainStore files, services or firewall rule behind'
}
@{ installed=$true; health=$true; privateVirtualServiceIdentities=$true; localWizard=$true;
   desktopShortcut=$true; pairedTlsEmployeeHttp=$true; supervisedReadyRestart=$true; serviceRestart=$true; silentReinstallRefusal=$true; uninstallPreservedData=$true; cleanerRemovedEverything=$true;
   actualReboot='not-tested'; pairedBusinessJourneys='employee-http-booking-read-only'; browserVisual='not-tested'; LAN='not-tested' } | ConvertTo-Json |
    Set-Content "$Installer.windows-smoke.json"

# Publish the measured lifecycle result only after every check above succeeds.
$manifestPath = "$Installer.manifest.json"
$manifest = Get-Content -Raw $manifestPath | ConvertFrom-Json
$manifest.windowsQualification = 'installed-service-lifecycle-passed'
$manifest | ConvertTo-Json -Depth 8 | Set-Content $manifestPath
