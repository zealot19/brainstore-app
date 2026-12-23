# Brainstore — Local QA execution and results file

Version 1.0 · 23 December 2026 · Unexecuted test plan

**Give this entire file to QA.** It contains the local test procedure, synthetic data, role sheet, detailed cases, a current screen checklist, result fields, defect template, reconciliation sheets and final decision. No other test-plan files are needed. The operator must still provide the actual environment and credentials privately.

## 1. What this campaign can approve

Test the **central SaaS application running locally before hosting**: company creation, module licensing, employee roles, all five modules, documents, recoverability and cross-module correctness. Running the central server on your PC is different from running an installed offline agency node.

A local pass authorizes moving to a **hosted staging test**, subject to the signed decision below. It does **not** certify production hosting, public HTTPS, Windows installation, a branch working through an internet outage, synchronization or complete offline financial operation. Later hosted and online/offline tests are listed separately in section 13 and must not be counted as local passes.

This is a new QA campaign. **Every case and screen starts NOT_RUN.** Prior developer tests and old QA results are background evidence only. QA records defects; QA does not fix the application during the run.

### Run sheet — complete before testing

| Item | Value to complete |
|---|---|
| Run ID / report version | QA-LOCAL-YYYYMMDD-A / ____ |
| QA lead / testers / dates | ____ |
| Application source commit | ____; must include `dcdbf24` or a verified descendant for licence issuance |
| Base URL supplied by operator | ____ |
| General Administration URL | BASE/platform/ |
| Amour company URL / slug / reference | ____ |
| MOGHAMO company URL / slug / reference | ____ |
| Server mode | Central SaaS; operator confirms SAAS_ENABLED=True, AGENCY_MODE=False |
| Database engine/version | ____; state SQLite or PostgreSQL explicitly |
| Web and worker source/restart times | ____ / ____ |
| Browser versions / OS / screen sizes | ____ |
| Country / currency / timezone | Cameroon / XAF / Africa/Douala; confirm actual values |
| Run business dates / QA payroll period | ____; do not change the shared host clock |
| Test snapshot and restore destination references | ____; no secrets or private backup contents |
| Safe mail/SMS sink / provider sandbox | ____ / BLOCKED |
| Physical printers / second LAN PC available | ____ / BLOCKED |
| Maximum backup/export job wait | Agreed before testing: ____ minutes |
| Performance targets / dataset / concurrent users | ____ |
| Intended access/approval policy approved by | ____ |

**Starting here now:** the last reloaded preview was `http://127.0.0.1:8794/`, with General Administration at `http://127.0.0.1:8794/platform/`. The operator must confirm it is still running and identify its current build. `127.0.0.1` works only on that same computer. A second PC requires a separately confirmed LAN URL/listener. Do not use an old address or change the original application to make this run work.

Use individual browser profiles/private sessions. Obtain the General Admin and test-user credentials privately; **do not enter passwords, MFA secrets, invitation links, licence codes, synchronization tokens, database passwords or private keys in this file or screenshots.** Record references/redacted evidence only.

## 2. Execution order and verdict rules

1. Complete ENV-01 through ENV-04 and the run/role sheets. Stop affected tests if the environment is wrong.
2. Run the smoke set: SAAS-01, SAAS-04, SAAS-05, SAAS-06, SEC-05, DOC-01, TRN-03, TRN-08, BIZ-04, HR-05, ACC-02 and INT-01. Their prerequisite setup cases are also required.
3. Execute all detailed cases below with normal employee accounts. Use General Admin/company owner only for their designated tasks.
4. Apply protocols S, F and D to every applicable screen/form/document in the registers. A menu opening is not a completed business workflow.
5. Execute the local business-week exercise, reconcile totals, retest each defect on an identified new build, and complete the final report.

| Status | Meaning |
|---|---|
| NOT_RUN | Not executed; no inferred pass. |
| PASS | All steps and expected outcomes verified, with actual result and evidence reference. |
| FAIL | Reproduced incorrect behavior, including a missing promised feature (defect type GAP). |
| BLOCKED | A named missing account, prerequisite, fixture, service, device or environment prevented execution. Record owner and unblock action. |
| N/A | QA lead approved a specific reason the case does not apply to the agreed product scope; not a substitute for missing implementation. |
| DEFERRED | Explicit later hosted/offline scope in section 13. Never included in the local pass count. |

P0 cases are mandatory critical acceptance checks; P1 are other core checks. Test priority is separate from defect severity. Use S0 for data loss/cross-company or credential exposure, S1 for blocked core work/wrong money/stock/payroll/duplicates, S2 for a significant usable-workaround defect and S3 for a minor cosmetic issue. Escalate S0/S1 immediately; preserve affected records. Do not continue creating financial effects when the result of an earlier attempt is uncertain.

For every case fill actual behavior, actor/company/branch, execution time, evidence and defect ID. For retests, append a dated entry with the new commit; **retain the original failure**. Do not replace a failed result with a bare PASS.

## 3. Synthetic companies, employees and opening data

Create fresh **Amour Mezam QA RUN** and **MOGHAMO QA RUN**. Replace RUN with your run ID in every business key. Give each company distinct identifiers even when display names match. Existing Amour/MOGHAMO demo data is not a clean opening fixture. Use no real employees, customer contacts or production financial periods.

### Role sheet

These are functional aliases, not claims that matching preset profile names already exist. The authorized administrator creates users/profiles and assigns the specific read/create/edit/approve/pay/export actions and branch/warehouse/journal scope. Record the actual usernames, never their passwords. A role successfully using the app as a superuser does not prove ordinary permissions work.

| Alias | Daily work and scope | Explicit denial | Actual username |
|---|---|---|---|
| GENERAL | General Administration; create companies/agencies; generate/retrieve licences | No ordinary employee impersonation | ____ |
| OWNER-A / OWNER-B | Designated administrator of Amour / MOGHAMO | Other company and General Administration | ____ / ____ |
| IT | Amour configuration, profiles/users/documents as granted | Financial posting and private payroll without grant | ____ |
| DLA-MANAGER / BDA-MANAGER | Own agency operational approvals/reports | Unassigned agency/private records | ____ / ____ |
| DLA-CASHIER / BDA-CASHIER | Own counter, tickets and cash session | Refund approval, HR and account-rule changes | ____ / ____ |
| BDA-RECEIVER | Incoming parcels/baggage and destination handover | Origin administration and unrelated deliveries | ____ |
| Origin baggage/parcel clerk | Granted origin registration/dispatch | Unassigned branch handovers | ____ |
| DISPATCH / FLEET | Trips, vehicles, compliance and interventions | Cash approval and payroll | ____ / ____ |
| BUYER | Supplier/purchase preparation | Payment release | ____ |
| SALES | Customer, quote/order/invoice preparation | Unapproved refund/credit override | ____ |
| STORE | Assigned warehouse receipts/issues/counts | Other warehouse and cash/payment release | ____ |
| SHOP | POS at assigned desk | Stock-policy change and payroll | ____ |
| HR / PAY-PREP | Personnel/contracts/leave and payroll preparation | Final approval/payment unless explicitly agreed | ____ / ____ |
| PAY-APPROVER | Approved payroll review/validation | Payment release unless separately granted | ____ |
| FINANCE | Approved payment/refund release, cash/bank reconciliation | Direct mutation of posted accounting originals | ____ |
| ACCOUNTANT | Assigned journals, imports, corrections and statements | Unassigned journal/branch and provider-state override | ____ |
| AUDITOR | Approved read/export only | Create/edit/delete/approve/pay | ____ |
| EMPLOYEE-A / EMPLOYEE-B | Own workspace, leave requests and documents | Each other’s private HR/payslips | ____ / ____ |
| NO-RIGHTS | Authenticated account without protected action grants | All protected business/admin actions | ____ |
| FOREIGN | Normal MOGHAMO employee | All Amour private records/downloads | ____ |

Company policy must say which actions require a distinct preparer and approver. Record approval here: ____ . If required separation cannot be configured/enforced, file a GAP; do not redefine the policy during execution. If a tester covers two roles, they must still sign in through the distinct accounts/sessions.

### Opening-data sheet

| Fixture | Controlled starting value | Actual reference / independently approved value |
|---|---|---|
| Amour agencies | Douala and Bamenda with unique codes | ____ |
| Transport | QA route Douala–Bamenda, vehicle/seats, eligible driver/trip, valid compliance | ____ |
| Simple ticket | 10,000 XAF; no discount/loyalty in arithmetic fixture | ____ |
| Till and treasuries | Opening funds and denominations recorded before any sale | ____ |
| Parcel/baggage | Synthetic sender/recipient; approved fee, quantity and destination | ____ |
| POS article | Dedicated 10 units; 10,000 XAF/unit; zero tax/discount | ____ |
| POS checkout | Quantity 2; tender 25,000; expected total 20,000/change 5,000/stock 8 | ____ |
| Purchase and document-chain articles | Separate from the untouched simple POS stock fixture | ____ |
| Personnel | Two synthetic employees, contracts and private harmless attachments | ____ |
| Payroll | Isolated period, approved earnings/deductions/employer-charge/net calculation sheet | ____ |
| Accounting | Open QA year/period; approved chart/journal; test debit=credit 10,000 | ____ |
| References | Run-prefixed customers, suppliers, warehouse, lot and test bank lines | ____ |
| Files | Distinct harmless text/PDF attachments, including same filename/different content across companies | ____ |

The accountant approves tax/rate/payroll formulas and expected results. This plan deliberately supplies no legal rates or claim of statutory certification. Use supported opening/receipt/payment workflows rather than direct database edits. Use separate fixtures for destructive tests so one scenario does not invalidate another’s expected opening balance.

## 4. Universal protocols

### Protocol S — Every screen/list/report

1. Sign in as the intended normal role. Navigate from its module menu; record current company and branch. Test the direct company-prefixed URL too.
2. Exercise empty, populated and multipage states where applicable; search, date/status/branch filters, pagination, record open/back and filter reset.
3. Execute its real primary action, then reopen/relogin to verify persistence. For reports compare one independently calculated quantity/amount and the selected cutoff.
4. Repeat with a read-only/no-rights actor and a foreign company/branch. Check object actions and downloads, not just hidden buttons.
5. Inspect FR/EN, compact desktop layout, narrow width, keyboard focus/labels and readable errors; check print/export scope if exposed.

Expected: usable, correctly scoped behavior; no HTTP 500, foreign data or unauthorized state change. A controlled 403/404/login boundary can be correct denial; record the actual behavior. Add missing/unregistered pages discovered during testing to the inventory.

### Protocol F — Every editable form/reference

1. List its required, optional and conditional fields. Create a valid run-prefixed record and compare **every saved field** after reopening.
2. Individually test omitted required values, duplicates, whitespace/accents, lengths, zero/negative/large numeric values, impossible/reversed dates and conditional requirements using the field’s actual limits.
3. Check related-object choices, inactive/deleted values and correct company/agency. Use only authorized synthetic QA IDs for denied-scope attempts.
4. Edit/save, edit/cancel and reopen; in two sessions test stale edits on sensitive forms. Invalid submissions must not partially post data.
5. Test deletion/recovery where promised; verify protected/posted records are refused and linked history remains intact. Record audit/version effects for sensitive edits.

Expected: all fields behave consistently, errors identify the affected field and entered values are preserved where appropriate. Do this for all modules, not just one company form. Log each form and any untested fields below.

### Protocol D — Every actual document/output type

1. Record type, source reference, authorized role, company/agency, paper format and language. Print baseline output and reconcile source amounts.
2. Copy one/selected/all available properties; use the supported copied syntax in a QA HTML layout. Choose visibility/arrangement, save, reopen and print real output.
3. Test optional/missing fields, long/accénted names, multiple lines/pages, logo/footer/signatures, FR/EN and authorized user/branch fallback.
4. Compare preview/PDF and a physical print where hardware is supplied. Restore the standard layout after retaining redacted evidence.

Expected: correct properties/layout/output and amounts without extra transactions or foreign data. Invalid layout input must give a controlled error rather than a broken business page. PDF printing does not certify receipt-printer hardware.

## 5. Detailed executable cases

Use the named module and the exact visible action on your build. Common French actions are **Enregistrer**, **Valider**, **Clôturer**, **Imprimer** and **Annuler**. If a named action is missing or different, record the actual label/path; do not invent a hidden route or use database edits. “Prerequisite unavailable” is BLOCKED, not PASS.

### A. Confirm the local test environment

#### ENV-01 — Confirm the correct application and build [P0]

**Actor:** QA lead + environment operator. **Before starting:** A disposable central SaaS test instance is running.

1. Open the operator-confirmed base URL, then `/platform/`. Record the URL, source commit, database engine, web restart time and worker restart time in the run sheet.
2. Confirm this instance is central SaaS mode, with company-prefixed URLs, rather than an installed agency node. Ask the operator to confirm `SAAS_ENABLED=True` and `AGENCY_MODE=False`.
3. Confirm the build contains licence-generation commit `dcdbf24` or a verified descendant. Sign in and locate **Générer et retrouver les licences** for a READY test company.

**Expected:** The correct build and mode are identified. Missing generation controls, an old worker or a different checkout block the affected tests; they are not passes.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### ENV-02 — Verify accounts, safe data and recovery [P0]

