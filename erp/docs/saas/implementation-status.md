# SaaS and agency installation implementation status

Updated: 21 December 2026. Feature branch: `codex/saas-agency-installer-20261221`.

## Database foundation checkpoint

Implemented an explicit company database context, ORM router, transaction and
connection helpers, task-local audit identity, and central tenant directory.
Existing services now select the transaction connection through the same scope
as their ORM queries. The directory uses scalar company/owner UUID references.

`SAAS_ENABLED` defaults to false. Existing standalone installations continue to
use their default database. Enabling SaaS requires the subsequent provisioning,
request routing and storage checkpoints; this foundation alone is not a SaaS
deployment and must not be enabled on an existing production instance.

Focused checks cover separate database commits/rollbacks, existing numbering,
commit callbacks, concurrent async identity, rejected foreign model instances,
missing company contexts and control/operational separation. At this checkpoint
28 focused foundation checks pass and Django reports no migration drift.
The complete compatibility run collected 731 cases: 727 passed and four
PostgreSQL-only checks skipped. The migration-enabled directory check passed.

The pre-change baseline was 706 passed and four PostgreSQL-only checks skipped
(710 total). This is not evidence of PostgreSQL contention or Windows behavior.

## Company URL and session checkpoint

Company resolution now precedes sessions/authentication. Ready directory entries
must point to a configured, matching physical database. Unknown, suspended and
misconfigured companies cannot fall back to the control database. Cookies and
shared caches use company-specific namespaces; browser cookies have the company
path. Navigation, reset links, MFA return destinations, lock/unlock, notifications
and legacy action redirects retain the company URL. Streaming iteration restores
the selected scope for each chunk and resets it before returning to the caller.
The control URL configuration contains authentication and platform routes only.

44 focused tenancy checks pass, including actual login/logout into two company
databases using the same username and cross-company CSRF rejection. A fresh
150-case IAM/UI compatibility run passes, along with 30 JavaScript checks.
The subsequent provisioning checkpoint adds the platform interface.
This checkpoint does not enable SaaS on the existing demo.

## Cameroon configuration checkpoint

The versioned Cameroon pack supplies XAF, Africa/Douala, French by default,
English availability, +237 and nine national digits. Company phone settings are
editable in regional settings. Applying the same pack preserves overrides and
existing payroll rule versions. Existing records are not rewritten on adoption.
New company country-mode HR seeds omit driver rotation and a mutual scheme;
those remain deliberate company choices. Payroll reference values require review
and the HR settings page displays that requirement.

Shared contact rules cover common forms (including HR phone1/phone2), import
preview/execution, customer/ticket entry and baggage/parcel registration. Invalid
new numbers return field errors; unchanged historical numbers survive unrelated
edits. International contacts accept their explicit international prefix.
Older company-settings submissions preserve omitted new phone settings.

30 country/core configuration checks pass. The broader country, core, HR,
import, ticket and courier selection passed 146 checks before the final HTTP
error-handling additions. The completed full suite collected 781 checks:
777 passed and four PostgreSQL-only checks skipped.
The migration-enabled country setup check passed and Django reports no drift.

## Company provisioning and handover checkpoint

A General Administrator initializes a new control database and manages company
creation through `/platform/`. Resumable worker jobs prepare physically separate
databases, versioned Cameroon references and inactive designated owners. Stable
identities and readiness checks survive interrupted schema acknowledgements.
Retries do not reset activated passwords. Commercial module requests retain the
existing signed-licence activation requirements.

Private one-use invitations let owners choose their own password. The proof
travels in the URL fragment and a sensitive POST field; responses prohibit
caching. Local activation receipts prevent password-reset replay even after a
lost central acknowledgement. Confirmation fields are redacted from audit.
The account then follows the existing MFA enrollment flow.

The General Administrator browser journey created Amour Mezam, waited for READY,
issued an invitation, activated its owner, completed MFA and opened the company
Administration dashboard under `/amour-mezam/`. A browser-discovered referrer
policy failure was reproduced and corrected with CSRF protection kept enabled.
The compact two-column company form was checked in dark mode.

