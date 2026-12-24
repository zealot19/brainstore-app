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
$firewallRule = 'BrainStore Agency (local network)'
if ($Action -eq 'Remove') {
    Get-NetFirewallRule -DisplayName $firewallRule -ErrorAction SilentlyContinue | Remove-NetFirewallRule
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
# Branch server: the other computers of the branch reach it on private/domain networks only.
if ($instance.lan) {
    Get-NetFirewallRule -DisplayName $firewallRule -ErrorAction SilentlyContinue | Remove-NetFirewallRule
    $port = if ($instance.port) { [int]$instance.port } else { 8790 }
    New-NetFirewallRule -DisplayName $firewallRule -Direction Inbound -Action Allow -Protocol TCP -LocalPort $port `
        -Profile Private,Domain | Out-Null
}
$stagingAccount = ([System.Security.Principal.SecurityIdentifier]'S-1-5-19').Translate([System.Security.Principal.NTAccount]).Value
foreach ($mode in @('web','sync')) {
    $name = 'BrainStoreAgency' + (Get-Culture).TextInfo.ToTitleCase($mode)
    if (Get-Service $name -ErrorAction SilentlyContinue) {
        throw 'Existing installation requires the runtime backup/update gate before replacement.'
    }
    $binary = '"' + $AppDir + '\BrainStoreAgency.exe" --service ' + $mode
    # CIM keeps the executable's embedded quotes intact on Windows PowerShell 5.1.
    $created = Invoke-CimMethod -ClassName Win32_Service -MethodName Create -Arguments @{
        Name = $name; DisplayName = $name; PathName = $binary
        ServiceType = [byte]16; ErrorControl = [byte]1; StartMode = 'Manual'
        DesktopInteract = $false; StartName = $stagingAccount; StartPassword = ''
        ServiceDependencies = [string[]]@('BrainStoreDatabase')
    }
    if ($created.ReturnValue -ne 0) { throw "Windows service creation failed with code $($created.ReturnValue)" }
    # Resolve the virtual account only after its service/SID has been registered.
    # The intermediate LocalService registration is manual and is never started.
    Invoke-Sc -Arguments @('sidtype', $name, 'unrestricted')
    Invoke-Sc -Arguments @('config', $name, 'obj=', "NT SERVICE\$name")
    $registered = Get-CimInstance Win32_Service -Filter "Name='$name'"
    if ($registered.PathName -cne $binary) { throw 'Service executable quoting was not preserved' }
    if ($registered.StartName -ne "NT SERVICE\$name") { throw 'Dedicated service identity was not assigned' }
    & icacls.exe $data /grant "NT SERVICE\${name}:(OI)(CI)M"
    if ($LASTEXITCODE -ne 0) { throw 'Data ACL failed' }
    Invoke-Sc -Arguments @('failure', $name, 'reset=', '86400', 'actions=', 'restart/5000/restart/30000/restart/60000')
    Invoke-Sc -Arguments @('failureflag', $name, '1')
    Invoke-Sc -Arguments @('config', $name, 'start=', 'auto')
}
foreach ($name in $names) { Start-Service $name }