**Actor:** QA lead + operator. **Before starting:** Operator has a test snapshot and a disposable restore destination.

1. Confirm the companies and every account in the role sheet are synthetic; receive passwords and MFA information privately.
2. Confirm test email/SMS goes to a sink and payment providers are disabled or approved sandbox only.
3. Ask the operator to confirm a recoverable snapshot of test databases, files and required protected keys. Record the snapshot reference, not its private contents.

**Expected:** QA can test without changing original application data, paying real recipients or sending real customer messages.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### ENV-03 — Check browser sessions and local access [P1]

**Actor:** QA tester. **Before starting:** Separate browser profiles or private windows are available.

1. Open the app in Chromium and Firefox, or record an unavailable browser as BLOCKED.
2. Sign in with two distinct employees using separate sessions. Refresh and reopen their company pages.
3. If testing from a second PC, use the operator-supplied LAN address and record the result; do not use `127.0.0.1` from that PC to reach the server.

**Expected:** Sessions keep the correct identities. The current loopback-only preview is usable on its host; missing LAN exposure blocks only LAN cases. It does not prove network access.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### ENV-04 — Check the background worker [P0]

**Actor:** Company administrator + operator. **Before starting:** Central SaaS worker is running against the same test environment.

1. Open **Sauvegardes** and request one test backup through the UI.
2. Refresh until its final state, within the maximum wait agreed in the run sheet.
3. Record its reference and start/end timestamps; if it remains queued, ask the operator for service health without changing its status manually.

**Expected:** The job actually starts and completes, or displays a useful failure/delay. A permanently queued job is not a successful backup.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

### B. Create companies and manage module licences

#### SAAS-01 — Create a Cameroon company [P0]

**Actor:** GENERAL. **Before starting:** Unique run namespace; central worker available.

1. At `/platform/`, click **Créer une entreprise**. Create Amour Mezam QA RUN with a unique company code and URL slug. Enter a synthetic owner name, username and private test e-mail.
2. Review **Configuration du pays**, initial language and requested modules. Check XAF, +237, nine national phone digits and Africa/Douala.
3. Click **Créer l’entreprise**. Wait for **Prêt**. Record the company URL and reference; return to **Entreprises**.

**Expected:** One company reaches READY with Cameroon defaults. Submission alone is not READY. Administration is included; requested paid modules are not automatically licensed.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### SAAS-02 — Reject duplicate company identities [P1]

**Actor:** GENERAL. **Before starting:** SAAS-01 completed.

1. Submit another company with the existing company slug, then with an existing company code, using separate attempts.
2. Try a blank required field and an invalid/reserved slug suggested by the form rules.
3. Return to the list and compare company/job counts with the opening counts.

**Expected:** Clear validation prevents duplicate or invalid identities. No second live company or unintended database is created.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### SAAS-03 — Create a second company and prove separation [P0]

**Actor:** GENERAL + owner of each company. **Before starting:** Fresh MOGHAMO QA RUN identity.

1. Create MOGHAMO QA RUN with its own owner; use the same owner username as Amour if the UI permits separate-company usernames.
2. Open both company URLs in separate sessions and add similarly named QA contacts or references.
3. Ask the operator to attest distinct physical company databases. Record only database aliases or a redacted attestation, never connection strings.

**Expected:** The companies have separate identities and databases. The same username, if supported, does not merge accounts or sessions. A UI-only comparison cannot certify physical database separation.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### SAAS-04 — Hand over the company to its administrator [P0]

**Actor:** GENERAL + OWNER-A. **Before starting:** Company READY and owner not yet activated.

1. On the company preparation/details page, click **Créer l’invitation** and deliver the private invitation directly to the assigned owner.
2. In a separate session, open it, confirm the company, set a password using **Activer mon compte**, then complete required sign-in/MFA.
3. Reuse the consumed invitation in another session. Check that the company owner cannot open the General Administration company-creation page.

**Expected:** The designated owner activates once. Reuse is refused. Company ownership does not grant General Administrator authority. Do not paste the invitation into this report.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### SAAS-05 — Verify free Administration and the initial business lock [P0]

**Actor:** OWNER-A + GENERAL. **Before starting:** Fresh company without any valid business-module licence.

1. Open Administration, company settings and the authorized licence-recovery page.
2. Try a business-module page directly as an otherwise authorized user.
3. As GENERAL, open **Agences et licences** and inspect Administration and the module-generation list.

**Expected:** Administration is free and permanent. Business access is locked without a valid business licence. Administration is excluded from paid generation; recovery remains available to authorized administrators.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### SAAS-06 — Generate a separate licence for every business module [P0]

**Actor:** GENERAL. **Before starting:** Fresh company; choose valid future dates.

1. Open **Agences et licences** → **Générer et retrouver les licences**. Choose **Entreprise (SaaS)**, click **Afficher**, and check **Destination**.
2. Generate and activate Transvia, Mercantis, Talencia and Equilibra, using different expiration dates. Set one to 25 users and 2 agencies; use 0/unlimited for the others.
3. Read **Licences actuelles** after each save. Sign in with appropriately authorized staff and open the newly licensed module.

**Expected:** Each module has its own saved code, correct expiry and limits. Activation enables the module for authorized staff; it does not grant employees new permissions.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### SAAS-07 — Retrieve and copy lost codes [P0]

**Actor:** GENERAL. **Before starting:** At least two current generated module codes.

1. Click **Copier** beside one code and paste into a private temporary local note. Note a redacted fingerprint for comparison.
2. Open **Copier toutes les licences pour les transmettre**, click **Copier toutes les licences**, and check the private pasted summary includes the correct company/modules/expiries.
3. Leave the page, sign out, sign back in and return to the same destination. Compare the saved codes with the private note; then discard it securely.

**Expected:** The same current codes remain available without regeneration. Copy-one and copy-all work. Clipboard denial offers usable selection/manual copying. No message is sent automatically. Do not attach raw codes to QA results.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### SAAS-08 — Validate expiry dates, limits and renewal [P1]

**Actor:** GENERAL. **Before starting:** One current module licence; retain a private comparison reference.

1. Submit an empty expiration date, a past date, negative limits and out-of-range limits in separate attempts.
2. After each refusal, reopen the current licence and check it has not changed.
3. Renew the same module with a later date and valid limits. Revisit the page and inspect the new saved expiry/code.

**Expected:** Invalid input changes nothing. Renewal replaces the current stored licence for that module/destination and preserves the other modules. The screen lists current codes, not a full issuance history.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### SAAS-09 — Keep agency assignments separate from company licences [P0]

**Actor:** GENERAL. **Before starting:** Two QA agencies exist; use fresh unlicensed destinations if necessary.

1. In **Agences et licences**, create Douala and Bamenda with distinct codes and cities.
2. Select Douala in **Entreprise ou agence**, click **Afficher**, and generate one module licence.
3. Switch to Bamenda, then **Entreprise (SaaS)**. Compare their module assignment and saved-code state.

**Expected:** Only the selected agency receives that assignment. Another agency and the company licence are not silently activated. Agency download/pairing is deferred; this case checks central assignment only.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### SAAS-10 — Restrict licence issuance and saved-code disclosure [P0]

**Actor:** OWNER-A + CASHIER + FOREIGN. **Before starting:** Accounts have their intended normal rights.

1. As the company owner, open the normal company licence page and check its legitimate activation/recovery functions.
2. As owner and cashier, try the General Administration management URL copied from GENERAL’s test session.
3. As a MOGHAMO user, try the Amour licence-management URL.

**Expected:** Only GENERAL can generate or retrieve saved plaintext codes through this General Administration feature. Other users receive a controlled denial/sign-in boundary with no code disclosure and no state change.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### SAAS-11 — Verify expiration enforcement without changing the shared clock [P0]

**Actor:** GENERAL + OWNER-A + operator. **Before starting:** Operator supplies an approved isolated expired-licence fixture or a dedicated expiry test rig.

1. On the isolated rig, test one expired module while another remains valid; try both with appropriately authorized staff.
2. Test a company with no remaining valid business-module licences and reopen Administration/recovery.
3. As GENERAL retrieve the expired saved code, renew normally, and retry access.

**Expected:** Expired module access is refused; remaining valid modules follow their own rights. Zero valid business licences lock business access while recovery survives. Copying an expired code does not renew it. If no safe expiry rig exists, mark BLOCKED; do not change the shared computer date.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

### C. Use normal employee accounts and verify boundaries

#### SEC-01 — Log in, log out and handle invalid credentials [P0]

**Actor:** Each role in the role sheet. **Before starting:** Individual accounts and their assigned company URLs.

1. Each person signs in through their own company URL and checks name, company, agency and initial landing page.
2. Try an incorrect password, then a correct login; sign out and use Back/Refresh on a protected page.
3. Open a protected deep link in a fresh signed-out session.

**Expected:** Correct users enter their own context. Invalid credentials do not create a session. Logout and protected links enforce authentication without exposing saved page data.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### SEC-02 — Complete MFA, password change and screen lock [P0]

**Actor:** OWNER-A or another privileged role. **Before starting:** Required MFA can be completed using private test material.

1. Sign in to a privileged task and complete required MFA. Try skipping the MFA step using a known business URL.
2. Lock and unlock the screen at an ordinary session and, if supported, during the MFA flow.
3. Change the password through **Mon profil** or the exposed password action; sign out and test the old and new passwords.

**Expected:** MFA cannot be skipped by unlocking or changing URLs. Password policy errors appear clearly; old credentials fail after a successful change. Required security checks remain enabled.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### SEC-03 — Separate preparer, approver and viewer [P0]

**Actor:** CASHIER / HR / ACCOUNTANT / APPROVER / AUDITOR. **Before starting:** QA lead signs the intended permission matrix first.

1. For a sale, a payroll approval and an accounting validation, perform the allowed action as its intended actor.
2. Repeat each through the menu and direct page with AUDITOR and NO-RIGHTS.
3. If company policy requires separate approval, attempt self-approval by the preparer and record the exact result.

**Expected:** Allowed roles work and denied roles cannot cause a change. A promised but unenforceable separation is a GAP; do not change the policy or give everyone administrator rights to pass.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### SEC-04 — Enforce agency and warehouse scope [P0]

**Actor:** DLA-MANAGER + BDA-MANAGER + STORE. **Before starting:** Two branches and branch-specific records.

1. Create a branch-only draft/record in Douala. Try its list, detail, edit and export through Bamenda staff.
2. For warehouse-restricted staff, try stock from an unassigned warehouse.
3. As a destination receiver, open an incoming parcel genuinely addressed to Bamenda.

**Expected:** Unassigned private records and actions are denied. Legitimate destination receiving and explicitly shared references still work according to the signed role matrix.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### SEC-05 — Prevent cross-company record and file access [P0]

**Actor:** OWNER-A + OWNER-B + FOREIGN. **Before starting:** Distinct test records and attachments in both companies.

1. Copy Amour test record, attachment, report and download URLs.
2. Open them as MOGHAMO users; also try the corresponding company-prefix change using known authorized QA record IDs.
3. Return to each normal company session and verify its own records and file bytes.

**Expected:** No foreign records, attachments, report totals or private file bytes appear. Denial is controlled; a blank list alone does not prove object/download authorization.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### SEC-06 — Enforce a disabled account and removed rights [P1]

**Actor:** IT + ordinary employee. **Before starting:** IT has only approved account/profile management rights.

1. Keep an employee signed in, then remove one action right through the approved profile/user controls.
2. Refresh and retry that action from the existing employee session.
3. Disable the employee account and retry a protected page and fresh login.

**Expected:** Removed grants and account disabling take effect under the documented session policy. No stale session continues prohibited processing; audit identifies the administrator.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### SEC-07 — Restrict dashboards, audit and private HR [P0]

**Actor:** NO-RIGHTS + AUDITOR + EMPLOYEE-A. **Before starting:** Dashboard and HR records exist.

1. Open Administration dashboard and history/users/profiles/backups panels with NO-RIGHTS.
2. As EMPLOYEE-A try EMPLOYEE-B’s payslip, personnel file and attachment URLs.
3. As AUDITOR verify that report access does not permit editing or payroll disclosure beyond the approved matrix.

**Expected:** Panels and private employee records follow actual read rights and ownership; dashboard summaries do not leak privileged data.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

### D. Configure and recover ordinary records

#### ADM-01 — Save and reopen company settings [P1]

**Actor:** OWNER-A or IT. **Before starting:** QA fixture company.

1. Open **Paramétrage**; change a test company display field and save.
2. Navigate away, sign in again and verify the value persists.
3. Confirm MOGHAMO’s corresponding value and previously issued documents remain unchanged.

**Expected:** Settings persist only in the intended company. Historical documents follow their documented snapshot/reprint rules.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### ADM-02 — Prevent lost settings updates [P1]

**Actor:** Two authorized settings editors. **Before starting:** Both open the same settings version.

1. Open **Paramétrage** in two independent sessions.
2. Save a change in session A. In session B submit a different edit from its stale form.
3. Reopen the settings and compare both values and the displayed conflict message.

**Expected:** The stale save is refused or explicitly reconciled; it does not silently erase the first user’s saved changes.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### ADM-03 — Create references and validate every form [P1]

