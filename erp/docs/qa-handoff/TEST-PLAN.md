# BrainStore ERP — Full-platform QA test plan

Version 1.0 · 21 December 2026 · Baseline application commit 79cd20b

**Purpose:** give an independent QA team a repeatable way to test the entire platform, reconcile its financial/data effects and return a release recommendation. This is an unexecuted plan. Historical developer test results are background evidence, not QA results.

## 1. What QA must return

Deliver one completed package per campaign:

1. Updated `execution-results.csv`, `company-week-log.csv`, `permission-matrix.csv`, `screen-inventory.csv`, `configuration-results.csv`, `requirements-traceability.csv` and `acceptance-results.csv`.
2. A separate row for every execution variant: role, company/branch, database, browser/device, language and build. Never overwrite an earlier failure with a retest pass.
3. Defect records using `DEFECT-TEMPLATE.md`, with reproducible steps, expected/actual results, affected UUIDs, redacted evidence and linked test IDs.
4. `RECONCILIATION.csv` with opening balances, every source effect, reversals and independently calculated closing balances.
5. `FINAL-REPORT-TEMPLATE.md`, completed with coverage, blockers, requirement results, residual risks and GO / CONDITIONAL GO / NO GO recommendation.
6. Redacted screenshots, relevant HTTP status/network traces, downloaded document examples, provider test references and operator drill reports. Keep credentials and personal payroll data out of shared logs.

The handoff ZIP contains these files plus an offline HTML copy of the plan/cases. CSV files are UTF-8 and quoted for Excel/LibreOffice; import with comma delimiter. Keep IDs as text. Duplicate the results template before each run; do not edit the canonical case definitions to make a failure pass.

## 2. Scope

| Business area | Included work |
|---|---|
| Pilotis — administration | Company/branch/currency setup; users/profiles/permissions; MFA and sessions; document configuration; import/export; recycle bin; audit; modules/licences; backups/jobs/maintenance; platform institutions/offers where operator-authorized |
| Transvia — transport | Reference fares/routes/seats; fleet records, documents, breakdowns/interventions; scheduling; departure checks; trip lifecycle/transboarding; tickets/reservations/open returns/refunds/loyalty; baggage; parcels/partial handovers/home delivery; counters/cash sessions; reporting |
| Mercantis — commerce and stock | Partners/catalogue/prices/promotions/packaging; purchase and sale document chains; stock lots/movements/transformation/counts/expiry; subscriptions; POS; collections/settlements/credit notes; bank reconciliation; reports |
| Talencia — HR and payroll | Personnel/contracts; external staff/interns; leave/absence/suspension/career changes/transfers; missions/training; configurable rules; payroll simulation/approval/closing/payment; loans/advances; employee self-service; declarations/reports |
| Equilibra — accounting | Fiscal years/accounts/journals/templates; entries/attachments/validation/correction; producer imports; statements/ledger/trial balance/financial statements; closing/reopening; branch/journal restrictions |
| Shared services | Treasury across modules; provider-confirmed Mobile Money; HTML document properties/layout; printing; email/internal messages/SMS; contacts/calendar/tasks/notifications; replication/offline recovery; portability; performance/accessibility/localisation/security boundaries |

`test-cases.csv` supplies business scenarios. `permission-matrix.csv` enumerates every manifest privilege. `screen-inventory.csv` enumerates registered navigation/report entries. `configuration-results.csv` supplies one record per configured reference function. Execute the universal protocols below for those inventories; do not substitute a screenshot of a menu for a completed transaction.

No finite case list proves every possible field combination. QA must extend cases for discovered paths, every supported document/route type, and boundary values in actual forms. Record additions with a new ID and review them with the QA lead.

## 3. Environments and entry criteria

The QA lead signs the environment sheet before execution. Record exact commit, migrations, module/licence versions, company UUIDs, clocks/timezone, feature flags, worker/scheduler state and provider mode.

