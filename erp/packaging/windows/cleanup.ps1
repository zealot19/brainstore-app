# Removes every trace of a BrainStore agency installation so the PC can be
# reinstalled and paired again. Local data that was not synchronized is lost.
$ErrorActionPreference = 'Continue'
# The cleaner is a 32-bit program: ProgramW6432 is the real 64-bit Program Files.
$programFiles = if ($env:ProgramW6432) { $env:ProgramW6432 } else { $env:ProgramFiles }
$program = Join-Path $programFiles 'BrainStore'
$data = Join-Path $env:ProgramData 'BrainStore'
$firewallRule = 'BrainStore Agency (local network)'

function Step($text) { Write-Output "== $text" }

Step 'Stopping BrainStore services'
$services = @(Get-Service 'BrainStore*' -ErrorAction SilentlyContinue)
# Web and sync first: they depend on the database service.
$services | Sort-Object { $_.Name -eq 'BrainStoreDatabase' } | ForEach-Object {
    Stop-Service $_.Name -Force -ErrorAction SilentlyContinue
}
Start-Sleep -Seconds 3

Step 'Stopping BrainStore programs still running'
Get-Process -ErrorAction SilentlyContinue | Where-Object {
    $_.Path -and ($_.Path.StartsWith($program, 'OrdinalIgnoreCase') -or $_.Path.StartsWith($data, 'OrdinalIgnoreCase'))
} | ForEach-Object { Write-Output "   $($_.ProcessName) ($($_.Id))"; Stop-Process -Id $_.Id -Force -ErrorAction SilentlyContinue }

Step 'Removing BrainStore services'
$services | ForEach-Object { & sc.exe delete $_.Name | Out-Null; Write-Output "   $($_.Name)" }

Step 'Removing the local network firewall rule'
Get-NetFirewallRule -DisplayName $firewallRule -ErrorAction SilentlyContinue | Remove-NetFirewallRule

Step 'Deleting the program, the agency data and the shortcuts'
$targets = @(
    $program, $data,
    (Join-Path $env:ProgramData 'Microsoft\Windows\Start Menu\Programs\BrainStore Agency'),
    (Join-Path $env:PUBLIC 'Desktop\Brainstore.url'),
    (Join-Path ([Environment]::GetFolderPath('Desktop')) 'Brainstore.url')
)
foreach ($target in $targets) {
    for ($attempt = 1; $attempt -le 5 -and (Test-Path -LiteralPath $target); $attempt++) {
        Remove-Item -LiteralPath $target -Recurse -Force -ErrorAction SilentlyContinue
        if (Test-Path -LiteralPath $target) { Start-Sleep -Seconds 2 }
    }
}

Step 'Checking'
$left = @($targets | Where-Object { Test-Path -LiteralPath $_ })
$leftServices = @(Get-Service 'BrainStore*' -ErrorAction SilentlyContinue)
$left | ForEach-Object { Write-Output "   Still present: $_" }
$leftServices | ForEach-Object { Write-Output "   Service still present: $($_.Name)" }
if ($left.Count -or $leftServices.Count) {
    Write-Output 'Some items could not be removed. Restart the PC and run the cleaner again.'
    exit 1
}
Write-Output 'BrainStore agency removed. You can now run the installer again.'
exit 0