**Actor:** IT + relevant module preparer. **Before starting:** Use protocol F in this file for each editable form discovered.

1. Create a QA agency/reference with valid required values, then reopen it and compare all entered/default fields.
2. Test missing required values, duplicates, whitespace, accented names, date order and numeric bounds separately.
3. Edit, cancel an edit, then save an edit and reopen; log every discovered form in the supplementary-form table.

**Expected:** Valid values persist; errors stay on the right fields without losing unrelated input. Invalid attempts leave no partial record. Complete the form protocol across every module, not just one reference.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### ADM-04 — Check Cameroon phone, currency and dates [P1]

**Actor:** IT + HR + CASHIER. **Before starting:** Cameroon settings active; synthetic contacts only.

1. Enter a valid nine-digit national contact and its +237 formatted equivalent in contacts, personnel and a transport customer form.
2. Test eight- and ten-digit ordinary Cameroon national numbers. Test an explicit foreign number through the supported international format.
3. Inspect XAF amounts, dates/timezone and initial FR/EN behavior after saving and reopening.

**Expected:** Normalization and validation are consistent with the selected country and supported exceptions. Legitimate foreign numbers are not silently rewritten as Cameroon numbers. This is a product-settings test, not statutory payroll certification.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### ADM-05 — Apply dated currency rates [P1]

**Actor:** Authorized settings editor. **Before starting:** A synthetic non-XAF currency and accountant-approved expected conversion.

1. Create/update a rate with **Date d’effet du taux**.
2. Use dates before and after that rate in an eligible test transaction or report.
3. Compare the effective rate and rounding against the approved expected calculation.

**Expected:** The correct dated rate is applied; older posted evidence is not silently recalculated.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### ADM-06 — Soft-delete and restore an eligible record [P0]

**Actor:** Authorized editor + NO-RIGHTS. **Before starting:** Unreferenced QA draft/reference; record its ID and relationships.

1. Delete the eligible record using its normal action. Search the ordinary list and **Corbeille**.
2. Restore it and compare its identity, fields and relationships. Reopen/relogin.
3. Try restore as NO-RIGHTS and from the other company; separately attempt deletion of a posted/protected financial record.

**Expected:** Eligible records can be recovered with the same identity and no duplicate financial effect. Unauthorized restore and prohibited financial deletion are refused. Record unsupported promised model recovery as a GAP.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### ADM-07 — Handle restore conflicts clearly [P1]

**Actor:** Authorized editor. **Before starting:** Disposable uniquely named reference.

1. Delete the reference, create a permitted replacement with the same business key, then attempt to restore the original.
2. Read the conflict message and inspect both records after refusal.
3. Resolve through a supported business-key rename/remove process and retry if allowed.

**Expected:** The conflict names the conflicting business value meaningfully, preserves both identities and avoids a raw database-constraint error.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### ADM-08 — Preview and import validated data [P1]

**Actor:** Authorized importer. **Before starting:** A downloaded template and three synthetic rows for a nonfinancial QA reference.

1. Prepare one valid row, one row missing a required value and one duplicate/invalid reference row using the actual template columns.
2. Open **Portabilité**, preview the import and record row errors; verify preview creates no records.
3. Correct the rows, import once, compare the exact created rows, and retry the same import to check its documented duplicate behavior.

**Expected:** Preview uses the real import validation. Invalid input is identified before persistence; no partial unexpected records or silent duplicates appear.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### ADM-09 — Review audit history [P1]

**Actor:** Authorized auditor. **Before starting:** Several test creates, edits, licence actions and a denied sensitive attempt.

1. Open **Historique**, filter by actor/date/module and locate the approved test operations.
2. Compare actor, company, object reference, timestamp and meaningful label with the actual actions.
3. Switch FR/EN and inspect labels; confirm denied roles cannot read the history and no raw passwords/licence codes/invitation tokens appear.

**Expected:** Sensitive operations are attributable to the real actor and correct company. History is usable in both languages and does not disclose credentials.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### ADM-10 — Create an employee login and assign a profile [P0]

**Actor:** OWNER-A or authorized IT. **Before starting:** The intended branch/action matrix is approved.

1. Open **Sécurité → Profils**, create a run-prefixed cashier profile and grant only the approved module actions and branch scope.
2. Open **Utilisateurs**, create a synthetic employee login, assign its profile and working agency, and set the required initial password through the actual form.
3. In a separate session, complete the first-login password/security requirements. Verify allowed ticket work and denied payroll/refund/admin actions; reopen the user form and change its profile safely.

**Expected:** User/profile creation works without hidden administrator grants. New-user password validation is shown on the field; an unchanged-password hint applies only to existing users. The assigned ordinary account works in its intended scope.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

### E. Configure, copy and print documents

#### DOC-01 — Print baseline output from every module [P0]

**Actor:** CASHIER + SALES + HR + ACCOUNTANT. **Before starting:** Real saved QA ticket, commercial document, payslip and accounting report.

1. Open each document’s actual print/preview action and record its type/reference.
2. Compare company, branch, recipient, line items, amounts, dates and page totals against source records.
3. Save or print to PDF twice; recheck sales/payment/stock counts.

**Expected:** Outputs agree with the source and reprinting causes no additional business effect. Use the document register to cover every supported type.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### DOC-02 — Create and save an HTML layout [P1]

**Actor:** Document administrator. **Before starting:** Eligible document type and baseline output.

1. Open **Configuration → Mise en page HTML**, select the document type and create a layout.
2. Check that a new layout starts inactive and contains the normal document placeholder. Use `<h1>QA — Amour Mezam</h1><section>{{ contenu }}</section>` as a safe first test.
3. Save the layout, print an actual document of that type, then reopen the layout.

**Expected:** Saving activates the intended layout; the heading and normal content render. A new unsaved layout does not unexpectedly change issued output. Raw template syntax does not print.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### DOC-03 — Copy one, selected and all document variables [P1]

**Actor:** Document administrator. **Before starting:** Variable list available for the selected document type.

1. Copy one property and paste into a temporary local note to verify exact template syntax.
2. Select several properties and copy the selection; then use copy-all and compare the property names/counts with the displayed list.
3. Paste supported copied properties into a QA HTML layout and print a populated source document.

**Expected:** One, selected and all copy actions include the intended variables. Copied syntax works without retyping. No property from another document/company is exposed.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### DOC-04 — Choose content and layout per document type [P1]

**Actor:** Document administrator. **Before starting:** Two eligible document types and populated QA records.

1. For a ticket, arrange selected supported properties in a heading/table/footer and omit one optional property.
2. For a commercial document, create a different layout using its own copied variables and supported loop/conditional examples from the editor.
3. Print both types and another company’s output; save, reopen and print again.

**Expected:** Each type keeps its chosen content and layout. Values resolve correctly; another type/company is not changed. Monetary source totals remain authoritative.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### DOC-05 — Handle long and missing values [P1]

**Actor:** Document administrator. **Before starting:** QA records with accented/long names, absent optional contact and enough rows for multiple pages.

1. Print these records using the QA layout.
2. Inspect line wrapping, missing-value handling, repeated headers, totals and page breaks.
3. Print in FR and EN using the configured document language, independently of the user-interface language.

**Expected:** No clipped amounts, broken accents, raw variables or misleading empty labels. Headers/totals are legible and document-language selection is respected.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### DOC-06 — Return to the normal document layout [P1]

**Actor:** Document administrator. **Before starting:** Saved QA HTML layout and baseline comparison.

1. Deactivate or delete the QA layout through its exposed action.
2. Print the same source document again.
3. Compare with the standard output and ensure source transactions remain unchanged.

**Expected:** The application returns to its standard document without losing transactions or requiring database editing.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### DOC-07 — Check paper and workstation routing [P1]

**Actor:** Document administrator + ordinary employee. **Before starting:** PDF printer available; actual A4/receipt printer only if supplied.

1. Configure the intended A4/receipt size and authorized workstation printer routing for a QA document.
2. Print preview/PDF and inspect margins, logo, signatures, footer and amount legibility.
3. When hardware exists, print on the real target printer and compare with preview. Record each missing device as BLOCKED.

**Expected:** The selected format and routing persist for the intended scope. PDF success is not recorded as physical-printer success.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

### F. Run Transport work as agency employees

#### TRN-01 — Prepare fleet, route and fare [P0]

**Actor:** DISPATCH + FLEET + DLA-MANAGER. **Before starting:** Transvia licensed; appropriate reference-edit rights.

1. Create a synthetic vehicle, seat plan, driver, route and travel class. Use a Douala–Bamenda route and a zero-discount QA fare of 10,000 XAF.
2. Attach safe test vehicle documents with valid dates and create one deliberately expired compliance item on a separate vehicle.
3. Create an eligible trip using the valid vehicle and confirm its seats, route, fare and agency.

**Expected:** References persist and the trip inherits the correct capacity/fare. Invalid or expired compliance inputs are clearly identified under the configured departure rules.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### TRN-02 — Open a cashier session [P1]

**Actor:** DLA-CASHIER. **Before starting:** Assigned active counter, treasury and eligible trip; opening funds recorded.

1. Open **Ma caisse** through the cashier’s own account; enter the approved opening cash/denominations.
2. Confirm current branch, counter and opening amount.
3. Try opening an incompatible second session and accessing another cashier’s unassigned counter.

**Expected:** One permitted working session is available. Duplicate/unassigned sessions are refused without changing opening cash.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### TRN-03 — Reserve then sell a ticket [P0]

**Actor:** DLA-CASHIER. **Before starting:** TRN-01/02 passed; one available seat.

1. Reserve a chosen seat, record its reference and inspect availability.
2. Complete the permitted sale/payment flow for that reservation in cash at 10,000 XAF, with no loyalty/discount in this fixture.
3. Reopen the ticket and print; check the cashier journal and seat map.

**Expected:** One ticket and one seat allocation exist. Cash increases by 10,000 XAF exactly once for the paid sale; reservation/payment states are clear.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### TRN-04 — Protect the last seat from concurrent sales [P0]

**Actor:** Two authorized cashiers. **Before starting:** Central PostgreSQL rig for final concurrency acceptance; one remaining seat.

1. Open the same trip/seat in two independent cashier sessions.
2. Submit both sale attempts as close together as practical and record timestamps/references.
3. Check both responses, final tickets, seat state and both cash journals.

**Expected:** At most one confirmed sale owns the seat; the other attempt is clearly refused/pending with no extra cash effect. SQLite results are exploratory and cannot certify production database locking.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### TRN-05 — Correct, cancel or refund a ticket [P0]

**Actor:** DLA-CASHIER + FINANCE. **Before starting:** Paid QA ticket and configured refund policy; approved expected refund amount.

1. Try the refund/correction as a cashier without the approval right.
2. Perform the authorized workflow as FINANCE, recording reason and original reference.
3. Repeat the same request and inspect original ticket history, seat state and treasury effects.

**Expected:** Unauthorized action is refused. The authorized correction preserves original evidence and applies only the policy-approved amount once. Repeated clicks do not duplicate a refund.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### TRN-06 — Use an open-return ticket [P1]

**Actor:** DLA-CASHIER + destination cashier. **Before starting:** Return-ticket fixture allowed by configured policy.

1. Create the supported open-return ticket and record outbound/return status.
2. Assign its return to an eligible trip through the normal workflow.
3. Try assigning the same return again and compare seat and payment effects.

**Expected:** The return is consumed once on an eligible trip, retains its original link and does not create an unintended second charge.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### TRN-07 — Register and withdraw baggage [P1]

**Actor:** Origin baggage clerk + BDA-RECEIVER. **Before starting:** Paid ticket and approved baggage rate/weight fixture.

1. Register one baggage item linked to the ticket; record charge and printed baggage reference.
2. At the destination, find it using the exposed lookup and perform authorized withdrawal.
3. Try withdrawal again and as an unrelated branch employee.

**Expected:** Baggage retains its ticket/trip link; origin charge occurs once; authorized destination release is recorded once; unrelated/double release is refused.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### TRN-08 — Send, receive and deliver a parcel [P0]

**Actor:** Origin parcel clerk + BDA-RECEIVER. **Before starting:** QA sender/recipient and an eligible trip; approved fee fixture.

1. Create an Amour parcel, record fee/reference and assign it using **Expédition**.
2. At Bamenda, use **Réception** to record arrival, then **Livraison** for the intended recipient.
3. Compare origin/destination histories, fee ownership, receipt and company/branch visibility.

**Expected:** The same parcel identity progresses end to end. The destination does not recreate the origin charge. Only authorized branch participants can act.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### TRN-09 — Handle partial, damaged and home deliveries [P1]

**Actor:** Parcel clerks + BDA-MANAGER. **Before starting:** Multi-piece parcel plus separate safe damaged/home-delivery fixtures.

1. Receive part of the multi-piece parcel and inspect remaining quantities and status.
2. Record an authorized damaged/missing-piece exception with reason; complete the remaining allowed handover.
3. For a separate parcel, use **Livraison à domicile** if configured and check delivery/proof and any approved extra fee.

**Expected:** Quantities and exceptions remain traceable; partial receipt is not marked complete prematurely; no double delivery/fee. Missing promised home-delivery capability is a GAP, not an automatic N/A.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### TRN-10 — Depart, arrive and move passengers safely [P1]