128 focused tenancy/institution/MFA/initialization checks pass, followed by 27
fresh activation/context checks. The earlier clean-process physical SQLite test
passed initialization, two-company provisioning, interrupted-schema recovery,
owner activation and fresh-process authentication. A deliberately misplaced
foreign-company file was rejected without changing its checksum. The actual
PostgreSQL 18.6 test passed with a separate ordinary control role and two ordinary
company roles/databases: own-company reads/writes work, no privileged role flags
or inherited memberships exist, public-schema creation is denied, and actual
connections to the other company and control databases are refused. This is
provisioning/permission evidence, not yet a contention test. Windows evidence
remains pending.

See [company onboarding](company-onboarding.md) for task-based operator and
administrator instructions.

## Company ownership and support checkpoint

Company-scoped IAM forms and services protect the designated administrator.
Creating a second super administrator, directly demoting the owner and allowing
ordinary account editors to change the owner's credentials are refused. An
explicit password-confirmed transfer atomically changes the owner, removes the
former holder's profiles, closes both users' sessions and records a local audit
and recoverable directory receipt. Delayed acknowledgements publish the current
owner and cannot restore an earlier holder. The platform page displays that
current local owner rather than the initial provisioning recipient.

General Administrator support uses a separate technical identity with no usable
password and no owner flag. Entry is explicit, one-use and time limited (30
minutes by default, at most 60). Every request rechecks company/session identity,
expiry, revocation, General Administrator authority and source MFA generation.
Support is read-only, visibly labelled and respects module licence status.
Account/password/profile changes are denied. Every support request records its
real operator in both company and platform audit; failed auditing withholds data.

277 tenancy/IAM/UI/institution checks passed before the final owner-display
correction; 59 fresh ownership/support/provisioning/handover/MFA checks passed
after that correction. The support HTTP journey also passed with real forward
migrations, including CSRF enforcement, source/local audit, refused writes and
revocation. These are automated HTTP checks; the live browser preview still
needs its isolated schema update before demonstrating the new support screens.
The immutable provisioning checkpoint suite completed with 801 passed and five
skipped (806 collected). Its separate PostgreSQL provisioning check also passed.
That full run predates the ownership/support and private-file changes.

See [support procedures](support-access.md) and the separate
[French assistance manual](fr/assistance.md).

## Private files and company workers

Uploads, backups and logs now resolve under immutable company directories.
Private file URLs require authentication, a known database owner and the parent
record's module, branch or mailbox permissions. Unknown files and deleted HR
parents are hidden. Development media serving is disabled for SaaS. Backup
metadata cannot point outside its selected company directory. Print logos and
watermarks are included in Administration file backups.

Streaming bodies, response closure and commit callbacks retain their originating
company, actor, support authority, timezone and language; they restore their
caller's context afterward. Workers clear request/support authority and enter
ready company scopes explicitly. Backup schedules and queued jobs, HR, mail,
booking and synchronization commands select companies before operational work.
Interactive maintenance requires a selected company; explicit control operations
require an initialized platform. Legacy module seed commands cannot bypass the
verified SaaS licence flow. Cache clearing changes only the selected company's
persistent cache generation.

Focused file, stream, transaction, backup, worker, cache and command checks pass.
The broader regression run completed with 397 passed and one skipped
(398 collected). The forward migration and persistent cache-generation write
passed on a copy of the private preview control database. A support regression also proved and corrected empty
branch visibility while retaining read-only permissions. These changes have not
been applied to the existing demonstration database.

See [company files and worker operations](company-files-and-workers.md).

## Complete company export checkpoint

Current owners and the General Administrator can queue idempotent native company
exports and download their encrypted packages and separate recovery files after
password confirmation. Expiring worker leases fence interrupted captures. Support,
employees, former owners and mismatched request identifiers are denied. Company
audit identifies a global operator without impersonating its local owner.

Capture uses company-specific operation gates, native SQLite backup or a shared
PostgreSQL snapshot with `pg_dump`, referenced media and a checksummed table/file
inventory. Offline agency completeness is explicitly qualified. Historical backup
artifact files and technical logs are excluded; current business/audit history
and all referenced uploaded files are included. The documented default size
limit is 512 MiB and packages are staged in memory.

The verifier accepts a new isolated destination only. Native PostgreSQL recovery
creates a random restricted database/role. It reconciles every table and file,
checks company identity and refuses platform tables. It never registers or
launches the verified copy; live activation remains a separate authorized step.