| Environment | Required use |
|---|---|
| E1 — isolated functional clone | Fictional Amour Mezam QA and MOGHAMO QA companies; all five modules; independent browser sessions; safe email/SMS sinks; approved synthetic records. Never reuse a shared demo's live day for destructive tests. |
| E2 — production-like central | Intended supported PostgreSQL version, server/worker configuration, representative dataset and realistic connection counts. Run concurrency, locking and month-end load here; SQLite cannot certify those results. |
| E3 — branch/central rig | Central plus at least two independently provisioned branch servers/databases with scoped credentials, controllable WAN, local LAN clients, distinct branch origins and schema parity. Two browser tabs against one database are not two offline replicas. |
| E4 — devices and peripherals | Actual low-memory Android handset, branch PC, agreed browsers, A4/receipt printers, scanners if used, backup power and an isolated power-loss test machine. |
| E5 — external integrations | Approved provider test merchant/wallets, controlled mail/SMS accounts and bank statement samples. Record supported target/currency and whether the provider call is simulated, sandbox or approved live pilot. |
| E6 — recovery/maintenance | Disposable restore destination, protected database/media/key backups, upgrade package, monitoring and rollback procedure; no route to accidentally restore over production/shared QA. |

Suggested discovery matrix: desktop Chromium and Firefox, actual Android browser, normal and weak LAN/WAN, FR and EN, keyboard-only, narrow screen and200% zoom. Add the organization's other supported browsers. Record unavailable environments as BLOCKED with an owner/date.

Before starting: provision individual accounts from `ROLES-AND-DATA.md`; verify denied roles as carefully as allowed roles; agree expected payroll/accounting calculations with the accountant; freeze opening inventory/funds; confirm fixture selectors; check module availability; obtain an environment snapshot and recovery procedure. Credentials are delivered through an approved private channel, not this plan.

The recent LAN preview was `http://192.168.1.130:8785/`; addresses/processes are temporary. Ask the environment owner to confirm the current URL and build. The older8784 demo is a separate database. Do not conclude that a result from one proves behavior on the other.

## 4. Roles, independence and execution rules

Use normal employee accounts for business tests. Reserve a company superuser for explicit administrator/portability cases and a platform operator for operator-only cases. A superuser success is not evidence that ordinary profiles work; a superuser's broad company access is not an ordinary-employee permission failure.

Each module needs a preparer, approver and read-only viewer. Use both origin and destination branch staff. The accountant owns the calculation oracle; finance verifies actual cash/provider effects; an engineer other than the author retests high-severity fixes. The QA lead approves expected privilege assignments before the ACL matrix is executed.

Do not fix the application during this campaign. Record defects, retain evidence and retest a new build. Do not widen branch access or change journal/accounting rules merely to get a workflow to finish. A missing promised capability is FAIL with defect type GAP, not an automatic N/A. An unavailable merchant contract/hardware/host is BLOCKED until supplied; a safe disabled screen may pass its own safety case while the end-to-end requirement remains blocked.

Money movement, external message sending, device revocation, backup restore, uninstall, upgrades, WAN shaping and power interruption run only on the designated rig with the named environment owner's authorization. These instructions do not authorize real customer payments or production outages.

## 5. Execution phases and proposed staffing

A QA lead can start with 3–4 engineers for a two-week core campaign, then size from the smoke run and schedule specialist/provider/hardware windows. This is a planning assumption, not a completion guarantee. The eight-hour outage needs eight elapsed hours; monthly availability requires a real monitoring month; a quarterly restore claim needs retained historical evidence.

1. **Prepare:** establish environments, roles, fixture IDs and independent expected balances. Inventory every registered screen/function/permission and every document type.
2. **Smoke:** execute ENV cases plus one complete employee task in each of the five modules. Stop transaction testing if authentication, company isolation or basic posting is broken.
3. **Functional:** execute module cases and all reference/form protocols. Test each state transition with authorized, unauthorized and invalid-state actors.
4. **One-company week:** execute all seven days below, switching people/accounts. Keep an evidence trail and daily independent reconciliation.
5. **Integration and exceptions:** refunds, corrections, retries, branch transfers, attachments, reporting, recovery and boundaries.
6. **Nonfunctional/operations:** real devices, weak WAN, concurrent users, printers, provider lifecycle, offline shift, restore/upgrade and monitoring.
7. **Retest/regression:** reproduce the original defect on the old build if safe; verify the fix on the new build; repeat adjacent money/permission/state cases. Keep both execution rows.
8. **Report:** reconcile case/inventory totals, produce requirement verdicts, residual risks and a signed release recommendation.

## 6. Universal protocols — execute them for the inventories

### UP-01 — Every registered screen and report