**Actor:** DISPATCH + DLA-MANAGER. **Before starting:** Trips with valid and invalid departure prerequisites; a destination trip for any transfer.

1. Attempt departure of the invalid fixture and read the compliance/refusal message.
2. Depart and arrive the valid trip using authorized actions; try the same transition twice.
3. If transfer/transboarding is exposed, transfer one QA passenger and compare both seat maps, original ticket links and charges.

**Expected:** Prerequisites and state transitions are enforced. Transfers retain provenance; capacity and cash are not silently duplicated.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### TRN-11 — Record expenses, transfer funds and close cash [P0]

**Actor:** DLA-CASHIER + FINANCE. **Before starting:** Known opening and all transport source amounts; test treasury funds available.

1. Record an approved 2,000 XAF QA expense and a separate 5,000 XAF internal transfer to another test treasury.
2. Count cash using denominations, close the cashier session and obtain manager review/settlement as required.
3. Compare opening, receipts, expenses, refunds, transfers and counted cash. For a deliberate discrepancy, record an explanation through **Demandes d’explication**.

**Expected:** Source-linked balances reconcile independently. Internal transfer reduces one treasury and increases the other by 5,000 once, with zero company-wide net cash effect. Discrepancies and approvals remain explicit.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### TRN-12 — Reconcile Transport reports [P1]

**Actor:** DLA-MANAGER + BDA-MANAGER + AUDITOR. **Before starting:** Completed sale/refund/baggage/parcel/cash fixtures.

1. Open **Rapports**, **Activité annuelle**, trip and cashier reports using matching dates/branches.
2. Compare counts/amounts against recorded source references and independently calculated totals.
3. Change the date/branch filters and export/print; repeat as a restricted branch user.

**Expected:** Reports and exports apply the same scope and refund treatment. Totals do not include foreign companies or silently omit the tested sources.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

### G. Run Commerce and Stock work

#### BIZ-01 — Prepare partners, article and stock [P0]

**Actor:** BUYER + STORE + SALES. **Before starting:** Mercantis licensed; dedicated zero-tax QA article and warehouse.

1. Create a QA supplier, customer, family, unit, article and warehouse with distinct run-prefixed codes.
2. Set a 10,000 XAF selling price with zero tax/discount for the simple arithmetic fixture; record the approved cost and opening stock method.
3. Enter 10 units through the supported receipt/opening-stock process and inspect inventory/history.

**Expected:** References and stock persist in the intended company/warehouse with an auditable origin. Directly editing displayed stock is not a substitute for the supported movement workflow.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### BIZ-02 — Purchase, receive, invoice and settle [P0]

**Actor:** BUYER + STORE + FINANCE. **Before starting:** Separate purchase article or a clearly separate stock ledger from BIZ-01.

1. Create a purchase order; receive its goods as STORE and create/validate the supplier invoice through the supported document chain.
2. Pay/allocate a permitted partial amount as FINANCE, then the remainder.
3. Compare ordered/received/invoiced quantities, stock movements, supplier balance and treasury movements.

**Expected:** Source documents remain linked; receipt changes stock once; settlement reduces supplier debt and treasury by the correct amounts once.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### BIZ-03 — Quote, order, deliver, invoice and collect [P0]

**Actor:** SALES + STORE + FINANCE. **Before starting:** A separate known quantity of the QA stock article.

1. Create a quotation, convert through order and delivery, then invoice using the supported sequence.
2. Collect a partial customer payment and allocate it; collect the remainder.
3. Reopen each linked source and compare delivered quantity, invoice total, customer balance and treasury.

**Expected:** Each stage has the intended effect once. Partial payment leaves the exact remainder; full allocation clears it without duplicating delivery or cash.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### BIZ-04 — Sell through Point de vente with exact arithmetic [P0]

**Actor:** SHOP. **Before starting:** BIZ-01 untouched fixture: 10 units, zero tax/discount, price 10,000 XAF.

1. Open **Point de vente**, select two units of the QA article and choose cash.
2. Enter 25,000 XAF tender and complete checkout. Reopen/print the receipt.
3. Inspect stock, customer exposure where relevant, cash journal and final saved sale.

**Expected:** Sale total is 20,000 XAF; change is 5,000 XAF; stock is 8; net cash increases 20,000 XAF, not the tender amount. Exactly one sale exists.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### BIZ-05 — Avoid duplicate checkout after refresh [P0]

**Actor:** SHOP. **Before starting:** Separate disposable POS sale fixture.

1. Complete one sale, recording its reference immediately.
2. Refresh/back/reopen the completed result and repeat its visible print action. If an ambiguous submission occurs, search for the original before retrying.
3. Compare receipt count, stock movement and net cash by source reference.

**Expected:** Refreshing/reprinting does not repeat checkout. Any uncertain first result is investigated and traceable, rather than silently re-entered as a second sale.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### BIZ-06 — Return goods and issue a credit note [P1]

**Actor:** SALES + STORE + FINANCE. **Before starting:** Completed dedicated QA sale/invoice and approved return/refund policy.

1. Create an authorized return linked to the original document and inspect the stock disposition.
2. Issue its permitted credit note and refund/allocation through normal controls.
3. Try a duplicate return or a quantity above the remaining returnable quantity.

**Expected:** Original evidence remains; return, stock, customer balance and cash follow the approved workflow once. Excess/duplicate returns are refused.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### BIZ-07 — Control lots, expiry and stock counts [P1]

**Actor:** STORE + authorized approver. **Before starting:** Dedicated lot-tracked item; known opening stock and approved adjustment policy.

1. Receive two identifiable lots with different dates, including a separate expired fixture.
2. Attempt an issue/sale using the configured lot and expiry rules.
3. Count stock, submit a justified variance and approve it using the intended actor; compare stock history before/after.

**Expected:** Lot identity and expiry rules are honored; count adjustments have reason/approval and explain the exact final quantity. No unexplained stock overwrite.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### BIZ-08 — Test final-unit concurrency and negative stock policy [P0]

**Actor:** Two SHOP or STORE accounts. **Before starting:** One remaining unit and central PostgreSQL for final concurrency acceptance.

1. Open the same available final unit in two independent sessions.
2. Attempt both checkouts/issues and record the responses and source IDs.
3. Compare final stock and cash with the configured negative-stock policy, approved before the test.

**Expected:** Results obey the agreed stock policy with no accidental double allocation or unexplained negative stock. A SQLite run alone cannot certify production locking.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### BIZ-09 — Use prices, discounts and subscriptions [P1]

**Actor:** SALES + authorized pricing administrator. **Before starting:** Separate fixtures; approved price/rounding and billing-period expectations.

1. Apply a valid dated promotion and test a date/quantity outside its eligibility; inspect total and rounding.
2. Create one subscription, generate its **Factures temporaires**, review and make the eligible invoice definitive.
3. Repeat billing for the same contract/period and compare invoice counts and customer exposure.

**Expected:** Price eligibility is explicit and calculated correctly. Subscription retries do not double-bill the same intended period.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### BIZ-10 — Reconcile balances, bank matching and reports [P1]

**Actor:** FINANCE + AUDITOR. **Before starting:** Completed purchase/sale fixtures and synthetic bank-statement lines.

1. Open **Règlements clients**, **Règlements fournisseurs** and account statements; compare each residual balance with source documents.
2. Run the exposed bank reconciliation with a known matched and unmatched statement line; attempt matching the same payment twice.
3. Inspect sales/stock/tax/treasury reports using the same dates and branch filters.

**Expected:** Customer, supplier and bank balances reconcile to independent calculations; duplicate allocation/matching is refused and unmatched items remain visible.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

### H. Run HR, Payroll and employee self-service

#### HR-01 — Add an employee and contract [P0]

**Actor:** HR. **Before starting:** Talencia licensed; synthetic salary/category/contract references approved for QA.

1. Create EMPLOYEE-A’s personnel record with synthetic identification/contact details and a harmless test attachment.
2. Create the employment contract with start date, department, post, category and approved remuneration.
3. Reopen **Dossier salarié** and compare identity, current contract, attachments and linked employee account.

**Expected:** One employee dossier and correct active contract persist; required/conditional fields are enforced. Test data is not a real employee’s personal information.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### HR-02 — Request, approve and reject leave [P1]

**Actor:** EMPLOYEE-A + HR/manager. **Before starting:** Known leave entitlement and working-day calendar.

1. As the employee, request leave for a known date range and inspect pending status.
2. Approve as the intended manager; create another request and reject it with a reason.
3. Compare working-day count, entitlement balance and payroll-impact rule; try an invalid overlap/date range.

**Expected:** Only authorized actors approve/reject. Entitlement and calendar rules match the approved fixture; rejected/invalid requests do not consume leave incorrectly.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### HR-03 — Apply a career event, absence and mission [P1]

**Actor:** HR + authorized approver. **Before starting:** Separate fixtures and expected effective-date/payroll effects.

1. Record an approved absence or suspension and a promotion/transfer effective on a known date.
2. Create a QA mission/training with approved cost and complete its exposed authorization steps.
3. Inspect the dossier, agency/post history and any resulting payroll/payment input.

**Expected:** Effective dates, history and linked inputs are retained; no unauthorized backdated change silently rewrites approved payroll.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### HR-04 — Configure a payroll formula and simulate [P0]

**Actor:** PAY-PREP or HR with formula rights. **Before starting:** Accountant-approved QA calculation sheet and isolated payroll period.

1. Create a supported QA calculation rule through the form and confirm its formula fields appear on creation and edit.
2. Enter approved earnings/deductions and simulate the selected employee’s payroll.
3. Compare every tested earning, employee deduction, employer charge and net amount with the independent sheet.

**Expected:** Formula configuration is usable and deterministic. Simulation changes no paid cash. Expected values come from an approved calculation sheet, not copied from the application. This case alone does not certify statutory compliance.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### HR-05 — Validate, close and pay payroll once [P0]

**Actor:** PAY-PREP + PAY-APPROVER + FINANCE. **Before starting:** Correct simulation and funded synthetic treasury; approved separation of duties.

1. Submit the payroll for authorized validation/closing, using distinct actors where the signed policy requires it.
2. Attempt a prohibited post-close edit, then release the approved payment through FINANCE.
3. Repeat the payment request and compare payslip state, paid amount, treasury and audit trail.

**Expected:** Approved payroll is protected; payment equals the approved amount once. No duplicate cash movement or silent alteration of the payroll snapshot.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### HR-06 — Deduct a loan or advance correctly [P1]

**Actor:** HR/PAY-PREP + FINANCE. **Before starting:** Approved synthetic loan schedule and known opening balance.

1. Create and disburse a permitted loan/advance using separate preparation/payment rights.
2. Include its approved installment in the QA payroll period.
3. Compare payroll deduction, outstanding principal and treasury movement; try duplicate installment/payment.

**Expected:** The loan is paid once and deducted once according to the schedule; the exact remaining balance reconciles.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### HR-07 — Let employees see only their own documents [P0]

**Actor:** EMPLOYEE-A + EMPLOYEE-B. **Before starting:** Both have personnel links and saved QA payslips.

1. Each employee signs in normally and opens their own profile, request history and available payslip/document.
2. Use the other employee’s known QA document/download URL from the same company.
3. Repeat with a MOGHAMO employee session and inspect notification/message previews for private data.

**Expected:** Own authorized documents work; another employee/company’s private content is denied server-side, including downloads.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### HR-08 — Review HR and payroll reports [P1]

**Actor:** HR + PAY-APPROVER + AUDITOR. **Before starting:** Completed employee/leave/payroll fixtures.

1. Open relevant personnel, payroll summary and declaration/report screens for the QA period.
2. Compare headcount, gross, deductions, employer charges, net and paid totals with independent source sums.
3. Filter by agency/date and export/print as a permitted and restricted user.

**Expected:** Reports reflect the selected period/scope and approved payroll snapshots; salary details do not leak to unauthorized roles.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

### I. Run Accounting and intermodule reconciliation

#### ACC-01 — Prepare accounts, journals and a fiscal year [P0]

**Actor:** ACCOUNTANT. **Before starting:** Equilibra licensed; accountant-approved synthetic chart/journal fixture.

1. Open **Exercices**, **Plan comptable**, **Journaux comptables** and **Paramétrage**.
2. Create/choose a valid open QA period, posting accounts and an assigned journal.
3. Test a missing required account/journal reference and an out-of-period date.

**Expected:** Valid configuration persists; invalid references/dates are refused. The accountant approves mapping, tax and payroll assumptions before business acceptance.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### ACC-02 — Record and validate a balanced entry [P0]

**Actor:** ACCOUNTANT + authorized validator. **Before starting:** Open QA period and assigned journal.

1. Create a 10,000 XAF debit/10,000 XAF credit draft using the agreed test accounts; attach a harmless supporting document.
2. Try an unbalanced variant and missing required line data, then submit the balanced draft for normal validation.
3. Reopen the posted entry, its reference and attachment; inspect journal/ledger totals.

**Expected:** Only the balanced eligible entry posts; debit equals credit and the document remains accessible only to authorized users.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### ACC-03 — Correct posted evidence through the supported workflow [P0]