Actual PostgreSQL 18.6 native dump/restore and all-table/file reconciliation
passed (224.045 seconds). Nine export/capture checks passed, including preserved
posted accounting evidence and idle-sync gate release. A broader immutable
snapshot selection passed 414 checks with one skipped (415 collected); this
predates two browser-discovered presentation fixes. After those fixes 38 fresh
export/capture/storage/support/worker checks and 18 JavaScript checks passed.
The owner browser journey completed MFA, queued export, automatic status refresh,
and downloaded an actual package; that downloaded file passed isolated CLI
verification. Recovery-button HTTP response and continued button availability
were checked; the browser's separately saved recovery file was not independently
located. Private fixture recovery material was used for the downloaded-package
verification. Original demonstration and preview databases were unchanged.

See [export and verification](export-and-verify.md), its separate
[French manual](fr/exporter-et-verifier.md), and [company recovery keys](company-recovery-keys.md).

## Existing-company adoption checkpoint

Read-only inventory, unpublished physical copies and explicit General Administrator
activation are implemented. Copy reports reconcile owned rows, UUIDs, memberships,
posted/provider/outbox/draft evidence and referenced files. Ambiguous ownership,
foreign references, unknown tables/columns and unattributed changes block adoption.
Reviewed former administrators receive explicit local statuses and profiles.
Source configuration and history are preserved; source data is not migrated in place.

Activation requires a final source-quiesced copy, fresh General Administrator
password/MFA, typed company code and approved address/reason. A fenced local receipt
allows retry after a lost central acknowledgement. Only then does the central
company directory become ready. Completed retries preserve new sessions and current
ownership. A compact General Administrator migration page displays current owner,
status, reason and report fingerprints. Existing commercial licence checks remain.

45 migration/activation/ownership/export checks passed after the final expiry fix;
Django reports no migration drift. The full physical SQLite journey also passed:
real schema migrations, isolated copy, unchanged source checksum, interrupted
activation, reconciliation and repeat without ending a new session. A separate
ordinary-role PostgreSQL proof confirmed repeatable-read/read-only inspection,
write refusal, row preservation and restoration of the connection state. The full physical journeys both passed against real current schema migrations:
SQLite (241.957 seconds) and PostgreSQL 18.6 with an ordinary target role
(408.107 seconds), 2/2 with no skips. Both exercised original-source preservation,
copy reconciliation, interrupted central acknowledgement and retry without ending
a new session. The PostgreSQL source-protection proof is also a reproducible
opt-in test (1/1, 6.378 seconds).

The General Administrator browser journey opened the migrated-company status page,
verified its actual owner and report evidence, followed its export link and reported
no console errors. The migrated owner also signed in and reached the company
dashboard with preserved accounting audit history. These journeys used a separate copy of a disposable migration fixture;
production and original demonstration databases were untouched. Separate
[English](legacy-migration-runbook.md) and [French](fr/migrer-une-entreprise.md)
procedures explain preparation, role review, final approval and interrupted retries.

## Remaining delivery

Agency pairing
and initial bootstrap; automatic synchronization and offline authority; runtime
services; actual Windows installer build and acceptance; end-user/QA procedures.

No existing demonstration/company database has been migrated or replaced. No
Windows installer has been built by this checkpoint.


## 22 December essential delivery integration

General Administrators can create agencies in an explicitly selected company,
verify and install publisher-signed module packages, and assign authentic
company/module-bound licences. SaaS module routes, roles, navigation and personal
HR views require the corresponding live licence. No business licence produces a
423 lock with owner licence recovery and control administration retained.
Source issuer secrets are never delivered to agency installations.

Agency enrollment uses one-use, branch/schema/company-bound approvals, one active
writer per branch, rotation and revocation. Its setup wizard accepts the software
licence and a routed synchronization token. An empty agency download includes
assigned employees, safe non-login historical actors, authorized dependencies,
private files and an identity/time-bound grant verified with the established
Ed25519 implementation. The public grant key is pinned through approved HTTPS;
cloud signer private keys remain under platform custody.

Actual empty SQLite installation tests cover missing-file rejection, preserved
staff passwords/roles/branches, file bytes, interrupted file installation after
database commit, exact-snapshot retry and refusal to overwrite READY data.
The background worker uses durable push/pull acknowledgements, bounded retries,
pinned grant refresh, credential/route checks, redirect refusal and scoped
staff/session revocation. Capture gates are released while idle.