1. Sign in as the intended role, navigate from the menu, and open the direct route. Confirm the module title, breadcrumb, language, help and current company/branch.
2. Check empty, one-record and multipage states. Search by full/partial reference and accented name. Combine date/status/branch filters; paginate; clear filters; refresh/back/forward.
3. Open a record and return. Confirm selected scope/filter remains understandable and totals match the matching rows, not all company data.
4. Exercise every exposed action, including print/export where permitted. For a report, independently reconcile at least one amount/count, including the selected cutoff and reversal treatment.
5. Repeat with a read-only user and another company/branch. Hiding a button alone is insufficient: a direct request must also be denied without data or effects.
6. Check keyboard order, visible focus, labels, compact layout, error text, narrow width and200% zoom. Record clipped controls/scroll traps.

Expected: correct scoped content, usable actions, preserved input/navigation, meaningful empty/error states, no500, no unauthorised data. Each inventory row needs evidence and a result. A read-only inventory pass does not satisfy the corresponding write workflow case.

### UP-02 — Every editable reference/configuration form

Run for every row in `configuration-results.csv` and every additional form discovered during UP-01. Consult the actual fields and model reference; record field-level observations in `FIELD-CHECKLIST.csv`.

1. Create a uniquely prefixed QA record with valid required fields; save, reopen and verify every entered/default value.
2. Omit each required field one at a time; try duplicate business keys; minimum/maximum and out-of-range numbers; impossible/reversed dates; whitespace; accents; long strings and zero/negative values where invalid. Check conditional required fields.
3. Pick related records only from permitted company/branch/module. An attempted out-of-scope identifier must be refused server-side. Confirm inactive/deleted choices follow the agreed rule.
4. Edit one value, cancel another edit, save a valid edit and reopen. Open two sessions and attempt a stale edit; require the agreed conflict/history behavior, never silent loss of a financial decision.
5. Test unreferenced deletion and recovery where supported; referenced deletion must preserve existing transactions or return a clear refusal. A posted financial original must not become editable through deletion/restore.
6. Verify audit/version effects for sensitive changes; reload/relogin and confirm persistence. If the object affects rates/layouts, prove its effect on a new transaction and preservation of old records.

A configuration function not exposed as CRUD (such as a settings singleton) uses its real actions; mark irrelevant substeps with a specific approved rationale, not the whole function N/A. Use separate result rows for failures in different fields.

### UP-03 — Every declared privilege

For each privilege row, identify a valid business operation and record fixture, allowed actor and denied actor. Module/function enablement and action permission are separate checks.

1. **Allow:** assigned company/branch user with required grants completes the action and sees the correct effect.
2. **Deny:** a same-company user with the single action grant removed cannot complete it through UI or direct request; state/balances remain unchanged.
3. **Branch:** repeat with another branch, including lists, objects, downloads and exports; only approved company-wide references are exempt.
4. **Company:** use MOGHAMO QA actor/IDs against Amour QA and vice versa; deny without leaking content.
5. **Revoke:** remove the grant while the actor is signed in; refresh/retry and verify the agreed immediate denial/MFA behavior. Repeat with a disabled account and ended session.

Each phase has its own result column. Platform-only authority is tested separately, not inferred from ADMIN privileges. Archived legacy privileges (for example old posted-entry invalidation) must not re-enable prohibited behavior even when granted. For actions controlled by ownership rather than a privilege, add a row and execute the same boundary checks.

### UP-04 — Every document type and output route

List all declared module types plus types discovered in Document configuration; use `document-inventory.csv`. For every applicable type: populate real-looking fixture data, print preview/PDF, choose its HTML layout, test one property, selected properties and copy-all; verify the copied syntax works when pasted; test loops/conditional visibility/layout/paper/logo/footer; save/reopen/version/restore; compare actual printed output with preview and source totals. Test missing optional fields, long/accénted names, multiple pages, zero/large amounts, FR/EN and authorised branch/user fallback.

Required outcomes: chosen properties and arrangement appear as configured, totals stay authoritative, no raw template variables or secret/internal properties leak, other companies/layouts remain unchanged. Printing and reprinting must never create another sale/payment. Run real-printer cases separately; a PDF pass is not a physical-printer pass.

## 7. Seven-day Amour Mezam company exercise

Use seven labelled business dates in a disposable period. HR/payroll is an end-of-period overlay; do not pretend a week is a whole statutory month. Moving the application clock requires an approved isolated rig; otherwise use valid business dates and record the execution time separately. Never change a shared host's clock.