**Actor:** ACCOUNTANT + authorized validator. **Before starting:** Posted QA entry and an approved correction reason.

1. Try direct editing/deletion of the posted original as a normal accountant.
2. Use the exposed reversal/correction workflow and validate any permitted replacement.
3. Inspect original, reversal, replacement, net balances and audit links.

**Expected:** Posted original evidence remains intact. Corrections are linked and reconcile once; no raw deletion or unexplained balance overwrite.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### ACC-04 — Import producer transactions exactly once [P0]

**Actor:** ACCOUNTANT. **Before starting:** Completed eligible Transvia, Mercantis and Talencia source fixtures; approved account mapping.

1. In **Transactions**, preview/import eligible source transactions from each of the three modules separately.
2. Record each producer reference and linked journal entry; compare dates, branch, amounts and debit/credit mapping.
3. Retry the same source imports and inspect counts and ledger balances.

**Expected:** Each eligible source is linked and accounted for once. Missing supported producer coverage is a GAP. Balanced totals alone do not prove the correct accounts were used.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### ACC-05 — Restrict journals and reconcile statements [P0]

**Actor:** ACCOUNTANT + AUDITOR + unassigned branch accountant. **Before starting:** Known posted fixtures and assigned journal/branch rights.

1. Open journal, general ledger, trial balance and financial statements for the same QA cutoff.
2. Independently total the tested postings and compare report rows and exports.
3. Try the same journal, entry and attachment using an unassigned role/branch.

**Expected:** Reports agree with posted sources; total debits equal total credits; unassigned data/actions are denied.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### ACC-06 — Close a test period and handle corrections [P1]

**Actor:** Authorized accounting closer. **Before starting:** Disposable QA period with known prerequisites and recovery snapshot.

1. Attempt closing while a known required condition is unresolved and read the refusal.
2. Resolve the condition through normal workflow, close the test period, then try a backdated posting.
3. Test reopening only if exposed and granted, with reason and audit; otherwise record the supported correction path.

**Expected:** Closing prerequisites and post-close restrictions are enforced. Any reopening follows explicit rights/history; QA does not unlock periods through database edits.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### INT-01 — Reconcile source → cash/stock/payroll → ledger [P0]

**Actor:** FINANCE + ACCOUNTANT + QA lead. **Before starting:** Completed Transport, Commerce and Payroll fixtures.

1. Fill the reconciliation worksheet with source IDs and independently calculated expected effects.
2. Follow each ticket, parcel, POS sale, supplier payment, payroll payment and reversal to its treasury/stock/ledger evidence as applicable.
3. Compare company and branch totals after imports. Explain every pending, canceled, reversed or unposted source.

**Expected:** Every included amount is accounted for once, in the correct company/branch. No missing producer lines, duplicated cash, mismatched stock or unexplained difference is accepted.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

### J. Use shared services and check usability

#### SHR-01 — Send and receive internal messages with attachments [P0]

**Actor:** EMPLOYEE-A + EMPLOYEE-B + unauthorized third user. **Before starting:** Synthetic text and a harmless uniquely identifiable attachment.

1. Compose an internal message with the attachment, send it to EMPLOYEE-B and reopen it from Sent.
2. As EMPLOYEE-B, read, download and reply; compare the downloaded file with the original.
3. As the third user and MOGHAMO user, try the known attachment URL.

**Expected:** Sender and recipient can download the correct stored bytes. Other users/companies cannot. No lost attachment or false sent state.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### SHR-02 — Use private/public contacts, tasks and calendar [P1]

**Actor:** EMPLOYEE-A + EMPLOYEE-B + IT. **Before starting:** Approved contact-publication rights known.

1. Create a private contact, a task and a calendar event; edit/reopen them after relogin.
2. Try marking a contact public with a user lacking contact-management rights, then with an authorized user.
3. Check what another employee sees and complete/reschedule the task/event through normal actions.

**Expected:** Personal data and updates persist; private is the default where configured. Public contact creation requires its right and visibility matches the chosen scope.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### SHR-03 — Test notifications and controlled external messaging [P1]

**Actor:** Authorized communications user. **Before starting:** Safe local mail/SMS sink or approved sandbox; otherwise mark BLOCKED.

1. Trigger a QA notification and inspect recipient, target link and unread/read state.
2. Send a synthetic e-mail/SMS only to the test sink and inspect queued/sent/failed state.
3. Simulate an allowed provider failure through the operator’s sandbox controls and inspect retry/error visibility.

**Expected:** Recipients and links remain company-scoped. Failed delivery is not labeled successful. Without a configured sink, do not send to a real person or mark external delivery passed.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### SHR-04 — Keep Mobile Money pending until confirmed [P0]

**Actor:** FINANCE + provider-sandbox tester. **Before starting:** Approved provider sandbox; otherwise BLOCKED.

1. Create a synthetic payment request with known source reference and amount.
2. Inspect pending state before an authentic sandbox confirmation; exercise success and failure/cancel cases through the supported provider simulator.
3. Repeat a normal status/retry request and compare source/payment/treasury references.

**Expected:** A request alone is not a confirmed payment. Only verified sandbox confirmation releases the intended financial effect once; failure/pending remain explicit. No real money is used.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### SHR-05 — Check compact layout and navigation [P1]

**Actor:** Each business role. **Before starting:** Desktop, narrow-screen browser and keyboard available.

1. On login, a dense list, a long form, POS, payroll and the HTML editor, inspect text size, spacing and usable controls.
2. Test at 1366×768 and approximately 390px width, then 200% zoom. Use Tab/Shift+Tab and verify labels, focus and error placement.
3. Check action-column visibility, row menus near viewport edges, upload-icon size and the **Actif** label. Record unavoidable scrolling versus avoidable empty space.

**Expected:** Important fields/actions remain reachable with no clipped controls or scroll traps. Forms use available space well; complex forms may scroll. Record objective screenshots, not a blanket “looks fine”.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### SHR-06 — Use French and English consistently [P1]

**Actor:** QA tester + each module representative. **Before starting:** Language switching available.

1. Switch the interface to English, navigate each module and perform one create/error/success cycle.
2. Inspect page titles, field labels, buttons, activity labels, validation and module names; repeat key tasks in French.
3. Set document language independently and print a QA output.

**Expected:** The chosen interface language persists and business labels remain understandable. Document language follows its own setting. Untranslated/new strings are recorded with page and exact text.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### SHR-07 — Search, filter and export consistent results [P1]

**Actor:** Authorized module user + AUDITOR. **Before starting:** More than one page of distinct dated QA records where feasible.

1. On every inventory list use full/partial references, accented text, dates/status/branch filters and pagination.
2. Open a result and return; clear filters and compare counts and totals.
3. Export/print the filtered result where exposed and compare scope, values and authorization.

**Expected:** Search/navigation and totals match the selected dataset. Export does not silently include other branches/companies or a different date scope.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

### K. Exercise backups, recovery and the local business week

#### OPS-01 — Export one company without leaking another [P0]

**Actor:** OWNER-A or GENERAL with export authority. **Before starting:** Both test companies contain identifiable synthetic records/files.

1. Request Amour’s supported company export and wait for actual job completion.
2. Download through its authorized page and record a protected artifact reference and completion time.
3. As a MOGHAMO user, try the known Amour export URL. Ask the operator to inspect the manifest privately for correct company scope and completeness.

**Expected:** Only the authorized company is exported/downloadable; foreign data and platform secrets are excluded. A queued job is not a completed export.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### OPS-02 — Restore into a disposable destination [P0]

**Actor:** Operator + QA lead. **Before starting:** Separate designated destination; recoverable export/backup and required protected keys; explicit environment-owner approval.

1. Use the supported recovery procedure to restore the QA company into the empty destination, never over the current/original app.
2. Open it and compare selected IDs, active users, attachments, layouts, posted entries and independent financial totals.
3. Compare against the snapshot cutoff, verify company isolation and record source preservation.

**Expected:** Restored records/files and balances match the declared cutoff. Original/shared test data is not overwritten. Downloading a backup alone does not prove restore. If the supported restore rig/procedure is unavailable, mark BLOCKED.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### OPS-03 — Restart the central test services without losing saved work [P0]

**Actor:** Operator + ordinary users. **Before starting:** Disposable central environment; agreed restart window and snapshot.

1. Save one task, draft and completed sale; record their references and the pre-restart balances.
2. Have the operator restart only this QA web service and worker through their existing launchers.
3. Sign in again, reopen saved records and inspect job processing and the same balances.

**Expected:** Saved work persists and the worker resumes without duplicate transactions. This central-service restart does not certify Windows reboot/autostart or offline synchronization.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### OPS-04 — Run a five-day company exercise [P0]

**Actor:** All business roles. **Before starting:** Core P0 workflow cases passed; label five QA business dates without changing the shared host clock.

1. Day 1: configure/open tills; sell tickets and goods; receive a parcel; add an employee; enter a balanced journal. Day 2: repeat normal operations with each employee’s own account and perform approved leave/purchase/payment tasks.
2. Day 3: perform refunds/returns/partial deliveries/rejected leave and verify original evidence. Day 4: simulate and approve the isolated QA payroll, pay authorized amounts and import eligible sources into accounting.
3. Day 5: arrive/close outstanding trips, tills and documents; reconcile all modules and open items; export/restore the final snapshot. Fill the day log for every participating role.

**Expected:** Every role completes real work in its assigned modules, not just menu visits. Each closing balance becomes the next opening. A five-day simulation does not replace a statutory month-end or an actual five-day stability observation.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

#### OPS-05 — Measure normal local responsiveness [P1]

**Actor:** QA lead + representative users. **Before starting:** Agreed dataset, concurrent-user count and response-time targets recorded before execution.

1. Measure login, list search, ticket save, POS checkout, payroll simulation and report generation with recorded counts and timestamps.
2. Repeat with the agreed simultaneous users and note CPU/memory or service errors through the operator.
3. Repeat a failed/slow action only after checking its first transaction reference and effects.

**Expected:** Measured results meet the signed local targets, or show reproducible performance defects. Invented timing, empty-demo performance and duplicate retries are not acceptance evidence.

**Status:** NOT_RUN · **Tester / actual username / company / branch:** ____ · **Date/time/build:** ____

**Actual result:** ____

**Evidence reference:** ____ · **Defect ID / blocker owner:** ____

**Retest history (append; keep original result):** ____

## 6. Current screen checklist — apply protocol S

This is a snapshot of the current source navigation registry, including report entries; it is not proof that every row is reachable or implemented. It excludes some contextual/detail-only pages, which QA must add when discovered. Check each distinct screen, plus its actions/forms/documents. Duplicate-looking report names in different modules are separate entries.

For ordinary company entries, prepend your actual company slug to the listed route: `/configuration/...` becomes `/YOUR-COMPANY/configuration/...`. Operator-only legacy entries must be reviewed through the actual General Administration navigation: do not blindly prepend `/platform/` or assume their registry URL is mounted in SaaS mode. An unreachable promised screen is a GAP; an obsolete nonrequired legacy entry needs explicit QA-lead disposition.

For **Installations locales**, inspect access/list state only in this campaign; actual enrollment, bootstrap and synchronization are DEFERRED. Status starts **NR** = NOT_RUN; use PASS/FAIL/BLOCKED/approved N/A when executed. Add evidence/defect references in the final column and a detailed execution note for any failure. This inventory is counted separately from detailed test-case totals.