Measured integration selections passed 107 checks and, earlier, 74 checks;
bootstrap recovery/membership passed 4/4. Individual worker/authority checks
passed 19/19, business compatibility 63 passed with one PostgreSQL-only skip,
and the last installer/runtime portable selection passed 17/17. These counts
are overlapping selections, not an additive complete-suite total. Dedicated
per-module licence and upgrade selections also passed before integration.
Django reported no migration drift. A disposable browser control and one company
schema were backed up and successfully upgraded with saas_migrate; originals
were not changed. A final candidate selection is required after the latest
signed-package archive/schema-boundary correction.

Windows packaging includes a hash-locked CPython/runtime dependency set,
PostgreSQL vendor digest, PyInstaller/NSIS, hidden service/tool launches,
startup services and browser shortcuts. The feature-branch workflow builds an
unsigned internal candidate and performs real Windows install/service/restart/
uninstall checks; no Windows result is claimed until that workflow completes.
No genuine shared HTTPS origin is configured in repository variables. Such a
build is explicitly unconfigured and activation-blocked; no production domain
or issuer credentials have been invented.

Outstanding acceptance work includes actual Windows evidence, configured
production connectivity, PostgreSQL agency bootstrap/concurrency, complete
cross-module offline transaction/identifier reconciliation and the full
platform regression and independent review. In particular, integer accounting
child identities and global offline quotas are not yet proven by this checkpoint.
The QA packet records NOT_RUN cases separately from measured automated results.


Candidate gate before push: 115 targeted integration cases passed without skips
(67.250 seconds). The later role-removal/read-scope fix and preserved initial
memberships passed 18/18 (23.226 seconds). Signed package/private archive/cache
isolation and existing platform compatibility passed 8/8 (33.401 seconds).
The General Administrator browser created DLA · Amour Mezam Douala in the
upgraded disposable tenant; the owner saw the expected licence423 lock and
successfully reached licence recovery. Screenshots were inspected locally.
The signed-package upgrade fixture now derives a newer version from its seeded
installation; production downgrade/signature verification was unchanged.


Verification follow-up (2026-12-22): 57 licensed tenant journeys passed in
50.223 seconds, including routing/session isolation, owner transfer, private
HR files, private exports/recovery, support access and local print helper.
Older test companies now receive authentic test-issued licences; negative
licence tests remain intact. Pairing/bootstrap passed 19/19 in 21.228 seconds,
including a legacy Branch.site link detached only in the downloaded package.
The original cloud branch remains unchanged.

A deterministic concurrent first-enrolment test reproduced an incomplete
signer-file read. Delegation keys now publish atomically after a private,
flushed temporary file is complete, retaining the concurrent winner's key.
Delegation/local licensing/bootstrap regression passed 19/19 in 17.077 seconds.

Windows run 50943403513 built the unsigned internal unconfigured installer
and entered native install/service qualification. A successful build is not a
passed installation test; the final native result and all untested offline
acceptance gates must still be reported separately.


The initial full regression completed: 996 cases, 977 passed, 8 skipped,
9 obsolete unlicensed-fixture expectations failed and 2 printer checks were
blocked by sandbox socket permissions (2333.095 seconds). All eleven affected
cases passed within the subsequent 57-case licensed/network-authorized run.
This records the original result and correction separately; it does not label
the initial run green. Physical company provisioning and migration tests passed.

Silent Windows error handling now records the runtime operation and function
locations without exception values/arguments. Failure dialogs have silent
mode defaults and return nonzero. Native qualification has a ten minute process
limit and checks that a refused second install preserves instance identity.
These controls help expose native installation failures; they are not evidence
that the native installation passed.


Native run 50944792218 built the installer but failed fresh installation at
initdb.exe. The prior silent error dialog was confirmed by its prompt failure
once silent defaults were supplied. PostgreSQL's Windows restricted token drops
the Administrators group, so setup now grants the installing user's SID temporary
access to the database directory, then removes that grant before service startup.
The dedicated database service keeps its own grant. Native requalification is
required; this is still an installation failure until a later run passes.


Native run 50946123223 passed host database initialization and real application
migrations, then failed application service registration. PowerShell positional
array splatting bound only the first item to Invoke-Sc's single array parameter.
Calls now bind the complete argument array explicitly by name, and registration
checks the actual Windows service binary path retains its required quotes.
The corrected native qualification has not yet returned a result.


