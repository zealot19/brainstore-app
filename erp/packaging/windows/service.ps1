# Elevated install/remove only. Runtime processes use passwordless virtual accounts.
param([ValidateSet('Install','Remove')][string]$Action,
      [string]$AppDir = "$env:ProgramFiles\BrainStore\Agency")
$ErrorActionPreference = 'Stop'
$data = "$env:ProgramData\BrainStore\Agency"
$names = @('BrainStoreAgencyWeb', 'BrainStoreAgencySync')
function Invoke-Sc([string[]]$Arguments) {
    & sc.exe @Arguments
    if ($LASTEXITCODE -ne 0) { throw 'Windows service operation failed' }
}
if ($Action -eq 'Remove') {
    foreach ($name in ($names + @('BrainStoreDatabase'))) {
        if (Get-Service $name -ErrorAction SilentlyContinue) {
            Stop-Service $name -Force
            Invoke-Sc -Arguments @('delete', $name)
        }
    }
    # Persistent database files, queues, keys and media deliberately survive removal.
    exit 0
}
# Created by the integrated setup/provisioning flow only after database role,
# backup, schema and local authorization checks have succeeded.
if (-not (Test-Path "$data\instance.json")) {
    throw 'Runtime provisioning integration required; installation cannot activate services.'
}
$instance = Get-Content -Raw "$data\instance.json" | ConvertFrom-Json
if ($instance.format -ne 'brainstore-agency-instance/1' -or -not $instance.setup_complete) {
    throw 'Agency host provisioning is incomplete; services cannot activate.'
}
foreach ($mode in @('web','sync')) {
    $name = 'BrainStoreAgency' + (Get-Culture).TextInfo.ToTitleCase($mode)
    if (Get-Service $name -ErrorAction SilentlyContinue) {
        throw 'Existing installation requires the runtime backup/update gate before replacement.'
    }
    $binary = '"' + $AppDir + '\BrainStoreAgency.exe" --service ' + $mode
    # CIM keeps the executable's embedded quotes intact on Windows PowerShell 5.1.
    $created = Invoke-CimMethod -ClassName Win32_Service -MethodName Create -Arguments @{
        Name = $name; DisplayName = $name; PathName = $binary
        ServiceType = [byte]16; ErrorControl = [byte]1; StartMode = 'Automatic'
        DesktopInteract = $false; StartName = "NT SERVICE\$name"; StartPassword = ''
        ServiceDependencies = [string[]]@('BrainStoreDatabase')
    }
    if ($created.ReturnValue -ne 0) { throw "Windows service creation failed with code $($created.ReturnValue)" }
    $registered = Get-CimInstance Win32_Service -Filter "Name='$name'"
    if ($registered.PathName -cne $binary) { throw 'Service executable quoting was not preserved' }
    Invoke-Sc -Arguments @('sidtype', $name, 'unrestricted')
    & icacls.exe $data /grant "NT SERVICE\${name}:(OI)(CI)M"
    if ($LASTEXITCODE -ne 0) { throw 'Data ACL failed' }
    Invoke-Sc -Arguments @('failure', $name, 'reset=', '86400', 'actions=', 'restart/5000/restart/30000/restart/60000')
}
foreach ($name in $names) { Start-Service $name }