| Screen ID | Module / menu | Screen title | Unprefixed source route | Status | Evidence / defect / role |
|---|---|---|---|---|---|
| agency-installations | ADMIN / Configuration | Installations locales | /configuration/installations/ | NR | Tenant; pairing deferred |
| tableau-de-bord | ADMIN / Tableau de bord | Tableau de bord | /administration/ | NR | ____ |
| conf-parametrage | ADMIN / Configuration | Paramétrage | /configuration/parametrage/ | NR | ____ |
| conf-devises | ADMIN / Configuration | Devises | /configuration/devises/ | NR | ____ |
| conf-agences | ADMIN / Configuration | Agences | /configuration/agences/ | NR | ____ |
| conf-modeles | ADMIN / Configuration | Modèles de documents | /configuration/modeles/ | NR | ____ |
| sec-corbeille | ADMIN / Sécurité | Corbeille | /securite/corbeille/ | NR | ____ |
| sec-profils | ADMIN / Sécurité | Profils | /securite/profils/ | NR | ____ |
| sec-utilisateurs | ADMIN / Sécurité | Utilisateurs | /securite/utilisateurs/ | NR | ____ |
| sec-modules | ADMIN / Sécurité | Modules | /securite/modules/ | NR | ____ |
| sec-sauvegardes | ADMIN / Sécurité | Sauvegardes | /securite/sauvegardes/ | NR | ____ |
| sec-portabilite | ADMIN / Sécurité | Portabilité | /administration/portabilite/ | NR | ____ |
| sec-import-export | ADMIN / Sécurité | Import / Export | /securite/import-export/ | NR | ____ |
| mail-serveurs | ADMIN / Client de messagerie | Serveurs | /messagerie/serveurs/ | NR | ____ |
| mail-comptes | ADMIN / Client de messagerie | Comptes e-mail | /messagerie/comptes/ | NR | ____ |
| surv-declencheurs | ADMIN / Surveillance | Déclencheurs | /surveillance/declencheurs/ | NR | ____ |
| surv-historique | ADMIN / Surveillance | Historique | /surveillance/historique/ | NR | ____ |
| surv-replication | ADMIN / Surveillance | Réplication | /surveillance/replication/ | NR | ____ |
| perso-profil | ADMIN / Espace personnel | Mon profil | /moi/profil/ | NR | ____ |
| perso-messagerie | ADMIN / Espace personnel | Messagerie | /moi/messagerie/ | NR | ____ |
| perso-calendrier | ADMIN / Espace personnel | Calendrier | /moi/calendrier/ | NR | ____ |
| perso-bulletins | ADMIN / Espace personnel | Mes bulletins | /moi/bulletins/ | NR | ____ |
| perso-conges | ADMIN / Espace personnel | Mes congés | /moi/conges/ | NR | ____ |
| perso-contacts | ADMIN / Espace personnel | Carnet d'adresses | /moi/contacts/ | NR | ____ |
| bk-dashboard | BOOKING / Tableau de bord | Tableau de bord | /transport/ | NR | ____ |
| bk-parametrage | BOOKING / Configuration | Paramétrage | /transport/configuration/parametrage/ | NR | ____ |
| bk-plans | BOOKING / Configuration | Plans des bus | /transport/configuration/plans/ | NR | ____ |
| bk-stations | BOOKING / Configuration | Stations | /transport/configuration/stations/ | NR | ____ |
| bk-partenaires | BOOKING / Configuration | Partenaires | /transport/configuration/partenaires/ | NR | ____ |
| bk-vehicules | BOOKING / Configuration | Véhicules | /transport/configuration/vehicules/ | NR | ____ |
| bk-documents | BOOKING / Configuration | Documents | /transport/configuration/documents/ | NR | ____ |
| bk-pannes | BOOKING / Configuration | Pannes | /transport/configuration/pannes/ | NR | ____ |
| bk-personnels | BOOKING / Configuration | Personnels navigants | /transport/configuration/personnels/ | NR | ____ |
| bk-categories | BOOKING / Configuration | Catégories tarifaires | /transport/configuration/categories/ | NR | ____ |
| bk-natures | BOOKING / Configuration | Natures des colis | /transport/configuration/natures/ | NR | ____ |
| bk-types | BOOKING / Configuration | Types de colis et bagages | /transport/configuration/types/ | NR | ____ |
| bk-trajets | BOOKING / Configuration | Trajets | /transport/configuration/trajets/ | NR | ____ |
| bk-tarifs | BOOKING / Configuration | Tarification | /transport/configuration/tarifs/ | NR | ____ |
| bk-commissions | BOOKING / Configuration | Commissions | /transport/configuration/commissions/ | NR | ____ |
| bk-frais | BOOKING / Configuration | Frais de route | /transport/configuration/frais-de-route/ | NR | ____ |
| bk-typesop | BOOKING / Configuration | Types d'opération | /transport/configuration/types-operation/ | NR | ____ |
| bk-planning | BOOKING / Voyages | Planification | /transport/voyages/planification/ | NR | ____ |
| bk-voyages | BOOKING / Voyages | Voyages | /transport/voyages/voyages/ | NR | ____ |
| bk-controle | BOOKING / Voyages | Contrôle avant départ | /transport/voyages/controle/ | NR | ____ |
| bk-vente | BOOKING / Billetterie | Vente de billets | /transport/billetterie/vente/ | NR | ____ |
| bk-billets | BOOKING / Billetterie | Billets | /transport/billetterie/billets/ | NR | ____ |
| bk-clients | BOOKING / Billetterie | Fidélité | /transport/billetterie/fidelite/ | NR | ____ |
| bk-bagages | BOOKING / Bagages | Bagages | /transport/bagages/bagages/ | NR | ____ |
| bk-retrait | BOOKING / Bagages | Retrait des bagages | /transport/bagages/retrait/ | NR | ____ |
| bk-colis | BOOKING / Colisage | Colis | /transport/colisage/colis/ | NR | ____ |
| bk-expedition | BOOKING / Colisage | Expédition | /transport/colisage/expedition/ | NR | ____ |
| bk-reception | BOOKING / Colisage | Réception | /transport/colisage/reception/ | NR | ____ |
| bk-livraison | BOOKING / Colisage | Livraison | /transport/colisage/livraison/ | NR | ____ |
| bk-mobile-money | BOOKING / Trésorerie | Mobile Money | /transport/tresorerie/mobile-money/ | NR | ____ |
| bk-caisse | BOOKING / Trésorerie | Ma caisse | /transport/tresorerie/ma-caisse/ | NR | ____ |
| bk-sessions | BOOKING / Trésorerie | Journaux de vente | /transport/tresorerie/sessions/ | NR | ____ |
| bk-demandes | BOOKING / Trésorerie | Demandes d'explication | /transport/tresorerie/demandes/ | NR | ____ |
| bk-operations | BOOKING / Trésorerie | Opérations | /transport/tresorerie/operations/ | NR | ____ |
| bk-caisses | BOOKING / Trésorerie | Caisses et banques | /transport/tresorerie/caisses/ | NR | ____ |
| bk-banques | BOOKING / Trésorerie | Banques | /transport/tresorerie/banques/ | NR | ____ |
| bk-sms-envoi | BOOKING / Communication | Envoi de SMS | /transport/communication/envoi/ | NR | ____ |
| bk-sms | BOOKING / Communication | Historique SMS | /transport/communication/historique/ | NR | ____ |
| bk-smstpl | BOOKING / Communication | SMS prédéfinis | /transport/communication/modeles/ | NR | ____ |
| bk-smslistes | BOOKING / Communication | Listes de diffusion | /transport/communication/listes/ | NR | ____ |
| bk-smscompte | BOOKING / Communication | Compte SMS | /transport/communication/compte/ | NR | ____ |
| bk-stat-voyages | BOOKING / Statistique | Voyages | /transport/statistique/voyages/ | NR | ____ |
| bk-stat-billets | BOOKING / Statistique | Billets | /transport/statistique/billets/ | NR | ____ |
| bk-stat-bagages | BOOKING / Statistique | Bagages | /transport/statistique/bagages/ | NR | ____ |
| bk-stat-colis | BOOKING / Statistique | Colisage | /transport/statistique/colis/ | NR | ____ |
| bk-stat-recettes | BOOKING / Statistique | Recettes | /transport/statistique/recettes/ | NR | ____ |
| bk-stat-depenses | BOOKING / Statistique | Dépenses | /transport/statistique/depenses/ | NR | ____ |
| bk-stat-flux | BOOKING / Statistique | Flux de trésorerie | /transport/statistique/flux/ | NR | ____ |
| bk-stat-sessions | BOOKING / Statistique | Journaux de vente | /transport/statistique/sessions/ | NR | ____ |
| bk-stat-recap | BOOKING / Statistique | État récapitulatif | /transport/statistique/recap/ | NR | ____ |
| bk-stat-analyse | BOOKING / Statistique | Analyse financière | /transport/statistique/analyse/ | NR | ____ |
| bk-stat-fiscal | BOOKING / Statistique | État fiscal | /transport/statistique/fiscal/ | NR | ____ |
| hr-dashboard | HRPAYROLL / Tableau de bord | Tableau de bord | /rh/ | NR | ____ |
| hr-parametrage | HRPAYROLL / Configuration | Paramétrage | /rh/configuration/parametrage/ | NR | ____ |
| hr-departements | HRPAYROLL / Configuration | Départements | /rh/configuration/departements/ | NR | ____ |
| hr-postes | HRPAYROLL / Configuration | Postes | /rh/configuration/postes/ | NR | ____ |
| hr-tresorerie | HRPAYROLL / Configuration | Trésorerie | /rh/configuration/tresorerie/ | NR | ____ |
| hr-grades | HRPAYROLL / Configuration | Grades | /rh/configuration/grades/ | NR | ____ |
| hr-categories | HRPAYROLL / Configuration | Grille salariale | /rh/configuration/grille/ | NR | ____ |
| hr-partenaires | HRPAYROLL / Configuration | Partenaires | /rh/configuration/partenaires/ | NR | ____ |
| hr-typescontrat | HRPAYROLL / Configuration | Types de contrat | /rh/configuration/types-contrat/ | NR | ____ |
| hr-typesdepense | HRPAYROLL / Configuration | Types de dépense | /rh/configuration/types-depense/ | NR | ____ |
| hr-assiettes | HRPAYROLL / Configuration | Assiettes de salaire | /rh/configuration/assiettes/ | NR | ____ |
| hr-avantages | HRPAYROLL / Configuration | Avantages de salaire | /rh/configuration/avantages/ | NR | ____ |
| hr-retenues | HRPAYROLL / Configuration | Retenues sur salaire | /rh/configuration/retenues/ | NR | ____ |
| hr-permissions | HRPAYROLL / Configuration | Permissions | /rh/configuration/permissions/ | NR | ____ |
| hr-emploidutemps | HRPAYROLL / Configuration | Emploi du temps | /rh/configuration/emploi-du-temps/ | NR | ____ |
| hr-baremes | HRPAYROLL / Configuration | Barèmes | /rh/configuration/baremes/ | NR | ____ |
| hr-reglementations | HRPAYROLL / Configuration | Réglementations | /rh/configuration/reglementations/ | NR | ____ |
| hr-personnel | HRPAYROLL / Gestion des RH | Personnel | /rh/personnel/ | NR | ____ |
| hr-dossier | HRPAYROLL / Gestion des RH | Dossier salarié | /rh/dossier/ | NR | ____ |
| hr-contrats | HRPAYROLL / Gestion des RH | Personnel employé | /rh/personnel-employe/ | NR | ____ |
| hr-exterieurs | HRPAYROLL / Gestion des RH | Personnel extérieur | /rh/personnel-exterieur/ | NR | ____ |
| hr-stagiaires | HRPAYROLL / Gestion des RH | Stagiaires | /rh/stagiaires/ | NR | ____ |
| hr-conges | HRPAYROLL / Gestion des RH | Congés | /rh/conges/ | NR | ____ |
| hr-absences | HRPAYROLL / Gestion des RH | Absences | /rh/absences/ | NR | ____ |
| hr-suspensions | HRPAYROLL / Gestion des RH | Suspensions | /rh/suspensions/ | NR | ____ |
| hr-joursnonouvrables | HRPAYROLL / Gestion des RH | Jours non-ouvrables | /rh/jours-non-ouvrables/ | NR | ____ |
| hr-promotions | HRPAYROLL / Gestion des RH | Promotions | /rh/promotions/ | NR | ____ |
| hr-transferts | HRPAYROLL / Gestion des RH | Transferts | /rh/transferts/ | NR | ____ |
| hr-missions | HRPAYROLL / Gestion des RH | Missions | /rh/missions/ | NR | ____ |
| hr-formations | HRPAYROLL / Gestion des RH | Formations | /rh/formations/ | NR | ____ |
| hr-elements | HRPAYROLL / Gestion de la Paie | Éléments de paie | /paie/elements/ | NR | ____ |
| hr-prets | HRPAYROLL / Gestion de la Paie | Prêts / Avances | /paie/prets/ | NR | ____ |
| hr-salaires | HRPAYROLL / Gestion de la Paie | Salaires | /paie/salaires/ | NR | ____ |
| hr-paiements | HRPAYROLL / Gestion de la Paie | Paiements | /paie/paiements/ | NR | ____ |
| hr-rap-presence | HRPAYROLL / Rapports | Fiche de présence | /rh/rapports/presence/ | NR | ____ |
| hr-rap-paie | HRPAYROLL / Rapports | Fiche de paie | /rh/rapports/paie/ | NR | ____ |
| hr-rap-depenses | HRPAYROLL / Rapports | Fiche des dépenses | /rh/rapports/depenses/ | NR | ____ |
| hr-rap-personnel | HRPAYROLL / Rapports | Liste du personnel | /rh/rapports/personnel/ | NR | ____ |
| hr-rap-dipe | HRPAYROLL / Rapports | Télé-déclaration | /rh/rapports/dipe/ | NR | ____ |
| acc-dashboard | ACCOUNTING / Tableau de bord | Tableau de bord | /comptabilite/ | NR | ____ |
| acc-parametrage | ACCOUNTING / Configurations | Paramétrage | /comptabilite/configurations/parametrage/ | NR | ____ |
| acc-exercices | ACCOUNTING / Configurations | Exercices | /comptabilite/configurations/exercices/ | NR | ____ |
| acc-plan | ACCOUNTING / Configurations | Plan comptable | /comptabilite/configurations/plan/ | NR | ____ |
| acc-modeles | ACCOUNTING / Configurations | Modèles de saisie | /comptabilite/configurations/modeles/ | NR | ____ |
| acc-journaux | ACCOUNTING / Configurations | Journaux comptables | /comptabilite/configurations/journaux/ | NR | ____ |
| acc-operations | ACCOUNTING / Saisies comptables | Opérations | /comptabilite/saisie/operations/ | NR | ____ |
| acc-transactions | ACCOUNTING / Saisies comptables | Transactions | /comptabilite/saisie/transactions/ | NR | ____ |
| acc-etat-releve | ACCOUNTING / États comptables | Relevé de compte | /comptabilite/etats/releve/ | NR | ____ |
| acc-etat-journal | ACCOUNTING / États comptables | Journal | /comptabilite/etats/journal/ | NR | ____ |
| acc-etat-grandlivre | ACCOUNTING / États comptables | Grand livre | /comptabilite/etats/grandlivre/ | NR | ____ |
| acc-etat-balance | ACCOUNTING / États comptables | Balance | /comptabilite/etats/balance/ | NR | ____ |
| acc-etat-bilan | ACCOUNTING / États comptables | Bilan | /comptabilite/etats/bilan/ | NR | ____ |
| acc-etat-resultat | ACCOUNTING / États comptables | Compte de résultat | /comptabilite/etats/resultat/ | NR | ____ |
| biz-dashboard | BUSINESS / Tableau de bord | Tableau de bord | /commerce/ | NR | ____ |
| biz-parametrage | BUSINESS / Paramétrage | Paramétrage | /commerce/parametrage/ | NR | ____ |
| biz-clients | BUSINESS / Partenaires | Clients | /commerce/partenaires/clients/ | NR | ____ |
| biz-fournisseurs | BUSINESS / Partenaires | Fournisseurs | /commerce/partenaires/fournisseurs/ | NR | ____ |
| biz-commerciaux | BUSINESS / Partenaires | Commerciaux | /commerce/partenaires/commerciaux/ | NR | ____ |
| biz-banques | BUSINESS / Trésorerie | Banques | /commerce/tresorerie/banques/ | NR | ____ |
| biz-caisses | BUSINESS / Trésorerie | Caisses | /commerce/tresorerie/caisses/ | NR | ____ |
| biz-familles | BUSINESS / Articles | Familles | /commerce/articles/familles/ | NR | ____ |
| biz-unites | BUSINESS / Articles | Unités | /commerce/articles/unites/ | NR | ____ |
| biz-promotions | BUSINESS / Articles | Promotions et soldes | /commerce/articles/promotions/ | NR | ____ |
| biz-articles | BUSINESS / Articles | Articles | /commerce/articles/catalogue/ | NR | ____ |
| biz-emballages | BUSINESS / Articles | Emballages | /commerce/articles/emballages/ | NR | ____ |
| biz-magasins | BUSINESS / Gestion du stock | Magasins | /commerce/stock/magasins/ | NR | ____ |
| biz-inventaire | BUSINESS / Gestion du stock | Inventaire | /commerce/stock/inventaire/ | NR | ____ |
| biz-mouvements | BUSINESS / Gestion du stock | Livraisons et retours | /commerce/stock/mouvements/ | NR | ____ |
| biz-historique | BUSINESS / Gestion du stock | Historique | /commerce/stock/historique/ | NR | ____ |
| biz-achat-demande | BUSINESS / Achats | Demandes de prix | /commerce/achats/demande/ | NR | ____ |
| biz-achat-devis | BUSINESS / Achats | Devis | /commerce/achats/devis/ | NR | ____ |
| biz-achat-commande | BUSINESS / Achats | Commandes | /commerce/achats/commande/ | NR | ____ |
| biz-achat-livraison | BUSINESS / Achats | Livraisons | /commerce/achats/livraison/ | NR | ____ |
| biz-achat-retour | BUSINESS / Achats | Retours | /commerce/achats/retour/ | NR | ____ |
| biz-achat-facture | BUSINESS / Achats | Factures | /commerce/achats/facture/ | NR | ____ |
| biz-achat-avoir | BUSINESS / Achats | Avoirs | /commerce/achats/avoir/ | NR | ____ |
| biz-vente-demande | BUSINESS / Ventes | Demandes de prix | /commerce/ventes/demande/ | NR | ____ |
| biz-vente-devis | BUSINESS / Ventes | Devis | /commerce/ventes/devis/ | NR | ____ |
| biz-vente-commande | BUSINESS / Ventes | Commandes | /commerce/ventes/commande/ | NR | ____ |
| biz-vente-livraison | BUSINESS / Ventes | Livraisons | /commerce/ventes/livraison/ | NR | ____ |
| biz-vente-retour | BUSINESS / Ventes | Retours | /commerce/ventes/retour/ | NR | ____ |
| biz-vente-facture | BUSINESS / Ventes | Factures | /commerce/ventes/facture/ | NR | ____ |
| biz-vente-avoir | BUSINESS / Ventes | Avoirs | /commerce/ventes/avoir/ | NR | ____ |
| biz-abo-contrats | BUSINESS / Abonnements | Contrats d'abonnement | /commerce/abonnements/contrats/ | NR | ____ |
| biz-abo-temporaires | BUSINESS / Abonnements | Factures temporaires | /commerce/abonnements/temporaires/ | NR | ____ |
| biz-abo-definitives | BUSINESS / Abonnements | Factures définitives | /commerce/abonnements/definitives/ | NR | ____ |
| biz-pdv | BUSINESS / Point de vente | Point de vente | /commerce/point-de-vente/ | NR | ____ |
| biz-od-depenses | BUSINESS / Opérations diverses | Dépenses | /commerce/od/depenses/ | NR | ____ |
| biz-od-recettes | BUSINESS / Opérations diverses | Recettes | /commerce/od/recettes/ | NR | ____ |
| biz-od-transferts | BUSINESS / Opérations diverses | Transferts | /commerce/od/transferts/ | NR | ____ |
| biz-od-clients | BUSINESS / Opérations diverses | Opérations clients | /commerce/od/clients/ | NR | ____ |
| biz-od-fournisseurs | BUSINESS / Opérations diverses | Opérations fournisseurs | /commerce/od/fournisseurs/ | NR | ____ |
| biz-od-config | BUSINESS / Opérations diverses | Configuration des opérations | /commerce/od/configuration/ | NR | ____ |
| biz-regl-vente | BUSINESS / Règlements | Règlements clients | /commerce/reglements/clients/ | NR | ____ |
| biz-regl-achat | BUSINESS / Règlements | Règlements fournisseurs | /commerce/reglements/fournisseurs/ | NR | ____ |
| biz-stat-partenaires | BUSINESS / Statistiques | Partenaires | /commerce/statistiques/partenaires/ | NR | ____ |
| biz-stat-tresorerie | BUSINESS / Statistiques | Trésorerie | /commerce/statistiques/tresorerie/ | NR | ____ |
| biz-stat-articles | BUSINESS / Statistiques | Articles | /commerce/statistiques/articles/ | NR | ____ |
| biz-stat-stock | BUSINESS / Statistiques | Stock | /commerce/statistiques/stock/ | NR | ____ |
| biz-stat-achats | BUSINESS / Statistiques | Achats | /commerce/statistiques/achats/ | NR | ____ |
| biz-stat-ventes | BUSINESS / Statistiques | Ventes | /commerce/statistiques/ventes/ | NR | ____ |
| biz-stat-reglements | BUSINESS / Statistiques | Règlements | /commerce/statistiques/reglements/ | NR | ____ |
| biz-stat-od | BUSINESS / Statistiques | Opérations diverses | /commerce/statistiques/od/ | NR | ____ |
| bk-flotte-marques | BOOKING / Configuration | Marques | /transport/configuration/flotte/marques/ | NR | ____ |
| bk-flotte-modeles | BOOKING / Configuration | Modèles de véhicules | /transport/configuration/flotte/modeles/ | NR | ____ |
| bk-flotte-categories | BOOKING / Configuration | Catégories de véhicules | /transport/configuration/flotte/categories/ | NR | ____ |
| bk-flotte-carburants | BOOKING / Configuration | Carburants | /transport/configuration/flotte/carburants/ | NR | ____ |
| bk-flotte-transmissions | BOOKING / Configuration | Transmissions | /transport/configuration/flotte/transmissions/ | NR | ____ |
| bk-flotte-tractions | BOOKING / Configuration | Tractions | /transport/configuration/flotte/tractions/ | NR | ____ |
| bk-flotte-etiquettes | BOOKING / Configuration | Étiquettes de véhicules | /transport/configuration/flotte/etiquettes/ | NR | ____ |
| bk-flotte-types-documents | BOOKING / Configuration | Types de documents | /transport/configuration/flotte/types-documents/ | NR | ____ |
| bk-flotte-types-interventions | BOOKING / Configuration | Types d'interventions | /transport/configuration/flotte/types-interventions/ | NR | ____ |
| bk-flotte-parkings | BOOKING / Configuration | Parkings | /transport/configuration/flotte/parkings/ | NR | ____ |
| bk-flotte-types-personnels | BOOKING / Configuration | Types de personnels | /transport/configuration/flotte/types-personnels/ | NR | ____ |
| bk-flotte-parametres | BOOKING / Configuration | Alertes de la flotte | /transport/configuration/flotte/parametres/ | NR | ____ |
| bk-flotte-interventions | BOOKING / Configuration | Interventions | /transport/configuration/flotte/interventions/ | NR | ____ |
| conf-imprimantes | ADMIN / Configuration | Imprimantes de ce poste | /configuration/imprimantes/ | NR | ____ |
| conf-impression | ADMIN / Configuration | Configuration des documents | /configuration/impression/ | NR | ____ |
| bk-imprimantes | BOOKING / Configuration | Imprimantes de ce poste | /configuration/imprimantes/ | NR | ____ |
| bk-plages | BOOKING / Configuration | Plages horaires | /transport/configuration/plages-horaires/ | NR | ____ |
| bk-typesvoyage | BOOKING / Configuration | Types de voyage | /transport/configuration/types-voyage/ | NR | ____ |
| bk-reglesfidelite | BOOKING / Configuration | Règles de fidélité | /transport/configuration/regles-fidelite/ | NR | ____ |
| bk-planification-caisse | BOOKING / Trésorerie | Planification des caisses | /transport/tresorerie/planification/ | NR | ____ |
| bk-remboursements | BOOKING / Trésorerie | Remboursements | /transport/tresorerie/remboursements/ | NR | ____ |
| bk-domicile | BOOKING / Colisage | Livraison à domicile | /transport/colisage/domicile/ | NR | ____ |
| bk-rapports | BOOKING / Statistique | Rapports | /transport/statistique/ | NR | ____ |
| bk-annuel | BOOKING / Statistique | Activité annuelle | /transport/statistique/annuel/ | NR | ____ |
| platform-institutions | ADMIN / Sécurité | Institutions | /plateforme/institutions/ | NR | Operator/legacy route review |
| platform-packages | ADMIN / Sécurité | Offres commerciales | /plateforme/offres/ | NR | Operator/legacy route review |
| bk-denominations | BOOKING / Trésorerie | Coupures monétaires | /transport/tresorerie/coupures/ | NR | ____ |
| bk-value-types | BOOKING / Trésorerie | Autres valeurs | /transport/tresorerie/valeurs/ | NR | ____ |
| bk-payment-methods | BOOKING / Trésorerie | Modes de paiement | /transport/tresorerie/modes-paiement/ | NR | ____ |
| bk-refund-policies | BOOKING / Trésorerie | Politiques de remboursement | /transport/tresorerie/remboursements-regles/ | NR | ____ |
| bk-treasury-settings | BOOKING / Trésorerie | Règles de caisse et retrait | /transport/tresorerie/regles/ | NR | ____ |
| conf-html-layouts | ADMIN / Configuration | Mise en page HTML | /configuration/modeles/html/ | NR | ____ |

