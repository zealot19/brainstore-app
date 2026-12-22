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
$process = Start-Process -FilePath $Installer -ArgumentList '/S' -Wait -PassThru
if ($process.ExitCode -ne 0) { throw "Installer returned $($process.ExitCode)" }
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
Restart-Service BrainStoreAgencyWeb
Start-Sleep -Seconds 3
& "$app\BrainStoreAgency.exe" health --data-dir $data
if ($LASTEXITCODE) { throw 'Runtime unhealthy after service restart' }
$process = Start-Process -FilePath "$app\Uninstall.exe" -ArgumentList '/S' -Wait -PassThru
if ($process.ExitCode -ne 0) { throw "Uninstaller returned $($process.ExitCode)" }
Start-Sleep -Seconds 3
if (-not (Test-Path "$data\instance.json") -or -not (Test-Path "$db\PG_VERSION")) { throw 'Uninstall did not preserve private instance/database files' }
@{ installed=$true; health=$true; privateVirtualServiceIdentities=$true; localWizard=$true;
   desktopShortcut=$true; serviceRestart=$true; uninstallPreservedData=$true;
   actualReboot='not-tested'; pairedBusinessJourneys='not-tested' } | ConvertTo-Json |
    Set-Content "$Installer.windows-smoke.json"