| Day | Employees and work | Required cross-module checks |
|---|---|---|
|1 — open business | IT checks profiles/documents; both branch managers plan trips/counters; origin cashiers sell/reserve; receiver handles an arrival; buyer receives stock; shop sells; HR adds an employee; accountant records approved opening journals; staff use workspace | Unique references; exact opening fixtures; roles remain separate; at least one real operation in every module |
|2 — ordinary volume | Repeat both directions; bag and parcel registration; purchase→receipt→invoice; quote→order→delivery→invoice; HR leave request; employee message/calendar | Source amounts agree with treasury movements, stock and customer/supplier balances; no duplicate cash entry across modules |
|3 — exceptions | Wrong fare/cancel/refund; partial parcel handover; supplier return/customer credit note; damaged/expired lot; rejected leave; invalid payroll inputs | Original evidence retained; one reversal/arrival charge; correct invalid-state refusals; destination-only access works |
|4 — disruption | Approved branch WAN outage, saved POS cart, interrupted checkout/reload, controlled reconnect, last-unit stock conflict; other branch continues |50 labelled cash sales over 8 elapsed hours; known pending counts; both conflict attempts retained; no duplicate sale/receipt on retry |
|5 — approvals and pay | HR applies approved career event and simulates payroll; payroll approver checks; finance releases payments/loan deduction; accountant previews source imports; staff open own slips | Independent expected gross/net/deductions; enough funds; maker/approver expectations; no duplicate payment; no other employee's slip |
|6 — headquarters consolidation | Reconcile bank/provider, import each producer once, correct a posted journal through linked entries, review period reports, export scoped bundles | Source→settlement→treasury→ledger chain reconciled; original posted data preserved; branch exports exclude neighbours |
|7 — close and hand over | Arrive remaining trips, receive/deliver outstanding items, close/settle tills and shop day, resolve customer/supplier balances, take backup and restore to clean destination; management reviews | Explain every unclosed object, discrepancy, pending payment/job/conflict and draft import; compare restore and produce final report |

Use `company-week-log.csv` to record all22 normal roles over7 dates. Every employee logs in with their own account each active day. Capture at least one role-relevant daily task; do not give staff administrator rights to simulate their work. The next day's opening cash/stock must match the previous day's approved closing. A failed transaction is not silently rerun with a new reference: determine its first effect before retrying.

## 8. Independent financial and data oracles

Populate `RECONCILIATION.csv` before executing exceptions. Use approved configuration snapshots, not numbers copied back from the screen under test.

- **Treasury:** closing balance = opening + eligible receipts + inbound transfers − eligible expenses − outbound transfers, with actual reversal rules applied once. Reconcile each linked operation and source UUID; payment labels alone do not establish provider confirmation.
- **Stock:** closing quantity = opening + receipts + valid returns + transformation outputs − deliveries/sales − losses/expiry − transformation inputs, adjusted by an approved count. Reconcile by article, warehouse and lot; a reservation is distinct from physical stock.
- **Commercial:** net customer/supplier balance follows invoices, credit notes, allocations, advances and reversals. VAT/rounding comes from a frozen accountant-approved fixture. For a simple zero-tax POS case,2 units×10,000 XAF, received25,000: total20,000, change5,000, stock−2, treasury+20,000 exactly once.
- **Payroll:** expected net = independently approved earnings less employee deductions; employer liabilities remain separate. Pay only the approved amount and retain the exact rules used. Do not certify current statutory rates using this plan's sample figures.
- **Ledger:** every posted entry balances; period trial-balance debits equal credits; each import maps to source IDs/date/branch and its journal rules; reversing/correcting retains originals. A balanced entry can still use the wrong account, so the accountant reviews mappings.
- **Documents/exports:** displayed totals/IDs match their authoritative source; pagination preserves all intended records without repetitions; file-byte digests and links survive the tested portability operation.

Keep examples from different cases separate. The simple zero-tax fixture must not change the rate used by other tests.

## 9. Requirement and operational acceptance

`requirements-traceability.csv` maps all 20 NFRs to executable cases and the exact required evidence. `acceptance-results.csv` preserves the requirements document's T01–T18 identifiers; portability is **T15**, peak load **T17**, future country rules **T18**.

Use the bundled requirement snapshot as the acceptance authority. Preserve its targets:8-hour local shift/50 sales;50 queued sales within 5 minutes after stable reconnect;95/100 searches under3 seconds at 1 Mbps/300 ms; central recovery within 4 hours with≤15 minutes lost;9/10 unaided users after≤2 hours training; twice expected peak workload;30-minute critical acknowledgement;99.9% monthly central availability. Measure branch availability separately. Agree precise start/end/latency/rounding definitions before the trial.