### Supplementary pages and forms — add every discovered detail/form

Duplicate rows as needed. List form field names tested and omitted boundaries explicitly; a screen-checklist pass does not prove every field or action was tested.

| Form/page/type | Module / actor / scope | Fields and conditional fields checked | Actions/negative cases checked | Untested fields/reason | Status / evidence / defect |
|---|---|---|---|---|---|
| ____ | ____ | ____ | ____ | ____ | NOT_RUN |

## 7. Document register — apply protocol D

Enumerate **every type exposed in Configuration des documents / Mise en page HTML and every additional print action discovered**. The examples below are starting rows, not an exhaustive document list. Add one row per actual document type and output format; use a fresh execution row per language/device variant. Mark a missing promised output FAIL/GAP rather than N/A.

| Actual document type / source reference | Module / actor | Paper / language / branch | Baseline correct | One / selected / all property copy | Custom HTML / saved/reopened | Long/optional/multipage | PDF / physical output | Status / evidence / defect |
|---|---|---|---|---|---|---|---|---|
| Ticket / ____ | Transvia / ____ | ____ | ____ | ____ | ____ | ____ | ____ | NOT_RUN |
| Baggage receipt / ____ | Transvia / ____ | ____ | ____ | ____ | ____ | ____ | ____ | NOT_RUN |
| Parcel receipt / ____ | Transvia / ____ | ____ | ____ | ____ | ____ | ____ | ____ | NOT_RUN |
| Cash closure/report / ____ | Transvia / ____ | ____ | ____ | ____ | ____ | ____ | ____ | NOT_RUN |
| Quote/order/delivery/invoice — split into separate type rows | Mercantis / ____ | ____ | ____ | ____ | ____ | ____ | ____ | NOT_RUN |
| POS receipt / ____ | Mercantis / ____ | ____ | ____ | ____ | ____ | ____ | ____ | NOT_RUN |
| Credit note / ____ | Mercantis / ____ | ____ | ____ | ____ | ____ | ____ | ____ | NOT_RUN |
| Payslip / ____ | Talencia / ____ | ____ | ____ | ____ | ____ | ____ | ____ | NOT_RUN |
| HR order/attestation — enumerate exposed types | Talencia / ____ | ____ | ____ | ____ | ____ | ____ | ____ | NOT_RUN |
| Journal/ledger/trial balance — separate report rows | Equilibra / ____ | ____ | ____ | ____ | ____ | ____ | ____ | NOT_RUN |
| Other discovered type / ____ | ____ | ____ | ____ | ____ | ____ | ____ | ____ | NOT_RUN |

