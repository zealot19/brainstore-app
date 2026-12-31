# Continue the Brainstore session

## Windows agency installer fixed, LAN branch server (24 December 2026)

Windows paired qualification passes again (run 51590277597, artifact
17770931133, expires 7 January 2027; older artifacts deleted). Causes fixed:
module refresh clashed on cloud-recreated profile links (now adopted when
nothing references them) and actor-reference users lacked updated_at (raw
load NOT NULL). The qualification unlocks idle employee sessions (423) and
prints worker sync state on timeout. A paired agency now serves the branch LAN
(apps/agency/lan.py, host guard, firewall rule, /LOCAL_ONLY); the build runs on
pushes to main.

## Single source of truth (24 December 2026)

`/Users/zealot/Desktop/brainstore-app` on branch `main` is the one working
version and must match `origin/main`. Commit and push work there. The older
implementation worktree (`/Users/zealot/.codex/worktrees/4724/brainstore-app`,
branch `codex/saas-agency-installer-20261221`) was fast-forwarded to the same
commit and only still serves the running local QA servers. The screenshot
`licence-generation-20261223.png` shows real licence codes and stays local
(git-ignored).

## Documentation clean-up (24 December 2026)

At the user's request, old QA reports and evidence, the generated model
reference, the original *-Build-Reference specs and planning/session notes
(including SESSION-HANDOFF-SAAS-2026-12-22.md and QA-LOCAL-PREHOSTING.md) were
deleted from `main`. Older sections below may still name them; recover any of
them from git history (`git log --all -- <path>`, then `git show <commit>^:<path>`).
Kept: README, DEPLOY-DOCKER.md, user manuals, feature/operations guides and
the SaaS procedures in erp/docs/saas.

## Docker deployment kit (24 December 2026)

Repository root: `docker-compose.yml` (db PostgreSQL 17, one-shot init,
web, worker, scheduler, transvia, caddy), `.env.example` (single settings
file) and `DEPLOY-DOCKER.md` (handbook). `erp/Dockerfile`; support files in
`docker/` (Caddyfile, initdb role script, init.sh, publisher/). Verified
without Docker (not installed on the Mac): role script, init.sh first start
and restart, saas_init, company provisioning, backups and gunicorn on a
throwaway PostgreSQL. The image build itself has not been run yet. Web runs
one gunicorn process with threads because privileges are cached in
LocMemCache.

## Merged into main (24 December 2026)

At the user's explicit request, `main` was fast-forwarded to `c3df781`
(Fix QA-LOCAL-20261223-B Transvia defects) and pushed to origin. Full suite
on that commit: 1129 passed, 9 skipped. The user is deploying from `main`.
No public release was tagged and no original-data cutover was performed.

## QA-LOCAL-20261223-B Transvia defect fixes (23 December 2026, night)

Fixed after the Transvia interim results of attempt B (tests `test_*_qa_local_b.py`):

- S1 B-008: Transvia imports into Equilibra no longer need the mapping table to
  exist: default mappings apply, the Transvia account settings (tickets,
  baggage, parcels) take precedence, and the error names the missing accounts
  and where to fix them. New screen Equilibra › Configurations ›
  « Correspondances d'import » (initialises and validates the table). Root
  cause: in SaaS, activating a module never ran its reference seeds; first
  activation now does (`bundled.seed_reference`). Companies already activated
  (the QA company) still lack those seeds: their chart has no 553/4431, so the
  import will name those accounts until QA creates them.
- S2: B-001 a ticket refund also refunds its cancelled baggage once (a bag
  cancelled with its ticket stays refundable on its own); B-002 trips leaving
  a branch's station are visible/sellable there even when planned elsewhere;
  B-011 a return can't leave before the outbound's planned arrival; B-015 recap
  and cash-flow reports show declared Mobile Money in a separate column, outside
  totals (cash flow now matches till balances).
- S3: B-012 a balance is collected on the collector's own open till; B-016
  ~260 Transvia texts/messages translated (SMS template bodies deliberately left:
  they are customer-facing French data); same-day vehicle location rule
  (VEHICLE_ELSEWHERE); transfers keep free seat numbers; unknown parcel in home
  delivery gives a message; Transvia account settings must exist in the chart
  when Equilibra is installed (changed fields only).