Use actual representative devices and a production-like database. The read benchmark and bundle comparison helpers in the repository provide supporting HTTP/data evidence only; they do not establish browser render time, completeness of an uncollected page chain, eight-hour operation, physical stock or recovery objectives.

Run full-month migration into a prepared operational destination separately from inspection upload. A successful inspection-only ZIP import is not a successful operational migration or a T15 pass. Test future payroll Regulations separately from broader tax-scale/company/country scheduling. If another promised rule family is unsupported, record a GAP.

For T11, use retained archive samples/fixtures of the requested age and an accountant-approved retention policy; QA cannot create ten elapsed years of production history during a campaign. For legal/privacy/hosting/cost/support approvals, collect named-owner evidence; do not make a legal certification based on a UI checkbox.

## 10. Statuses, evidence and defect triage

| Status | Meaning |
|---|---|
|NOT_RUN|No execution evidence yet; default for every supplied result row.|
|PASS|Every required step/expected result for that execution variant is verified and evidence is linked.|
|FAIL|Observed result differs, including a missing required capability; link defect(s).|
|BLOCKED|Execution cannot reach a verdict because of a specific dependency/environment; name owner and next action.|
|N/A|QA lead and business owner explicitly approve non-applicability, with reason and requirement impact; never use for inconvenient/unavailable requirements.|

For each execution record timestamp/timezone, commit/environment, company/branch, actual role/user alias, language/device/browser/DB, data IDs, actual result, before/after evidence, status and defect link. Record visible behaviour and relevant server response; never paste session cookies, password/MFA secrets, provider keys or unredacted employee/customer data. Use synthetic aliases in shared evidence and keep any necessary originals protected.

Severity and test priority differ. P0 cases are release gates; P1 cases are core functionality; P2 cases are extended coverage. **S1 Critical:** cross-company disclosure, lost/duplicated money, irreversible evidence loss, unusable core platform. **S2 High:** essential role/workflow blocked, incorrect payroll/stock/accounting, serious scope/approval bypass. **S3 Medium:** contained incorrect behavior with an acceptable workaround. **S4 Low:** presentation/copy issue with no material workflow impact. Triage with QA lead, product owner and finance/security owner when affected; do not lower severity simply because reproduction needs two users.

A known issue is still executed. Mark reproducible as FAIL linked to the existing defect; resolved as PASS with fresh evidence; untestable as BLOCKED. Historical baggage destination access, SQLite write contention and payroll-import journal mappings are mandatory retests, not assumptions of either failure or success.

## 11. Release gates and reporting mathematics

- All P0/P1 core and applicable inventory/requirement tests executed; no open S1/S2 defects. No unexplained cash, stock, payroll or ledger discrepancy; no unresolved company isolation/MFA/posted-evidence failure.
- Every applicable screen/function/document/privilege has a result or approved exception. All blocked/not-run items remain visible. Required operational acceptance not performed means **not accepted**, even if core functional checks are green.
- Any lower-severity waiver needs defect ID, affected users, workaround, owner, expiry and explicit business approval. QA recommends; the release owner signs acceptance.
- Count executions separately from distinct case IDs. Applicable planned = PASS+FAIL+BLOCKED+NOT_RUN; show approved N/A separately. Execution rate=(PASS+FAIL)/applicable planned. Pass rate=PASS/(PASS+FAIL). If a denominator is zero, report “not measured”, never100%.
- Show results by module, role, company/branch, language/device/database and priority, plus requirement verdicts. A rerun is a new execution linked to its earlier row; the latest approved retest can drive the release view while history remains available.

Stop affected testing immediately for suspected cross-company leakage, unexplained financial duplication/loss or destructive recovery behavior. Preserve evidence, isolate the test rig and triage before other engineers reuse that data.

## 12. References and handoff ownership

The package includes a frozen requirement document, the known implementation baseline and the detailed case library. Repository references: current task manuals, field reference, feature procedures and operational acceptance tools under `erp/docs/` and `erp/scripts/acceptance/`. The environment owner must provide access to the matching build/manuals, individual credentials and approved provider/operator arrangements.

QA lead: ______ · Product owner: ______ · Finance/accounting owner: ______ · Security/operations owner: ______

Campaign ID: ______ · Agreed scope/build: ______ · Start/end: ______ · Acceptance authority: ______
