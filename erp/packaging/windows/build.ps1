param([Parameter(Mandatory)][ValidatePattern('^[0-9]+\.[0-9]+\.[0-9]+$')][string]$Version,
      [Parameter(Mandatory)][string]$RequirementsLock,
      [uri]$UplinkBaseUrl,
      [Parameter(Mandatory)][uri]$PostgresUrl,
      [Parameter(Mandatory)][ValidatePattern('^[a-fA-F0-9]{64}$')][string]$PostgresSha256)
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
if (-not $IsWindows) { throw 'Windows build required' }
if ($PostgresUrl.Scheme -ne 'https' -or $PostgresUrl.Host -ne 'get.enterprisedb.com' -or
    $PostgresUrl.AbsolutePath -notmatch '^/postgresql/postgresql-[0-9.]+-[0-9]+-windows-x64-binaries.zip$') {
    throw 'Use the approved versioned PostgreSQL Windows binary distribution linked by postgresql.org'
}
if ($UplinkBaseUrl -and ($UplinkBaseUrl.Scheme -ne 'https' -or $UplinkBaseUrl.UserInfo -or $UplinkBaseUrl.Query -or $UplinkBaseUrl.Fragment)) { throw 'Approved HTTPS uplink release URL required' }
$erp = (Resolve-Path "$PSScriptRoot\..\..").Path
Push-Location $erp
try {
    # Lock must include all transitive runtime and build dependencies and artifact hashes.
    python -m pip install --require-hashes -r $RequirementsLock
    if ($LASTEXITCODE) { throw 'Hashed dependency installation failed' }
    if (-not (Test-Path 'staticfiles')) { throw 'Offline collectstatic output required' }
    python -m PyInstaller --clean --noconfirm packaging/windows/agency.spec
    if ($LASTEXITCODE) { throw 'Freeze failed' }
    & ./dist/BrainStoreAgency/BrainStoreAgency.exe --check-password-backend
    if ($LASTEXITCODE) { throw 'Frozen password backend check failed' }
    $archive = Join-Path $env:RUNNER_TEMP 'brainstore-approved-postgres.zip'
    Invoke-WebRequest $PostgresUrl -OutFile $archive
    if ((Get-FileHash $archive -Algorithm SHA256).Hash -ne $PostgresSha256) { throw 'PostgreSQL digest mismatch' }
    # Ship the database server, libraries, catalogues and documentation only.
    # pgAdmin is a separate desktop product with its own Python/Node development tree.
    python packaging/windows/stage_postgres.py $archive dist/BrainStoreAgency/postgresql
    if ($LASTEXITCODE) { throw 'PostgreSQL server staging failed' }
    @{ version=$Version; uplink_base_url=$(if ($UplinkBaseUrl) { $UplinkBaseUrl.AbsoluteUri } else { '' }) } | ConvertTo-Json | Set-Content dist/BrainStoreAgency/release.json
    Copy-Item packaging/windows/service.ps1 dist/BrainStoreAgency/
    python packaging/windows/validate_package.py dist/BrainStoreAgency
    if ($LASTEXITCODE) { throw 'Payload rejected' }
    $configurationFlag = @()
    if ($UplinkBaseUrl) { $configurationFlag += '/DRELEASE_CONFIGURED' }
    & makensis @configurationFlag "/DVERSION=$Version" "/DPAYLOAD=$erp\dist\BrainStoreAgency" packaging/windows/installer.nsi
    if ($LASTEXITCODE) { throw 'NSIS failed' }
    $suffix = if ($UplinkBaseUrl) { '' } else { '-unconfigured' }
    $artifact = "packaging/windows/BrainStore-Agency-Setup-$Version-win64-unsigned-internal$suffix.exe"
    python -m pip freeze --all | Set-Content "$artifact.dependencies.txt"
    python --version | Set-Content "$artifact.python.txt"
    & makensis /VERSION | Set-Content "$artifact.nsis.txt"
    $digest = (Get-FileHash $artifact -Algorithm SHA256).Hash.ToLowerInvariant()
    "$digest  $(Split-Path $artifact -Leaf)" | Set-Content "$artifact.sha256"
    @{ version=$Version; sourceRevision=(& git rev-parse HEAD); postgresUrl=$PostgresUrl.AbsoluteUri;
       postgresSha256=$PostgresSha256; requirementsSha256=(Get-FileHash $RequirementsLock).Hash;
       artifactSha256=$digest; signing='unsigned-internal'; configuration=$(if ($UplinkBaseUrl) { 'configured' } else { 'unconfigured-activation-blocked' }); windowsQualification='pending' } |
       ConvertTo-Json | Set-Content "$artifact.manifest.json"
} finally { Pop-Location }