## QA-LOCAL-20261223-A defect fixes (23 December 2026, evening)

Fixed after attempt A of `QA-LOCAL-PREHOSTING.md`, each with a regression test
(files named `test_*_qa_local.py`). QA must retest on the new commit; the
original FAIL entries stay in the QA file.

- S1: DEF-LOCAL-002 an invoice made from an order no longer moves stock (the
  order's delivery notes do); 003 a till's expected cash counts transfers and
  operations validated outside the session while it is open; 004/009 the
  opening float must be 0 ≤ float ≤ the till's real balance; 005 destination
  branches find arrived baggage and open-return legs; 011 one credit note per
  return; 020 only the destination branch receives/hands over parcels and
  baggage (origin keeps tracking); 021 an untreated breakdown blocks trip
  assignment and departure, and the vehicle list shows "En panne".
- S2: 006 SaaS control and company SQLite databases use immediate transactions
  (simultaneous sales queue instead of "database is locked"; PostgreSQL
  unaffected; read-only migration sources stay deferred); 007 a typed duplicate
  article/warehouse code is a field error in AUTO numbering too; 008 parcels can
  arrive in parts (remaining pieces stay expected) and the partial-handover
  refusal names its setting; 010 refunds are paid from the refunder's own open
  till, the amount shows before confirming, the Chef d'agence template can
  cancel/refund; 012 delivery/return documents accept the warehouse keeper's
  stock entry/exit right; 013 manual stock moves only in the user's branch
  warehouses (and those they keep/manage); 014 no future birth date; 015 licence
  and privilege answers are memoized per request (about 950 → 40 ms per page in
  the preview), never across requests; 022 home delivery requires an address.
- S3: 016 readable MFA history labels (old rows mapped); 017 business-module
  licence user/agency caps are enforced (strictest installed licence, named in
  the message); 018 a new user needs a password or a work e-mail; 019 balance
  collection asks for confirmation, delivered parcels say so, report PDFs carry
  the company name; 023 Transvia revenue/expense reports exclude Mercantis
  operations, declared Mobile Money is listed but not totalled, refund search
  labels Billet/Bagage/Colis with the person's name.

Profile templates changed (Magasinier description, Chef d'agence refund rights):
existing profiles get them by ticking « Compléter » in the profile templates sheet.
Not changed: production PostgreSQL locking still needs its own concurrency run.

## General Administrator replacement (23 December 2026)

At the user's explicit request, created a replacement General Administrator in
the CURRENT QA control database identified by the export-preview locator below.
Preserved the single designated PlatformAuthority, bound the replacement's
existing operator grant, disabled the former control login, removed its operator
grant and ended its active sessions in one transaction with a required audit.
A native private control backup was taken first. The three READY companies and
their administrators/employees were not changed. No application code changed.

Access details are in a private, Git-ignored file under the ORIGINAL workspace's
`erp/var/private/` (0600), not in Git or this handoff. Never publish its contents.
The user must enroll their own authenticator and change the temporary password.
The actual HTTP password submission reached first-time MFA setup (200); the test
session then signed out without enrolling a factor on the user's behalf.
Verified old authority denied, old account inactive, old sessions ended and all
three companies still READY. Do not reuse the old General password/recovery
fixture files: they belong to the former, disabled account. Normal MFA/password
policy remains enabled. The replacement changes access to this local QA instance,
not the original application or any separate hosted deployment.

## QA sign-in outage corrected (23 December 2026)

The licence-feature QA web restart used the wrong, obsolete bootstrap launcher.
This pointed web at an older dataset while the surviving worker still used the
current QA dataset, causing missing-column HTTP 500s. **Do not migrate or use
`/private/tmp/brainstore-saas-preview-20261221-nhgmmc3g/run.py` for port 8794.**
Use the existing `run.py` beside the private environment located by
`/private/tmp/brainstore-saas-export-preview-location.txt`. This is the dataset
with all three READY companies: amour-mezam, moghamo-qa and qa-activation.
All four current schema migration plans are empty. No schema/data/credential
changes were needed; only the QA web service was restarted through the correct
launcher (session 99070). The worker was preserved.

Verified GET 200 for General and all three company sign-in pages; correct
General/Amour-owner passwords plus normal MFA reached authenticated HTTP 200
pages and signed out; invalid-account POSTs on all company forms return ordinary
validation, not 500. No traceback/missing-column errors in the corrected log.
Other-company valid credentials and the full manual campaign remain for QA.
Keep the original QA failures and append retests; **do not overwrite the QA
results file**. Original application and both preview datasets were preserved.
See [the incident and restart procedure](erp/docs/saas/qa/qa-preview-signin-incident-2026-12-23.md).

## Single-file local QA handoff (23 December 2026)

[QA-LOCAL-PREHOSTING.md](QA-LOCAL-PREHOSTING.md) is the standalone file requested
for testing the central SaaS locally before hosting. It contains 88 detailed
unexecuted task cases across all modules, the current 211-entry navigation
checklist, role/data/environment sheets, per-case result/retest fields, complete
form/document/permissions protocols, reconciliation and company-week logs, defect
and final-decision templates. No passwords or licence/token material is included.
An identical shareable copy is in the original workspace root.

All QA results start NOT_RUN. This file does not execute or certify the app.
It separates local central-SaaS acceptance from later hosted/Windows/WAN/offline
qualification, carries forward current financial-sync gaps, and defines the local
sign-off as readiness for hosted staging tests only. The operator supplies the
actual URL, isolated fixtures and private credentials. Current preview address
is documented as provisional/loopback-only, not a promised LAN deployment.

Documentation validation checked unique/resolvable case IDs, 88 blank case
results, all 211 current registry entries, internal counts and standalone content
(no dependency on the older multi-file QA packet). No application behavior or
original database was changed for this documentation task.

## General Administrator licence issuance (23 December 2026)

Committed and pushed in `dcdbf24` on the active branch: after company creation, **Agences et licences**
now lets the General Administrator select the company or one agency, generate
and activate a business-module code with its own required expiration date and
optional user/agency limits, then copy that code or all current codes. Codes
remain retrievable on later visits for lost-code recovery. Renewal replaces the
current saved code; there is no issuance-history ledger or automatic messaging.
Administration remains free, permanent and excluded from paid generation.

Uses the existing issuer and normal activation checks. Current codes use the
existing encrypted company/agency storage; disclosure/generation require General
Administrator authority and audit. Responses disclosing codes are private/no-store.
No schema migration, signing-algorithm change or agency issuer secret was added.
Company administrators and ordinary users cannot generate/retrieve these codes.

Verification: new issuance plus company-administration tests **30 passed in
26.33s**, `/private/tmp/saas-licence-final-focused.xml`. Earlier issuance, company
admin and signed-module-install selection **31 passed in 26.28s**; existing
company/cloud/agency/local entitlement selection **30 passed in 17.00s** (these
selections overlap; do not add their totals). JS syntax and diff checks passed.
An isolated in-memory browser preview verified login, two modules with different
expiries, configured limits, per-code and copy-all buttons, leaving/reopening the
page with the same saved codes, and free Administration. Desktop form controls
fit one row; 390px phone view has no horizontal overflow. No original database
was used. Synthetic screenshots are local evidence, not customer credentials.

The full working-tree project suite completed successfully (session 70749,
exit 0): **1083 passed, 9 skipped, 2 subtests passed in 3073.77s**. Log:
`/private/tmp/saas-licence-full-suite.log`; XML:
`/private/tmp/saas-licence-full-suite.xml`. The XML total includes subtests;
use the exact pytest summary above. These automated results do not complete the
new manual QA campaign or certify hosted/offline whole-platform acceptance.
Owned disposable preview: session 86155, port 62109 (in-memory data).

Task guides: [English](erp/docs/saas/en/generate-module-licences.md) and
[français](erp/docs/saas/fr/generer-licences-modules.md). The isolated QA web
preview on port 8794 was restarted through its existing private launcher and now
loads `dcdbf24` (session 56035). Login and the new licence-copy script return
HTTP 200. Its existing environment and worker were preserved; no migrations ran.
The previously packaged Windows installer has not been rebuilt for this UI change.
Existing production, offline-financial, reboot and LAN release gates below remain.

## QA run 6 fixes (23 December 2026)

Run 6 confirmed DEF-01–11 and DEF-13–20 fixed. Fixed after run 6, each with a
regression test: DEF-24 internal-message attachments are stored and only the
sender/recipients can download them; DEF-22 an HTML layout starts inactive,
starts from the standard document (`{{ contenu }}`), activates on save and can be
deleted to return to the standard document; DEF-23 the import preview runs the
import's own record validation; DEF-25 upload icon size, module names on
Portabilité, "Actif" label; DEF-12 184 activity-history labels now have English;
DEF-21 user list hides secondary columns and every list pins its actions column.
QA still has not entered the module licences (see `qa-module-licences.txt`).

## QA runs 2–3 fixes (22–23 December 2026) — committed and pushed

QA run 4 (23 Dec 03:54) retested an outdated server: port 8794 and its worker
had been started before the fixes. Both were restarted at 04:00 through the
preview's own launcher (`run.py` beside its private environment file), so they
now run `3f18025`. The stuck MOGHAMO backup `cac990f6` then SUCCEEDED. Test
licences for the four business modules of all three QA companies (signed with
the preview's test secret, valid to 2027-12-31) are in the private file
`qa-module-licences.txt` beside that launcher. QA must enter them to unblock
Transvia, Mercantis, Talencia and Equilibra.

The QA/UI fixes below are committed on this branch ("Fix online QA runs 2–3").
The earlier session's agency work (branch module refresh, licence navigation,
per-licence branch limit, packaging qualification) was then completed and
committed: legacy list receipts no longer crash the sync worker, the refresh
path has tests, and the two red installer tests were stale tests, not product
bugs. Run Django tests with `--no-migrations` as documented; the schema-only
bootstrap case skips explicitly otherwise.

Fixed, each with a regression test that fails on the old code and passes now:

- DEF-20 backups never ran: `saas_worker` now also runs each company's
  background jobs (one per company per pass); Sauvegardes shows waiting backups
  and warns after 5 minutes without a start. Verified live in a disposable preview.
- DEF-18 dashboard leak: each panel needs its screen's read right
  (Historique, Utilisateurs, Profils, Modules, Sauvegardes, maintenance).
- DEF-17 Paramétrage lost update: stale copies are refused (version check).
- DEF-13 unlock at the MFA step: lock-screen paths bypass the MFA gate only for
  unlock/state/sign-out; the code step is still required afterwards.
- DEF-14 user form: password refusal shown on the field; "unchanged" hint only
  for existing users. Same new-record bug (UUID pk set before save) fixed in HR
  rules (formula fields were missing on creation), document templates,
  mail servers, journals, imports, currencies.
- DEF-15 dated currency rates: optional "Date d'effet du taux".
- DEF-19 public contacts now need ADMIN.contacts.manage; default Privée.
- DEF-16 restore clash names the value instead of the constraint.
- DEF-21 row pencil follows the edit right; row menu clamped to the visible
  area (Windows scrollbar). The 1342 px overflow was not reproduced locally.
- DEF-12 more English strings; usernames like `qa.mog.agent` no longer block
  translation of activity labels.
- Run 2 (DEF-08–12) plus UI spacing: confirmed fixed by QA run 3.

Verification: agency, platform, tenancy, IAM and sync tests 486 passed,
6 skipped with `--no-migrations`; 20 portable packaging tests pass. Not yet
deployable: QA is NO GO pending run 4 and the four business modules; no
approved production HTTPS origin; unsigned installer without reboot/LAN tests. The QA preview on port 8794 must be restarted
by its operator to load these fixes; its environment was not copied.

## Online QA retest

Online QA fixes are pushed in `a048265`. The isolated Amour Mezam database was backed up and upgraded using the tenant schema migration command. The port-8794 preview and its separate saas_worker are running. The previously queued MOGHAMO company reached READY. Chrome retested the French login, MFA, assistance, export, agency and mobile-width paths. All 93 selected tests passed on the clean committed source. See the [eight-defect retest record](erp/docs/saas/qa/online-retest-2026-12-22.md). The original application database was not used. When resuming this QA environment, check both web and worker and the migration state of each READY company. Local preview uses runserver with static serving explicitly enabled.

## Active work — universal installer and agency licensing

The universal installer on `43b8a59` [passed native qualification in 10m28s](https://github.com/zealot19/brainstore-app/actions/runs/51069235150). The disposable Windows deployment supplied the HTTPS origin during silent installation, then paired using the software licence and synchronization token. Booking was already assigned to the agency. Employee login, Booking read, Accounting and platform denial, personal Task synchronization, service restart, reinstall refusal and data-preserving uninstall passed.

Verified installer in the original workspace: `erp/var/installers/agency-win64-43b8a59/`. The unsigned universal executable is 101420499 bytes. SHA256 `d873a002d40049b73b6ef5b06e11448dcb69c100811b6fb87d9557ef13dc792f` matches the sidecar, source-labelled manifest, paired qualification report and archived copy.

The [first Windows attempt for `12981ee`](https://github.com/zealot19/brainstore-app/actions/runs/51064548263/attempts/1) was cancelled. [Attempt 2](https://github.com/zealot19/brainstore-app/actions/runs/51064548263/attempts/2) exposed an NSIS option delimiter that truncated the unquoted HTTPS origin. Commit `43b8a59` corrected the parser. The [follow-up run for `b9a8266`](https://github.com/zealot19/brainstore-app/actions/runs/51070360287) also passed. Its only additional change assigned Booking to the agency in the schema-only bootstrap test.

The implementation worktree has additional uncommitted module-refresh, licence navigation, quota and owner-MFA qualification changes. The qualification above does not exercise activation after an Administration-only bootstrap. Before qualifying that path, cover existing installations whose replicated-modules.json is a list. The pending worker currently expects a mapping of module codes to versions.

Local worktree checks passed for portable packaging (20 tests) and worker, branch licensing and licence navigation (21 tests). The broader pairing/bootstrap/administration selection initially failed its schema-only SQLite cold-start test. After assigning the seeded Booking licence to its agency, that case passed individually. The migrated SQLite case passed in the broader run. The PostgreSQL parameter was not qualified in this session.

## Prior native checkpoint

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

Last updated: 2026-12-22, after native qualification of the silent installer parser fix. This is the live continuation entry; update it at every
substantial checkpoint and keep the original workspace copy synchronized.

Read [the complete handoff](SESSION-HANDOFF-SAAS-2026-12-22.md) for architecture,
prior checks, installer location and remaining release gates. The chat history
itself is account-specific; these files and Git preserve the project context.

## Work location and instructions

- Implementation worktree: `/Users/zealot/.codex/worktrees/4724/brainstore-app`.
- Branch: `codex/saas-agency-installer-20261221`.
- [GitHub branch](https://github.com/zealot19/brainstore-app/tree/codex/saas-agency-installer-20261221).
- Original workspace: `/Users/zealot/Desktop/brainstore-app`. Preserve its user
  changes, running application and database; do not reset or migrate it.
- Fixes and parallel agents are authorized. Continue autonomously, commit/push
  substantial checkpoints and update this document while continuing.
- Do not publish/merge/cut over original production data incidentally. Do not
  invent the missing approved production HTTPS upstream.

## Next qualification

Use a disposable Windows deployment for actual reboot, browser visual and LAN/TLS
acceptance. The previous lifecycle-only installer remains separately archived.
Continue to preserve production data and require the approved production origin.

Offline Accounting/Commerce/Payroll financial writes remain restricted for
incomplete aggregate delivery; blocked historical queues retain their records.
Full offline financial coverage, actual reboot, LAN/TLS deployment and final
whole-project acceptance remain unfinished. See the full handoff for details.

## Prompt for another account/session

> Read CONTINUE-HERE.md and the complete handoff in this project. Continue from
> the current implementation branch, check the newest Windows CI results first,
> preserve user data and security guards, and keep CONTINUE-HERE.md updated.

## Deployments (2026-12-27)

- **VPS (Contabo, 79.143.189.56)**: old apps removed; Docker stack from
  `DEPLOY-DOCKER.md` running in `/opt/brainstore/app`. HTTPS blocked: another
  machine answers on the same IP (IP conflict at the provider), so Let's
  Encrypt fails. After the provider fix: `docker compose restart caddy`.
- **Railway** (live: https://brainstore-app-production.up.railway.app, project trustworthy-celebration, auto-deploy from main): one-service mode added (`erp/deploy/railway/start.sh`,
  `erp/railway.json`, WhiteNoise behind `BRAINSTORE_SERVE_STATIC`); see
  `DEPLOY-RAILWAY.md`. Tested locally against PostgreSQL: first start, company
  provisioning to READY, second start keeps secrets.

## Agency sync fixes (2026-12-27, from the first real Railway pairing)

- Encryption keys must be URL-safe base64 (Fernet); SaaS settings refuse hex.
- Platform licence page shows the permanent ADMIN code (agency software licence).
- Pairing locked a nullable join (PostgreSQL 500); now `select_for_update(of=("self",))`.
- Bootstrap 409 now reports and logs the exact reason (e.g. no employee assigned).
- Branch-licensed agencies inherit the company's live module licences
  (`bundled.inherit_company_licences`, at bootstrap and heartbeat, within each
  key's agency limit). Before, an agency only ever got ADMIN.
- Child tables with several links (document lines, loyalty moves, parcel events,
  allocations, bank lines, contract allowances, loan instalments) had no company
  path and were never replicated; `_PARENT` names them. Peers paired earlier keep
  their old read list until re-paired. Guard: `apps/sync/tests/test_replication_coverage.py`.
- The SaaS platform never logged changes (`SYNC_ENABLED` defaulted off), so
  nothing created online after pairing reached agencies (pulls stayed at
  `since=1`). `saas.py` now defaults it on; `sync_backfill` re-queues rows
  changed since the oldest active pairing, run once by the Railway start
  script (marker `<volume>/.sync-backfill-1`). Online hard deletes made before
  the fix are not recoverable this way. Guard: `apps/sync/tests/test_backfill.py`.
- Company settings (synced tables outside `_WRITABLE`: stations, seat plans,
  fares, vehicles, articles, HR/accounting settings…) were editable at an
  agency but never uploaded. The user chose read-only offline: `guard._readonly_here`
  now refuses them on agency nodes with a "se gère en ligne" message (downloads
  still apply under suspend). Agency-side code: needs a new installer build.
  Guard: `apps/sync/tests/test_agency_readonly_settings.py`.
- Open design question: destination agencies do not receive incoming parcels
  (parcels belong to the origin branch), so offline handover happens only at origin.
- Module refresh used to move `licence-grant.json` aside while a newly licensed
  module downloaded, locking the whole agency (every page) meanwhile; this was
  also the intermittent CI failure at `owner-mfa-catalogue-activation`. A pure
  addition now keeps the old grant (`sync_loop._granted`); removals still set it
  aside. The qualification prints the HTTP status if that check fails again.
- Mobile Money / transfer sales at a counter landed on the cash till, so no
  balance showed them. `treasury.services.receiving_account` books them on the
  branch's own active Mobile Money / bank account (main first), else the till.
- Languages: About 730 catalogue entries added (`locale/en.json`, "branch" and
  "luggage" wording); stats PDF/XLSX exports follow the document language;
  activation/reset e-mails follow the recipient's language; agency setup and
  permission errors are written in French (source language) with English in the
  catalogue. Remaining French in English mode is deliberate: SMS templates,
  proper names, the language switcher.
- Deployed 2026-12-29 (974704e): Railway live; installer run 52593564147 passed
  every check, artifact agency-win64 18175702194 (expires 2027-01-12).
- VPS (brainstoregroup.com, vmi3702350) deployed 2026-12-31 at 974704e; backup
  /opt/brainstore/backups/pre-upgrade-20261231-0953.sql.gz. Provider IP conflict
  persists (other host key SHA256:EXr80b...): never bypass strict host keys.
  `genadmin` password set by the owner via /opt/brainstore/set-admin-password.sh.
- Two-step verification is now off by default: `CompanySettings.require_mfa`
  (core 0010), switched only by the General Administrator (platform home card for
  the platform, company "Agences et licences" card per company). A personal
  factor still counts. Not yet pushed/deployed.
