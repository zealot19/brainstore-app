# Windows agency internal packaging candidate

This is build infrastructure, not a qualified installer release. No Windows executable
has been built or installed by the portable checks. Do not dispatch the workflow
until the integrated runtime provisioning command has been reviewed. Unsigned
output is explicitly labelled **unsigned internal** and is not a public release.

## Build inputs and provenance

- Python 3.14.11 x64, pinned by the Windows workflow; PyPI wheel contents are pinned
  in `packaging/windows/requirements-win64.lock`. The lock is generated from
  downloaded Windows wheels, not fabricated hashes. A real Windows `pip check`
  is required because cross-platform resolution evaluates some host markers.
- `requirements.in` records the direct resolution inputs. Update via a reviewed
  new Windows wheel resolution; hash every downloaded wheel and run a Windows
  clean environment install with `--require-hashes` before accepting the update.
- PostgreSQL 17.12-1 Windows x64 binary ZIP, from the distribution linked by
  [postgresql.org](https://www.postgresql.org/download/windows/) and
  [EDB binaries](https://www.enterprisedb.com/download-postgresql-binaries).
  The [vendor SHA-256 sidecar](https://get.enterprisedb.com/postgresql/postgresql-17.12-1-windows-x64-binaries.zip.sha256)
  retrieved 2026-12-21 is
  `a2cd8a774389347b70be7748ac4a37ef43cb6ee539c5fc3e85ae264b15e4a04c`.
  The build verifies the archive against that recorded digest before extraction.
- NSIS comes from the Windows runner image. Record its actual version in build
  evidence; reproducibility across runner-image revisions is a remaining gate.
  No runtime/company keys, `.env`, development `var`, database or uploaded media
  are included. PyInstaller takes code/templates/migrations/locales and a fresh
  collectstatic output through an explicit allowlist.

## Agreed runtime interface

The frozen executable forwards ordinary arguments to `apps.agency.runtime`.
Setup is elevated and invokes:

```text
BrainStoreAgency.exe setup --initialize --postgres-bin "C:\Program Files\BrainStore\Agency\postgresql\bin" --data-dir "C:\ProgramData\BrainStore\Agency" --non-interactive
```

The runtime must initialize PostgreSQL, create a private ordinary application
role, configure the `BrainStoreDatabase` virtual-account service, restrict instance
secrets with Windows ACLs, and set `setup_complete` in `instance.json` after successful checks.
The runtime implementation is in `apps/agency/runtime_setup.py`; its native
Windows provisioning is implemented but has not been executed here. Service
activation checks the instance format and successful host provisioning flag.

The web and sync SCM services run as separate passwordless virtual service accounts
`NT SERVICE\BrainStoreAgencyWeb` and `NT SERVICE\BrainStoreAgencySync`. Both need
Modify access to the private instance root; the runtime must remove inherited
unprivileged read access and retain SYSTEM/Administrators access. PostgreSQL must
not run as LocalSystem or as either app account. Each service runs its mode with
`--data-dir` and `BRAINSTORE_AGENCY_DATA_DIR`. Frozen static assets are at
`sys._MEIPASS/staticfiles`; runtime must use that packaged location.

Application files are fixed under Program Files. Uninstall stops/removes only
web/sync/database service registrations and code/shortcuts, preserving all
ProgramData database files and other instance data. Administrators use a separate controlled retention procedure for
any later data removal. A reinstall, update or repair currently refuses to
overwrite existing binaries: automatic upgrade is blocked until the runtime
backup/fencing/schema-compatibility and rollback path is integrated and witnessed.

## Required Windows evidence

Run on a disposable supported Windows VM with paths containing spaces. Save OS,
Python, NSIS, dependency versions, git revision, workflow URL, installer hash,
manifest, service identities/ACLs and sanitized logs. Verify fresh offline setup,
paired/unpaired local access, database/application service separation, restart and
reboot recovery, graceful queue persistence, local backup, interrupted provisioning,
service/port/disk conflicts, upgrade/repair refusal and data preservation on uninstall.
A full update/repair implementation and tested restore are release blockers.
Exercise multiuser LAN and printing on representative hardware. Signing is a
separate protected release pipeline gate; this workflow does not publish releases
or expose signing secrets. No Windows CI build or VM evidence exists yet.

The desktop `Brainstore.url` opens `http://localhost:8790/`. Release builds
require the approved HTTPS uplink from Actions variable `BRAINSTORE_UPLINK_URL`,
bundled as public `release.json`; this is not an extra operator wizard field.
The runtime protects raw PostgreSQL storage in the sibling `AgencyDatabase`
directory, outside the app-service-writable `Agency` instance root. Waitress
starts on loopback until READY and re-executes on atomic instance changes.
A private backup ZIP includes a PostgreSQL dump and instance recovery files;
it contains credentials and must remain protected. Its live snapshot is not
a substitute for an exercised restore or a fenced upgrade backup.

The first native runner attempt rejected Python 3.12.12 because the official
setup-python manifest supplies no Windows artifact for that patch. The candidate
now uses available Windows Python 3.14.11, with all27 dependency versions unchanged
and replacement wheel hashes verified for its ABI. This matches the development
minor version; actual Windows build and lifecycle results remain the acceptance gate.

Windows build verification (2026-12-22): the first runner rejected unavailable Python 3.12.12; the build now pins available CPython 3.14.11 and its matching wheel hashes. The next runner exposed qrcode's Windows-only colorama dependency. The lock now includes colorama 0.4.6 and all 28 downloaded wheel metadata dependencies were checked against a Windows CPython 3.14 environment. Native installer qualification remains pending until the Windows workflow succeeds.

The Windows runner now installs NSIS 3.12.0 explicitly through its versioned Chocolatey package; compiler availability is checked before freezing. Run 50940996183 passed hashed dependency installation, pip check, and static collection, then identified the missing compiler.

Run 50942439424 successfully froze the application and verified the official PostgreSQL archive digest. Payload validation then rejected bundled pgAdmin development files. Packaging now stages only PostgreSQL bin/lib/share/doc and root legal notices; pgAdmin is excluded. Traversal and existing-destination refusal are covered by portable tests.
