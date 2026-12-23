# Windows agency internal packaging candidate

The universal internal installer prompts for the organization's HTTPS origin during
elevated Windows setup. The local browser completes software licensing and one-use
agency pairing. Build once for all agency origins; deployment requires a reachable
BrainStore cloud service with a valid TLS certificate.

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
- NSIS 3.12.0 is installed explicitly through its versioned Chocolatey package.
  Its actual version is retained beside the artifact. Runner-image variation
  remains a reproducibility consideration.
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
The runtime implementation is in `apps/agency/runtime_setup.py`. Native Windows
provisioning passed in the run above. Service activation checks the instance
format and successful host provisioning flag.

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
or expose signing secrets. The current Windows CI evidence covers fresh install,
private virtual service identities, auto-start configuration, the local setup
page and shortcut, controlled restart after a synthetic READY transition,
manual service restart, reinstall refusal, and uninstall preserving private data.
Actual reboot, a clean customer machine, and real paired employee workflows
remain untested.

The desktop `Brainstore.url` opens `http://localhost:8790/`. Silent installation accepts the public address via `/S /UPLINK=https://erp.example.com`.
Provide the software licence and synchronization token in the local setup form.
The runtime protects raw PostgreSQL storage in the sibling `AgencyDatabase`
directory, outside the app-service-writable `Agency` instance root. Waitress
starts on loopback until READY. On atomic instance changes, managed workers
request a controlled restart while the same Windows service host supervises
the successor process.
A private backup ZIP includes a PostgreSQL dump and instance recovery files;
it contains credentials and must remain protected. Its live snapshot is not
a substitute for an exercised restore or a fenced upgrade backup.


## Download and verification

The qualified artifact contains the installer, `.sha256`, build manifest,
dependency and tool versions, and `.windows-smoke.json`. Check the executable
hash against both the sidecar and manifest before a disposable installation.
The universal manifest records `universal-install-time-uplink`. Use the
source-labelled hash in the current [continuation record](../../CONTINUE-HERE.md).
Production installation, upgrade/repair, full offline financial
reconciliation, LAN/TLS provisioning and final independent review are still
release gates. The runtime is bundled: operators do not install Python or Node
manually or provide GitHub repository credentials in the activation wizard.
