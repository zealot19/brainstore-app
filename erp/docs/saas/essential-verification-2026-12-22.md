# SaaS and Windows agency candidate: measured verification

## Universal installer qualification

The universal installer on `43b8a59` [passed native qualification in 10m28s](https://github.com/zealot19/brainstore-app/actions/runs/51069235150). The disposable Windows deployment supplied the HTTPS origin during silent installation, then paired using the software licence and synchronization token. Booking was already assigned to the agency. Employee login, Booking read, Accounting and platform denial, personal Task synchronization, service restart, reinstall refusal and data-preserving uninstall passed.

Verified installer in the original workspace: `erp/var/installers/agency-win64-43b8a59/`. The unsigned universal executable is 101420499 bytes. SHA256 `d873a002d40049b73b6ef5b06e11448dcb69c100811b6fb87d9557ef13dc792f` matches the sidecar, source-labelled manifest, paired qualification report and archived copy.

The [first Windows attempt for `12981ee`](https://github.com/zealot19/brainstore-app/actions/runs/51064548263/attempts/1) was cancelled. [Attempt 2](https://github.com/zealot19/brainstore-app/actions/runs/51064548263/attempts/2) exposed an NSIS option delimiter that truncated the unquoted HTTPS origin. Commit `43b8a59` corrected the parser. The [follow-up run for `b9a8266`](https://github.com/zealot19/brainstore-app/actions/runs/51070360287) also passed. Its only additional change assigned Booking to the agency in the schema-only bootstrap test.

Actual reboot, interactive browser acceptance, multiuser LAN/TLS deployment and complete financial offline workflows remain pending.

## Earlier installer qualification

[Windows run 51055635951](https://github.com/zealot19/brainstore-app/actions/runs/51055635951)
passed in 11m10s on source `2e42361`. The installed node paired over verified HTTPS,
authenticated the assigned employee, allowed Booking read and denied Accounting
and platform access. The worker refreshed its grant. A personal Task created
through the employee's CSRF-protected form reached the cloud with the same UUID;
the local change was acknowledged and the pending count returned to zero.
The service lifecycle, restart and data-preserving uninstall checks passed.
The installer is unsigned and unconfigured. Customer activation requires an
approved production HTTPS origin. Reboot, LAN and financial offline workflows
remain outside this qualification.


Date: 2026-12-22. Branch: `codex/saas-agency-installer-20261221`.

This is an internal candidate. No original company database was migrated or replaced.

| Check | Measured result |
| --- | --- |
| Initial full platform regression | 996 cases: 977 passed, 8 skipped, 9 failed, 2 setup errors; 2333.095 seconds |
| Follow-up covering all nine failures and both setup errors | 57 passed, zero failures/errors/skips; 50.223 seconds |
| Essential SaaS/agency gate before latest Windows and HTTP423 fixes | 101 passed, zero failures/errors/skips; 75.949 seconds |
| Latest runtime, restricted-token permissions, worker, node licensing and General Admin checks | 43 passed, zero failures/errors/skips; 14.850 seconds |
| Atomic delegation publication / node licensing / bootstrap | 19 passed; 17.077 seconds |
| Pairing / bootstrap including legacy branch replication site | 19 passed; 21.228 seconds |
| Latest complete essentials gate, including supervised restarts | 107 passed, zero failures/errors/skips; 77.926 seconds |
| Portable Windows package/controller checks | 10 passed |
| Migration/model drift check | No changes detected |
| Expanded native Windows installer | PASSED: [run 50954410009](https://github.com/zealot19/brainstore-app/actions/runs/50954410009), source `1051bdadc4b451fabadd502d81b1b82e802f29aa` |

The nine original failures expected normal access from company fixtures without
business licences. Those fixtures now receive authentic test-issued licences;
negative licence cases remain active. The two original printer setup errors were
sandbox socket restrictions; the authorized rerun passed. The initial full run
is recorded as failed, not retroactively labelled green. Its eight skips cover
four PostgreSQL concurrency cases and four opt-in native PostgreSQL cases.
Earlier explicitly configured native database journeys are recorded separately
in the implementation status and migration runbooks.

Native qualification must cover fresh installation, private database and app
service accounts, automatic service startup configuration, HTTP setup page,
desktop shortcut, service restart, silent refusal of reinstallation with identity
preserved, and uninstallation preserving the database and private configuration.

## Remaining release gates

- A trusted shared HTTPS upstream has not been configured. The installer is
  explicitly `unconfigured`, and activation is blocked.
- Actual Windows reboot, visual absence of console windows, clean machine
  prerequisites, and paired business journeys require separate evidence.
- LAN host/TLS/firewall provisioning and complete all-module offline financial
  reconciliation remain incomplete. Integer accounting child identities,
  global offline quotas, and physically cloned/replacement writer fencing are
  specifically unresolved. Do not treat this candidate as qualified for complete
  offline accounting or unrestricted production agency operation.
- A final independent review and the remaining QA manual cases are pending.

## Browser evidence

The owned disposable localhost:8794 preview was restarted with current source
on 2026-12-22. The owner unlocked the normal idle-session lock, received HTTP423
on the business dashboard, followed the real **Gérer les licences** link, and
reached the compact licence recovery page. With no business package installed,
the page gives an installation instruction and does not show an empty form.
The inspected screenshot is retained locally as
`.playwright-mcp/saas-owner-recovery-current-20261222.png`.
Repository homepage metadata is empty as well as the earlier upstream variable
check; no deployment origin has been inferred or invented.


## Qualified Windows artifact

`BrainStore-Agency-Setup-0.1.0-win64-unsigned-internal-unconfigured.exe` passed
fresh installation and the service lifecycle checks listed above on the
Windows 2025 GitHub-hosted runner. The expanded test also changed an isolated
synthetic configuration from UNPAIRED to READY and verified that both original
SCM host processes remained running, login returned HTTP200 and business access
without a licence returned HTTP423. The fixture created no employee credentials,
pairing approval or licence grant. It is not a paired business journey.
Earlier artifacts qualified only for the unpaired lifecycle are superseded by
this configuration-restart-qualified candidate. The report explicitly leaves actual reboot
and paired business journeys untested. The installer has no production upstream
configured and cannot activate a company. This qualification proves the tested
installation lifecycle; it does not satisfy the remaining release gates.

The workflow retains the executable, SHA256, dependency list, build manifest,
and `.windows-smoke.json` report under the `agency-win64-unsigned-internal`
artifact. The build manifest is marked `installed-service-lifecycle-passed` only after
all native lifecycle checks succeed. The separate smoke report identifies
`syntheticReadyRestart: true`, and explicitly keeps actual reboot and paired
business journeys marked `not-tested`.


## Migrated agency bootstrap and fresh employee session

A separate integration test now creates an actually migrated disposable SaaS
control database and company database, accepts the owner invitation, provisions
a licensed Booking employee, and produces a scoped agency package. The target
runs its real migration history before applying that package. No production
schema compatibility checks were bypassed.

- Schema-only SQLite regression: 1 passed in 14.634 seconds.
- Migrated SQLite source to migrated SQLite agency: 1 passed in 385.017 seconds.
- Migrated SQLite source to migrated PostgreSQL agency: 1 passed in 389.494 seconds.

The PostgreSQL target uses a fresh ordinary role without administrative database
privileges. Both migrated cases also start a separate process with the READY
configuration: employee login succeeds, Transport returns HTTP200, Accounting
returns HTTP403, and the platform administrator route returns HTTP404. The same
tests check interrupted private-file installation, exact snapshot retry, UUID
and password preservation, and rejection of overwriting a READY installation.
These are service-level bootstrap tests with fresh login sessions, not a real
HTTPS pairing journey or a Windows employee acceptance test.

Follow-up offline capture review reproduced additional release blockers:
validated accounting headers can lack their integer child lines in the upload
protocol, and bulk-created POS document lines can escape change capture. A zero
outbound count must not be interpreted as proof that these financial operations
were synchronized. Full offline financial use remains unqualified while these
paths are corrected or explicitly restricted.


## Offline accounting display safety boundary

A valid local Accounting grant previously allowed journal pages despite the
initial package omitting integer journal child lines. Four new regression cases
reproduced that exposure. Agency Accounting URLs now return HTTP503 with an
explicit instruction to use the online company; fetch requests receive
`AGENCY_MODULE_UNAVAILABLE`. Responses are not cached. Missing or invalid grants
still receive the existing licence response first. This boundary does not enable
or certify the incomplete dataset protocol.

The full local licence selection passed 15/15 in 4.80 seconds. A broader combined
company administration, tenant request isolation, local licence and branch
authority selection passed 50/50 in 33.33 seconds. Logs and JUnit evidence are
retained locally in `/private/tmp/agency-accounting-boundary-after.xml` and
`/private/tmp/saas-accounting-gate-online-regression.xml`.


## Offline write and queue safeguards

Unsupported local Accounting, Commerce and Payroll saves/deletes are rejected;
trusted bootstrap/incoming application and online master execution retain their
existing paths. The displayed pending count now includes retained captured
changes that upload policy cannot accept. Such records show BLOCKED rather than
a misleading zero/CONNECTED result and are not acknowledged or deleted.

A separate code review found normal bulk-update service bypasses for existing
payslip validation/invalidation and customer loyalty. Explicit service checks
now reject those actions before state, audit or loyalty-ledger effects. The same
check protects bank-match reopening and document archiving. Regressions assert
unchanged imported evidence after denial and successful online effects on the
same records. The reviewer confirmed these concrete bypasses closed; this was a
scoped review, not final all-module acceptance.

The first expanded regression passed 57/57, the service-boundary selection passed
16/16, and the combined reconciliation, online visibility, financial boundary,
worker, local licence and durable delivery selection passed 63/63 in 84.04 seconds
(`/private/tmp/agency-financial-integrated-regression.xml`). These selections
overlap and must not be added together as distinct coverage.

Global loyalty changes are unavailable locally. An identified-customer ticket
sale that would award points is rejected and rolled back rather than silently
changing a company-wide balance. Use the online company for these operations.
These safeguards do not complete aggregate synchronization or guarantee that
arbitrary raw/bulk ORM callers are fenced. Previously queued financial evidence
also requires quarantine review before unrestricted uploads can resume.


Historical partial-financial queue quarantine passed 18/18 regression cases.
Any own-node/current-company unsupported financial header or related Commerce /
Payroll cash leg now holds that node's entire outbound queue before batching.
No records are uploaded, acknowledged or deleted from that queue. Cloud upstream
authorization also rejects those financial aggregates even under older peer
grants. Stored originals and reversal ancestry prevent relabelled financial cash
from slipping through the boundary; unresolved/cyclic provenance stays blocked.
Malformed retained treasury payloads remain visible without crashing status.
Actual independent MANUAL and ROAD_FEE_AUTO cash rows still authorize, upload
and receive acknowledgements when the queue has no unsupported financial work.
The separate reviewer found no other concrete issue in this narrow policy;
this remains separate from final all-module offline acceptance.


The wider synchronization/agency source selection completed with 155 passes and
one stale stock endpoint expectation (240.98 seconds; two migration-backed
bootstrap parameters deliberately deselected). The previous assertion expected
HTTP409 after stock conflict application; unsupported Commerce aggregates now
receive HTTP403 before any partial application. That regression now asserts the
early refusal, unchanged stock, no movement and no fabricated conflict record.
All 13 stock conflict/admission/review tests passed in the corrected rerun
(64.55 seconds). The original broad run remains recorded with its failure; its
unchanged application paths and the corrected test are reported separately.

The actual migrated SQLite bootstrap plus cold employee session was rerun after
the financial safety changes and passed in 441.27 seconds. This checks that the
trusted initial download still works under the stricter agency guards. Evidence:
`/private/tmp/agency-migrated-bootstrap-after-financial-boundary.xml`.
The earlier ordinary-role PostgreSQL proof remains recorded above; it was not
rerun for this checkpoint.

Commit `6567dcb` adds a native actual HTTPS pairing/employee HTTP qualification
using a disposable cloud and explicitly trusted test CA. Its portable checks
passed, but its native result is pending. It must not yet be treated as proof
of real Windows pairing, browser visual acceptance, reboot or financial writes.


## Installed Windows login investigation

Native run51047617705 (source6b68e8a) completed real HTTPS pairing and bootstrap
readiness, but employee login returned HTTP500. A subsequent Booking GET
redirected to login and correctly failed qualification. The read-only test role
preserves production MFA; its correction did not resolve the separate server
error. The actual packaged exception is not yet known. Installed Argon2/CFFI
dependencies alone do not prove inclusion in the frozen executable.

A private runtime signal recorder now retains only bounded exception classes,
causal/context chains, frame basenames/functions/line numbers and a timestamp.
It excludes request fields, messages, arguments, locals and full paths. Atomic
private writes reject linked state/destinations; failures preserve the original
exception. The native qualifier independently validates and allowlists the
metadata before reporting it on HTTP500. The separate scoped review found no
concrete issue. Root validation passed32 tests and10 subtests in0.68 seconds
(`/private/tmp/agency-private-runtime-diagnostics.xml`). The Windows workflow
runs the diagnostics unit tests before freezing. Native exception capture and
real paired/Task acceptance remain pending; no authentication policy was relaxed.