## 8. Permission results — use both allowed and denied actors

Duplicate for every exposed protected action encountered in the screen/form inventories. “Button hidden” is not evidence of server-side denial. Normal shared references and legitimate destination handovers must follow the signed business policy, not a blanket deny-all interpretation.

| Action / module | Allowed role and actual user | Expected scope | Allowed result | No-rights/viewer result | Other branch result | Other company/download result | Removed-right result | Evidence / defect |
|---|---|---|---|---|---|---|---|---|
| Generate/retrieve licences | GENERAL / ____ | Selected company/agency | ____ | ____ | ____ | ____ | ____ | ____ |
| Sell ticket / refund (separate rows) | ____ | ____ | ____ | ____ | ____ | ____ | ____ | ____ |
| POS / stock adjustment / payment (separate rows) | ____ | ____ | ____ | ____ | ____ | ____ | ____ | ____ |
| Payroll prepare / approve / pay / own slip (separate rows) | ____ | ____ | ____ | ____ | ____ | ____ | ____ | ____ |
| Post / correct / close accounting (separate rows) | ____ | ____ | ____ | ____ | ____ | ____ | ____ | ____ |
| Restore / import / backup / export / audit (separate rows) | ____ | ____ | ____ | ____ | ____ | ____ | ____ | ____ |
| Other discovered protected action | ____ | ____ | ____ | ____ | ____ | ____ | ____ | ____ |

## 9. Independent reconciliation worksheet

Create one row per source effect and business date. Keep opening fixture balances independent from the app’s final display. Do not combine separate purchases/returns into the simple POS opening-stock example.

- **Cash:** closing = opening + receipts + inbound transfers − expenses − refunds − outbound transfers. Apply the actual approved reversal treatment once. A tender of 25,000 with 5,000 change is net cash +20,000.
- **Stock:** closing = opening + receipts + eligible returns + transformation outputs − sales/issues − losses − transformation inputs, with approved count adjustments. Track warehouse/lot separately; reservation is not the same as physical delivery.
- **Internal transfer:** one treasury −5,000, the other +5,000; total company cash effect 0.
- **Customer/supplier exposure:** reconcile invoices, credit notes, allocations, advances and reversals by source, including partial settlement.
- **Payroll:** approved earnings minus employee deductions equals net; employer charges are separate. Compare paid amount to the approved snapshot and outstanding loan schedule.
- **Accounting:** debits equal credits for each posted entry and trial balance. Also verify the correct account, date, branch and source link; a balanced but wrongly mapped entry fails.

| Date / source reference | Company / branch / actor | Source amount/quantity | Expected cash effect | Expected stock/debt/payroll effect | Actual linked treasury/stock/payment refs | Linked ledger refs / debit / credit | Difference / explanation | Verdict |
|---|---|---|---|---|---|---|---|---|
| Ticket 10,000 / ____ | ____ | 10,000 XAF | +10,000 | One seat; one paid ticket | ____ | ____ | ____ | NOT_RUN |
| POS simple fixture / ____ | ____ | 2 × 10,000 XAF | +20,000 | 10 → 8 units | ____ | ____ | ____ | NOT_RUN |
| Expense / ____ | ____ | 2,000 XAF | −2,000 | Approved expense | ____ | ____ | ____ | NOT_RUN |
| Internal transfer / ____ | ____ | 5,000 XAF | −5,000 / +5,000 | Company net cash 0 | ____ | ____ | ____ | NOT_RUN |
| Refund/credit / ____ | ____ | Approved policy amount ____ | ____ | ____ | ____ | ____ | ____ | NOT_RUN |
| Payroll / ____ | ____ | Independent approved net ____ | ____ | ____ | ____ | ____ | ____ | NOT_RUN |
| Purchase/settlement / ____ | ____ | ____ | ____ | ____ | ____ | ____ | ____ | NOT_RUN |
| Other source / ____ | ____ | ____ | ____ | ____ | ____ | ____ | ____ | NOT_RUN |

## 10. Company-week execution log

Duplicate one row **per actual employee per active business date**. Use separate normal accounts. Simulated business dates are not evidence of elapsed outage/stability time. HR/payroll period testing remains an isolated month-end overlay.

| Business date / Day 1–5 | Actual username / role | Company / branch / module | Task completed | Source refs / amounts / opening → closing | Expected vs actual | Status / evidence / defects |
|---|---|---|---|---|---|---|
| ____ | ____ | ____ | ____ | ____ | ____ | NOT_RUN |

At each day-end list unresolved drafts, pending provider payments, queued/failed jobs, open trips/deliveries, unpaid balances and unexplained differences. Carry them to the next day rather than silently starting a fresh fixture.

## 11. Defect and retest template

Copy this block inside this same file for every defect. Keep raw evidence privately and cite a redacted filename/reference here. Do not attach a database dump, real payslip, raw licence code, token, invitation or secret-bearing network trace.

### DEF-LOCAL-___ — concise problem title

- Severity / priority / defect type (BUG, GAP, UI, ENV): ____
- Case and screen IDs: ____
- Source commit / URL path / browser / date-time / language: ____
- Company / agency / role / actual username / source record IDs: ____
- Preconditions and opening balances: ____
- Reproduction steps: 1. ____ 2. ____ 3. ____
- Expected behavior and independent expected amount/count: ____
- Actual behavior, message/HTTP status and actual amount/count: ____
- Financial/data/privacy impact; whether original records were preserved: ____
- Reproducibility (attempts/failures) and other scopes/browsers affected: ____
- Redacted screenshot/log/print evidence references: ____
- Workaround and owner: ____
- Original execution verdict: ____
- Retest date / new commit / tester / actual result / evidence: ____
- Adjacent permissions, money, stock and document regression checks: ____
- Final disposition approved by QA lead: ____

For a BLOCKED test record: case ID, missing prerequisite, environment owner, unblock action and target date. Keep a product GAP separate from an unavailable device/provider account.

## 12. Final local QA report and handover decision

### Case totals

Count detailed cases separately from screen/form/document variants; do not inflate coverage by adding different inventory totals together.

| Metric | Count |
|---|---|
| Detailed cases in this file | 88 |
| PASS | ____ |
| FAIL | ____ |
| BLOCKED | ____ |
| NOT_RUN | ____ |
| Approved N/A | ____ |
| Check: five status counts above sum to detailed case count | ____ |
| Screen registry entries in section 6 | 211 |
| Screens checked / failed / blocked / remaining | ____ |
| Discovered forms / fields checked / untested field groups | ____ |
| Document types/variants checked / remaining | ____ |
| Mandatory P0 cases unpassed | ____ |
| Open S0 / S1 / S2 / S3 defects | ____ / ____ / ____ / ____ |
| Reconciled sources / unexplained differences | ____ |
| Restore comparison completed | ____ |

### Module and operational verdicts

| Area | PASS / FAIL / BLOCKED / NOT_RUN | Evidence and remaining gaps |
|---|---|---|
| General Administration / companies / module licences | NOT_RUN | ____ |
| Pilotis — Administration / roles / recovery | NOT_RUN | ____ |
| Transvia — Transport / cash / baggage / parcels | NOT_RUN | ____ |
| Mercantis — Commerce / Stock / settlement | NOT_RUN | ____ |
| Talencia — HR / Payroll / self-service | NOT_RUN | ____ |
| Equilibra — Accounting / producer imports | NOT_RUN | ____ |
| HTML documents / printing / copied properties | NOT_RUN | ____ |
| Shared messages / contacts / tasks / notifications | NOT_RUN | ____ |
| Company/branch/employee privacy and permissions | NOT_RUN | ____ |
| Cross-module financial reconciliation | NOT_RUN | ____ |
| Local backup/export/restore/service restart | NOT_RUN | ____ |
| FR/EN / usability / performance | NOT_RUN | ____ |

### Decision — readiness for HOSTED STAGING TESTS only

Choose one: **GO TO HOSTED STAGING / CONDITIONAL GO TO HOSTED STAGING / NO GO**: ____

- GO requires all applicable mandatory local cases complete, no open S0/S1, no unexplained financial/stock/payroll/ledger differences, company/role isolation verified, a successful recovery drill and explicit disposition of every untested/blocked item.
- CONDITIONAL GO requires written QA lead and product-owner acceptance of named noncritical gaps; it cannot waive data loss, cross-company disclosure or incorrect money. A critical missing rig/fixture remains BLOCKED and prevents unconditional approval.
- NO GO applies when critical work, isolation, reconciliation or recoverability fails/is unverified. Attach the exact blocking case/defect IDs.
- Unavailable external provider/printer/LAN capabilities remain named blockers for those features. They cannot be advertised as qualified from a local-only pass.

Blocking case/defect IDs: ____

Known gaps and untested areas: ____

Accepted noncritical risks / owner / follow-up date: ____

Recommended build for hosted staging: ____

QA lead / date: ____

Accountant/finance reviewer / date: ____

Environment operator / date: ____

Product owner / date: ____

**Returning results:** send this completed file back, with private redacted evidence references and no credentials. Preserve original failed entries and appended retests. The operator retains protected backups and raw evidence in the approved test workspace.

## 13. Explicitly deferred: hosted deployment and online/offline campaign

These are required future tests, not local passes and not claims that the capabilities are complete. The central application working on localhost does not prove them. The current offline financial restrictions remain product gaps even if their protective refusals work correctly.

| Future gate | Required later evidence | Status |
|---|---|---|
| Hosted central deployment | Approved HTTPS origin, deployment configuration, company-prefixed authentication/static/files, real worker/monitoring and supported PostgreSQL behavior | DEFERRED |
| Windows installer on clean machine | Correct package/build, hidden service execution, shortcut, actual reboot/autostart, LAN access, reinstall/upgrade/recovery and data-preserving uninstall | DEFERRED |
| Agency enrollment and initial download | One-use company/agency-scoped pairing, assigned staff/permissions/files, interruption/resume, no foreign company/payroll or issuer secrets | DEFERRED |
| Agency local daily use | Employees consistently use the local agency address on a working LAN; separate local database; approved offline authorization duration | DEFERRED |
| WAN loss and reconnection | Timed real outage with LAN/server powered; durable saved operations; measured pending queue; reconnect/retry/restart and source-ID/file reconciliation | DEFERRED |
| Full financial offline coverage | Complete accounting lines, commerce document lines/stock/payments and payroll aggregates; correct corrections and accounting imports across nodes | DEFERRED — unfinished |
| Multiple writers and conflicts | Two agency databases plus central; last seat/unit, global quota/credit/refund ownership, clone/replacement fencing and no silent overwrite | DEFERRED — incomplete |
| Licence/role/device changes while disconnected | Refresh, expiry and revocation delay, staff disabling and controlled recovery with pending work | DEFERRED |
| Long outage, WAN flapping and payment providers | No duplicate effects; pending provider requests never treated as confirmed; retained failures/conflicts | DEFERRED |
| Local disk/server loss and production recovery | Backups containing local-only work/queues/files, protected keys, replacement identity and reconciliation without parallel writers | DEFERRED |

**Current offline limitations to carry forward:** local Accounting is unavailable; Commerce/Payroll financial writes are blocked/restricted; new shared customers/global loyalty changes and some Transport loyalty-dependent sales are unavailable locally. Unsupported financial evidence can block the whole outbound queue while retaining its records. A valid module licence does not remove these restrictions. Do not disable the guards or clear pending queues to make a later sync test pass.

## 14. Terms used in this file

- **Central SaaS:** the main multi-company application, even when it runs on a local test PC before hosting.
- **Company/tenant:** a separately addressed company with its own database. A branch/agency is not a different tenant.
- **Agency node:** a separately installed local application/database for one agency; two browser tabs against central are not two nodes.
- **Licence:** module entitlement with its own expiry/limits; employee permissions are still separate. Administration is free.
- **Pairing token:** one-use approval used to enroll a local agency server; separate from module licence codes and user passwords.
- **Offline authorization:** a bounded period in which the approved agency can work without contacting central; it is not unlimited access.
- **Pending:** work or payment not yet durably completed/confirmed. A pending operation is not a completed synchronization/payment.
- **Soft delete:** an eligible record is hidden from ordinary use but retained for authorized recovery; it does not imply posted financial evidence may be deleted.
- **Posted/closed:** validated financial/period evidence subject to protective correction rules; corrections retain original provenance.
- **Reconciliation:** independently matching source references and quantities/amounts across modules; matching only the final grand total is insufficient.

Document basis: source navigation registry and local implementation at `93200b5` (including licence feature `dcdbf24`), plus the project continuation/handoff. This document defines work for QA and records no execution passes.
