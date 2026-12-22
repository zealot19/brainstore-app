# Brainstore continuation handoff — 22 December 2026

## Latest verified checkpoint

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

Verified installer in the original workspace: `erp/var/installers/agency-win64-2e42361/`.
101405078 bytes, SHA256 `b45b932c41a760c52b34f706291c49cff8e922a768c76949d0039b6a4c8f2ab7`,
matching sidecar, source-labelled manifest and paired qualification report.
The previous failure (run 51053203373) traced to the frozen Argon2 library
load; this candidate bundles Argon2/CFFI and tests it in the frozen binary.
All 20 portable packaging tests also passed.

This document preserves the project work for another ChatGPT/Codex session or
account. It does not transfer access to the original chat, GitHub permissions,
or account credentials. Open the project folder and read this file first.
No passwords, tokens, private keys or recovery codes are included.

## Historical status before 2e42361 (superseded above)

Read [CONTINUE-HERE.md](CONTINUE-HERE.md) first for current progress. The user
explicitly requests that it be kept updated while work continues. Run51047617705
(source6b68e8a) completed with employee login HTTP500 after real TLS paired READY.
The read-only role correction preserved MFA but did not resolve the server error.
Private installed HTTP exception recording and its strict reader are committed
and pushed in93e28c0; native run51053203373 was IN PROGRESS. They are implemented;
32 tests and 10 subtests passed (0.68 seconds), with a separate clean scoped review.
The actual native exception is still unknown; inspect the next run after this
diagnostic checkpoint. Argon2/CFFI packaging is only a hypothesis. Task code560a500
is committed; native qualification remains pending. Run51049084230 (dc55a06)
completed with failure. Documentation-only pushes now avoid duplicate builds;
source pushes and manual builds remain enabled. Do not infer a native pass.

## Start here