Run 50947503045 still rejected the complex quoted command in Windows
PowerShell's native argument marshalling. Application service creation now uses
the structured Win32_Service.Create CIM API, with an explicit virtual account,
automatic startup, database dependency, and non-interactive service type.
The registered quoted command is read back before startup. Real Windows
qualification remains the acceptance check.


Native run 50948694753 returned Windows service creation code 22 for the
not-yet-created virtual account. Service creation now stages a stopped,
manual-start LocalService registration, creates its service SID, assigns and
verifies the dedicated virtual account, applies the private directory grant,
and only then enables automatic startup and starts the service. The application
is never launched under the staging identity. Native requalification is pending.

The owned disposable browser preview was restarted with current source to clear
cached templates. The owner licence recovery page now correctly explains that
a signed business module must first be installed, without an impossible empty
form. Business access returns the expected HTTP423 and the recovery link works.


Windows native installation qualification PASSED in
[run 50949940700](https://github.com/zealot19/brainstore-app/actions/runs/50949940700)
at source `ffd08b1840aaf549f9d2a3af76b6b194e56330ab`.
Fresh installation, dedicated virtual service identities, auto-start configuration,
local HTTP setup page, desktop shortcut, service restart, silent reinstall refusal
without identity changes, and uninstall preserving private data all passed.
The result remains an unsigned internal unconfigured candidate: production HTTPS
configuration, actual reboot and paired business journeys are still pending.
See [the measured QA report](essential-verification-2026-12-22.md) for the full
results and remaining offline acceptance gates. No production cutover or original
database change was performed.


Additional native readiness-transition testing in run 50952355477 reproduced
loss of Windows service supervision after a synthetic configuration change.
Windows exec creates a successor process, so the previous service host stopped
tracking its worker. Managed children now request a controlled restart exit;
the same SCM host starts and tracks the successor. Stops remain sticky and a
stop arriving during process creation terminates that new child. Unexpected
worker exits enter Windows recovery handling. The synthetic fixture creates no
staff credentials, pairing approval or licence grant and must remain HTTP423
locked. This expanded native check is pending after the fix; earlier unpaired
lifecycle passes remain recorded separately.


Expanded Windows lifecycle qualification PASSED in
[run 50954410009](https://github.com/zealot19/brainstore-app/actions/runs/50954410009),
source `1051bdadc4b451fabadd502d81b1b82e802f29aa`. Both SCM hosts survived the
synthetic READY transition; login remained available and missing-licence business
access remained HTTP423 locked. Manual restart, refusal of reinstallation,
identity preservation and uninstall preserving data also passed. This supersedes
the earlier unpaired-only lifecycle candidate. The current complete essentials
gate passed 107/107 in 77.926 seconds and portable package/controller checks
passed 10/10. The production origin, actual reboot, real paired business journeys,
and the other recorded offline financial acceptance gates remain outstanding.


Real-migration bootstrap integration passed for SQLite and ordinary-role
PostgreSQL agency targets, including fresh employee login, permitted Transport
access and denied Accounting/platform access. Interrupted file-copy retry and
READY overwrite protection also passed. See the measured QA report for timings
and transport limitations. Follow-up review reproduced accounting child-row and
POS bulk-line capture gaps; unrestricted offline financial operation remains a
release blocker. No production or original company database was changed.


Offline financial safety checkpoints now reject unsupported local aggregate
writes, explicitly hide incomplete Accounting pages and preserve unsendable
captured work as BLOCKED. Reviewed service checks cover payroll validation,
loyalty updates, bank-match reopening and document archiving. Existing incomplete
financial queues quarantine all outbound work from that node without ACK/deletion;
cloud authorization rejects the unsupported aggregates too. Safe independent
transport/manual cash delivery remains tested. These restrictions preserve the
online SaaS paths and do not complete all-module offline financial support.


Post-safety actual migrated SQLite bootstrap and fresh employee session passed
again (441.27 seconds). Wider sync/agency checks yielded 155 passes and one
outdated conflict-status assertion; the corrected stock selection passed 13/13.
The initial broad result and corrected rerun are retained separately in the QA
report. Actual Windows HTTPS pairing qualification has been added but requires
its own native result before it can replace the earlier synthetic-READY evidence.