- Original workspace: `/Users/zealot/Desktop/brainstore-app`.
- IMPLEMENTATION WORKTREE: `/Users/zealot/.codex/worktrees/4724/brainstore-app`.
- Branch: `codex/saas-agency-installer-20261221`.
- Repository: https://github.com/zealot19/brainstore-app
- [Open the implementation branch](https://github.com/zealot19/brainstore-app/tree/codex/saas-agency-installer-20261221).
- Latest runtime checkpoint `93e28c0` adds private exception metadata after the
  `a7e0530` financial-safety runtime. The last native lifecycle-qualified source
  remains `a7e0530`. `560a500` preserves Task upload qualification; its native
  result is PENDING, not a pass.
- Work in the implementation worktree. The original checkout contains unrelated
  user changes and an existing application/database. Do not reset, stage, migrate,
  stop its servers, replace its data or merge into main during continuation.
- First inspect `git status`, `git log -8 --oneline`, and the newest GitHub Actions
  runs for this branch. CI may have completed since this document was written.

## User instructions that remain active

Continue autonomously and make sensible decisions. Fixes are authorized. Commit
and push substantial checkpoints to GitHub. The user explicitly authorized
parallel subagents. Do not repeatedly ask for confirmation already given.
Prioritize an online SaaS that works and a Windows agency installer; full offline
financial edge cases can follow. Do not claim unfinished work is complete.
The session was preserved before credits expired so another account can continue.
The user then explicitly instructed: continue the implementation and keep
CONTINUE-HERE.md updated while continuing. This remains an active requirement.

Do not publish a public release, merge into main or perform a live original-data
cutover as an incidental continuation step. No approved production HTTPS origin
has been supplied or found. Do not invent one or accept arbitrary token origins.

## Intended product

General Administrator creates isolated companies and agencies, assigns authentic
module licences, and hands off to one Company Administrator. Employees receive
roles. URLs are `/company-slug/...`; General Administration is `/platform/`.
Each company has a separate database and export/recovery path. New companies
receive Cameroon defaults (CM, XAF, +237, nine national phone digits,
Africa/Douala, French/English), preserving explicit overrides.

An agency installs a Windows package with dependencies in the background. Its
Brainstore desktop shortcut opens the local browser app. Services start
with Windows. Initial activation uses the software licence and synchronization
approval token; the shared approved HTTPS upstream is bundled by deployment,
not selected from an untrusted token. Assigned users and scoped data/files
bootstrap locally; a durable worker synchronizes when connected.

## Implemented application scope

- Immutable control/company/agency context, fail-closed database routing, scoped
  cookies/cache/files/workers and company-prefixed URLs before authentication.
- Physical company provisioning with ordinary PostgreSQL roles, one-use owner
  invitation, owner transfer receipts and audited read-only support access.
- Native per-company encrypted export/recovery and isolated legacy migration,
  including explicit activation, original-source preservation and lost-ACK retry.
- Authentic vendor licence checks; zero valid business modules lock business
  access while owner recovery and General Administration remain usable.
- General agency creation, signed module package install and licence assignment;
  guards cover module navigation and self-service paths.
- One-use scoped pairing, device credentials, rotation/revocation, node namespace,
  bounded signed node grants and issuer pinning through verified HTTPS. No vendor
  signing secret or cloud administrator authority is copied to agency nodes.
- Bootstrap of assigned staff/passwords/branches/profiles, inactive non-login
  historical actor references, scoped dependency rows and verified private files.
  Interrupted post-commit file installation resumes only the exact snapshot;
  READY installations cannot be overwritten.
- Durable background worker, honest pending state, grant refresh, staff disabling,
  schema checks, retained ACK/retry evidence and grant quarantine on cloud
  HTTP401/403/423.
- Agency authority fences and namespaced Transport numbering. Full distributed
  financial authority, global quotas and cloned/replacement writer fencing remain
  incomplete.
- Frozen Windows runtime, bundled Python/PostgreSQL 17.12, NSIS installer,
  passwordless separate service accounts, private ACLs, desktop shortcut,
  controlled worker restart under the same Windows service host, reinstall
  refusal, backups and uninstall preserving private data.

## Important offline safety boundaries (already committed/pushed)

Review reproduced incomplete data delivery: Accounting integer EntryLine rows
are outside the UUID protocol; POS bulk-created document lines could escape CDC.
Never enable Accounting headers alone as a workaround.

- Local Accounting pages are unavailable even with an Accounting grant, because
  a downloaded header-only ledger would be misleading. Use online Accounting.
- Unsupported local Accounting/Commerce/Payroll saves/deletes are rejected.
  Explicit service checks also cover payroll validation/invalidation, customer
  loyalty, bank-match reopening and document archiving (normal bulk updates
  otherwise bypass model signals). Online SaaS and trusted incoming/bootstrap
  application retain their paths.
- Creating shared customers and changing global loyalty are unavailable locally.
  A ticket sale that would award loyalty points rejects/rolls back; do not claim
  every Booking workflow works offline.
- Pending counts retain excluded captured evidence and display BLOCKED instead
  of falsely reporting zero/CONNECTED.
- A pending unsupported financial header or related Commerce/Payroll cash leg
  quarantines the node's entire outbound queue before batching. No ACK/deletion
  shortcut. Cloud admission rejects those aggregates even under older grants.
  Stored originals/reversal provenance prevent relabelled financial cash bypass.
  Malformed retained payloads remain blocked without crashing status.
- Independent MANUAL/ROAD_FEE_AUTO cash delivery still authorizes/uploads/ACKs
  when the queue contains no unsupported financial evidence.

This is an explicit safety restriction, not completed all-module offline support
or a universal fence on arbitrary raw/bulk ORM callers.

## Verified results (keep the distinctions)

- Earlier platform suite: 996 collected; 977 passed, 8 skipped, 9 fixture failures,
  2 sandbox printer setup errors. All 11 affected cases passed in an authorized
  57-case rerun after authentic licence fixtures/socket permission corrections.
  Do not retroactively label the original run green.
- Earlier essential source gate: 107/107 passed in 77.926 seconds.
- Actual migrated SaaS SQLite source to migrated agency SQLite: passed 385.017s;
  ordinary-role PostgreSQL target: passed 389.494s. Both include fresh-process
  employee login, Transport200, Accounting403, platform404, file retry and READY
  overwrite refusal. These are service-level bootstrap tests, not native TLS.
- After safety changes, integrated selection: 63/63 passed in 84.04s.
- Financial quarantine: 18/18 passed. Additional boundary and online selections
  passed (57 and 16; these overlap and must not be summed).
- Wider sync/agency selection: 155 passed, 1 outdated stock expectation failed,
  2 migration-backed parameters deselected, 240.98s. The endpoint now deliberately
  rejects unsupported Commerce before conflict application. Corrected stock
  selection passed all13 in64.55s; low-level conflict/review tests remain.
- Actual migrated SQLite bootstrap/cold employee login rerun AFTER safety changes:
  passed441.27s. PostgreSQL was not rerun for this later checkpoint.
- Latest complete working-tree portable packaging checks (including Task
  extension): 19/19 passed under Python3.14, independently rerun by root.
- Scoped separate code review found payroll/loyalty bypasses, then confirmed the
  explicit service fixes. It also reviewed quarantine and Task qualification
  without a new significant finding. This is not final whole-project acceptance.

Evidence XML/logs are in `/private/tmp/saas-*` and `/private/tmp/agency-*`;
see the tracked measured report for exact names. Do not upload private fixture
folders, raw HTML, passwords, tokens, databases or key material as evidence.

## Native Windows qualification history before 2e42361

Known successful application-source lifecycle run:
https://github.com/zealot19/brainstore-app/actions/runs/51040983208
Source `a7e0530b9dfba8e821443ea5f9d2ec24f42c72f5`.
It passes installation, private identities, auto-start configuration, local setup,
shortcut, synthetic READY supervision, restart, reinstall refusal, data-preserving
uninstall. Actual paired employee journeys and reboot were NOT tested there.

The newer `packaging/windows/qualify_paired_tls.py` extends native smoke:
actually migrated disposable SaaS source, ephemeral TEST CA in the disposable
GitHub-hosted Windows trust store, real CSRF wizard POST, HTTPS pairing/bootstrap,
assigned employee login, Booking read, Accounting/platform denial, media bytes,
background CONNECTED grant refresh and stable original SCM host PIDs. Shipping
EXE and installed release.json stay unconfigured; only the disposable installed
private test instance receives the reserved loopback TEST origin. No TLS
verification is disabled. No test keys/credentials/database enter artifact paths.

Handoff progression:
- `6567dcb`: first real-TLS qualification; failed helper cookie module/function
  name collision before pairing. `12b8cd3`: default-STRICT certificate profile
  fix (MemoryBIO reproduced missing AKI, then passed with proper extensions),
  plus portable-check ordering after hashed dependencies.
- `4632dfb`: real cookie client plus bounded phase/type/function/line diagnostics.
  Native run51044411426 reached actual paired READY, then failed Booking employee
  access. Do not call that full qualification passed.
- `1d19143`: correct Windows test account separator and phase metadata.
  Run51045275178 also failed at employee access.
- Root found fixture used full Booking permissions, which correctly triggers
  production MFA for financial-sensitive actions. Source/cold test policy had
  disabled MFA, while installed production node keeps it enabled.
- `6b68e8a`: seed read-only Booking employee, explicitly assert no MFA requirement
  under the real privileged-MFA policy; DO NOT disable node MFA. Add safe login
  response status/final PATH diagnostics (no query, cookies, body or HTML).
- Latest baseline native run at handoff:51047617705, source6b68e8a,
  https://github.com/zealot19/brainstore-app/actions/runs/51047617705
  was IN PROGRESS. Inspect its terminal result/log before deciding next fix.
- `560a500`: preserved Task extension, native PENDING. Actual employee creates
  a personal Task using its CSRF HTTP form. Test reads ordinary local PostgreSQL
  for UUID and captured/ACK status; a tenant-scoped read-only cloud observer
  confirms exactly one matching UUID. Requires fresh CONNECTED/zero pending.
  No direct Task insertion, new shipping endpoint or financial write claim.
  Root portable19/19 and separate read-only review passed. It now needs its own
  pushed native run, then downloaded measured reports if successful.

Next actions: verify latest GitHub runs; fix only observed causes without relaxing
TLS, CSRF, MFA or licence guards; run meaningful regressions; commit/push each
substantial checkpoint. Keep native results and portable results separate.
After full paired/Task native success, update QA/packaging/operator reports,
download executable + manifest + SHA256 + smoke/paired JSON, verify matching
revision/digests, and save a new source-labelled installer directory.

## Installer already retrieved and verified

`/Users/zealot/Desktop/brainstore-app/erp/var/installers/agency-win64-a7e0530/BrainStore-Agency-Setup-0.1.0-win64-unsigned-internal-unconfigured.exe`

101358028 bytes; SHA256:
`9f7e1f807f3c748d720e35aea29c3dcdc0f0a6222e7eca5744b349d009d24a24`
Verified against manifest and sidecar; sourcea7e0530, native lifecycle passed,
configuration `unconfigured-activation-blocked`. Adjacent READ-ME-FIRST.md explains
use and limits. The original workspace directory is ignored installer output.
[GitHub artifact](https://github.com/zealot19/brainstore-app/actions/runs/51040983208/artifacts/17539812064).
Older1051bda installer/evidence remains in its own directory; do not mix hashes.

## Remaining release gates

Approved production HTTPS origin/configured build and real deployment are absent.
Actual Windows reboot, browser visual/no-console acceptance, clean customer
prerequisites, multiuser LAN/TLS/firewall provisioning, complete financial offline
reconciliation, global quotas/clone/replacement writer fencing, final independent
whole-project review and remaining QA cases are not complete. Native personal
Task sync will not certify all financial modules.

## Useful files and local environment

- `erp/docs/saas/essential-verification-2026-12-22.md`: measured results/limits.
- `erp/docs/saas/implementation-status.md`: implementation overview.
- `erp/docs/windows-agency-packaging.md`: build/runtime contract; some historical
  current-artifact wording still names1051; update after new final qualification.
- `erp/docs/saas/en/agency-tasks.md`, `fr/agency-taches.md`: exact current UI labels,
  installation/renewal/revocation tasks and offline limits.
- `erp/docs/saas/qa/`, `erp/docs/qa-handoff/TEST-PLAN.md`: QA packet/full plan.
- `docs/superpowers/plans/2026-12-21-saas-agency-installer.md` and corresponding
  specs; ignored detailed ledger `.superpowers/sdd/2026-12-21-saas-agency-installer/progress.md`.
- `.github/workflows/build-agency-windows.yml`, `erp/packaging/windows/`,
  `erp/apps/agency/`, `erp/apps/tenancy/`, `erp/apps/sync/`.
- `erp/.venv` is a symlink to the original local environment; use existing venv,
  `login:false`, `PYTHONDONTWRITEBYTECODE=1`. Local Python3.14.3, Windows3.14.11.
- Portable check from repository root:
  `PYTHONDONTWRITEBYTECODE=1 erp/.venv/bin/python -m unittest discover -s erp/packaging/tests -q`.
- Django tests run fromerp with `.venv/bin/pytest ... --no-migrations -p no:cacheprovider`.
  The opt-in bootstrap integration itself still performs real migrations.
- Disposable PostgreSQL18.6 cluster on55921; original5432 untouched. Private
  config locator `/private/tmp/brainstore-saas-pgtest-0o8q34kh/test-server.json`.
  Set BRAINSTORE_SAAS_PG_TEST_CONFIG to that file only for opt-in isolated tests.
  Do not print its contents. Dedicated fixtures remove only their own DB/role.
- Owned disposable browser preview localhost8794 session17602; older original
  servers sessions8947/14668/20830 remain untouched. New session command IDs may
  not be reusable; identify owned processes carefully rather than killing broadly.
- Current managed sandbox allows original workspace and temporary writes;
  implementation worktree/Git mutations required tool escalation. Honor actual
  permissions in the new session; do not work around restrictions.
- Prior agents/windows_installer, offline_authority, qa_manuals and audit_fix_review
  handled scoped pieces. Their conversations may not exist for a new account;
  all necessary source and conclusions are preserved here and in Git.

## Prompt for the next chat

Read CONTINUE-HERE.md in the original project folder, then
SESSION-HANDOFF-SAAS-2026-12-22.md in the implementation worktree/branch.
Continue the Brainstore SaaS and Windows agency installer work from that exact
state. Check the latest native CI results first. Keep existing user data intact,
preserve all security guards, distinguish pending checks from passes, and commit
and push substantial checkpoints to the existing implementation branch.
