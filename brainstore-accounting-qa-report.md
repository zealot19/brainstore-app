# Brainstore Accounting — QA Findings and Capability Gaps

**Date:** 28 November 2026 · Africa/Douala (UTC+1)  
**Application:** G-Accounting, http://127.0.0.1:8000/comptabilite/  
**Access:** existing administrator session, connected Chrome browser  
**Method:** browser UI testing with clearly labeled QA entries, cross-module QA payroll import, validation boundaries, reconciliation, and a mobile sample.

## Result

**All 14 navigation screens were visited. Two defects were confirmed:** the dashboard ignores its stated reporting cutoff for future-dated entries, and the mobile entry form clips its validation action.

The tested desktop posting, balancing, import-deduplication, account hierarchy, template restrictions, attachment requirement, fiscal-year date checks, closed-journal selection, and reversal flows worked. Financial statements reconciled for the QA scenarios. This is not a certification of regulatory correctness or exhaustive verification of every role, edge case, and integration.

The module exposes a general-ledger workflow and six statements. Several broader accounting capabilities were **not found in the tested UI**. Those are listed as scope/deployment gaps, not asserted to be absent from all backend code or from other modules.

## Confirmed defects

### ACC-01 — Dashboard includes future postings despite an earlier stated cutoff

**Severity: High** · Tableau de bord

Reproduction setup:

- Current fiscal year: 2026.
- As-of date shown on the dashboard: **28 November 2026**.
- Net current-date sales: 50,000 XAF after the QA sale reversal.
- Current-date operating expense: 40,000 XAF.
- Validated QA payroll import: 354,902 XAF, posting date **30 November 2026**.

Steps:

1. Post current-date QA revenue/expense entries and validate a payroll import dated 30 November.
2. Open the dashboard on 28 November.
3. Open Compte de résultat, explicitly set Date de référence to **28 November**, and generate it.
4. Compare the results and margins.

Expected: reports claiming the same cutoff should exclude the 30 November posting and show the same current result. Alternatively, a full-year dashboard must clearly identify that it includes future-dated postings.

Actual:

| View | Stated cutoff | Result | Net margin |
| --- | --- | ---: | ---: |
| Dashboard | `ARRÊTÉ AU 28 NOV. 2026` | **−344,902 XAF** | about −690% |
| Income statement | 1 January–28 November 2026 | **+10,000 XAF** | 20.0% |
| Full-year statement, including payroll | 31 December 2026 | **−344,902 XAF** | includes the future posting |

The difference is exactly **354,902 XAF**, the payroll entry dated 30 November. The dashboard also includes that payroll in its expense breakdown. The dashboard was revisited and the mismatch remained.

Impact: the headline dashboard can report a loss when the dated financial statement shows a profit for the same stated cutoff. Users cannot safely interpret the dashboard's date label.

Suggested fix: apply the same cutoff rule to all dashboard queries, charts, and aggregates, or change the dashboard scope and wording consistently. Add a regression case with a validated posting dated after the dashboard date but inside the current fiscal year.

### ACC-02 — Mobile entry footer clips “Enregistrer et valider”

**Severity: Medium** · Opérations → Nouvelle écriture

Steps:

1. Use a **390 × 844** viewport.
2. Open Opérations → Nouvelle écriture.
3. Inspect the fixed action footer.

Expected: Cancel, Save draft, and Save/validate actions should fit or wrap into a usable mobile arrangement.

Actual: only Cancel and part of the draft-save area fit. The validation button lies completely beyond the visible right edge and is clipped by the form. The footer does not wrap or expose a horizontal scrolling control.

DOM geometry observed during the visual check:

| Element | Geometry / behavior |
| --- | --- |
| Viewport | width 390 px |
| Entry form | left 16, right 374; width 358; overflow-x hidden |
| Action footer | width 358; content width about 613; overflow-x visible |
| Save/validate button | left about **394.9**, right about **628.8** |

The visible-DOM interaction list omitted the clipped validation button. The document itself remained 390 px wide, so ordinary page-level horizontal scrolling did not expose the action.

Impact: direct validation from the entry form is inaccessible to ordinary touch interaction at this viewport. Saving a draft and validating later from the list is a workaround, not a complete mobile flow.

Suggested fix: wrap or stack footer actions, shorten labels/hide desktop shortcut hints on narrow screens, and verify all primary controls at common mobile widths.

## Control and usability concerns

These observations deserve a product decision or improvement, but are not counted as additional proven accounting-calculation defects.

### C-01 — Treasury total and its breakdown use unclear semantics

After the QA sale reversal, the only treasury account with a balance was 5711 at **−20,000 XAF**. The trial balance showed its 20,000 credit balance and the balance sheet correctly classified it under treasury liabilities.

The dashboard nevertheless showed **Trésorerie: 0 XAF** both in its KPI and summary heading, while listing **5711: −20,000** immediately beneath it. The alert text used “disponibles”, which could mean available positive funds rather than net treasury.

Clarify the metric: show net treasury and overdrafts separately, or explicitly label a zero-clamped figure as available funds. The current general label does not reconcile intuitively with its own breakdown.

### C-02 — Negative debit/credit input silently becomes positive

Typing `-100` in a debit field and `-100` in the corresponding credit field produced positive **100 / 100**, enabled validation, and saved a balanced 100 XAF draft. The negative sign was removed rather than generating a validation message.

Debit/credit columns normally use positive magnitudes, so this may be intentional input normalization. It is still a data-entry risk for pasted signed values. Prefer an explicit rejection or an explanation rather than silently changing the entered sign. Signed opening balances correctly retained `-100` in a separate test; that field's behavior was not defective and the edit was cancelled.

### C-03 — Future-year closing preview lacks chronology warnings

A separate, empty **2027** fiscal year was created while 2026 remained current and open. On 28 November 2026, the 2027 closing wizard offered the final closing action after showing checks for drafts, suspense accounts, and general balance.

Its preview said it would create 2028 and opening entries. It showed no warning about closing a year that had not started or about the prior year still being open. **Final closing was not executed**, so this is a missing preflight warning/guard to review, not proof that the final server endpoint permits an invalid close.

### C-04 — Prefix account lookup needs careful confirmation

Typing `605` in the free-entry account lookup resolved to final account **6051 — Fournitures non stockables — eau**, and that was the account posted. The displayed account label made the selection visible. Template configuration explicitly documents selecting the first final account for an allowed prefix.

This is not reported as a wrong-account posting bug. For free entry, consider requiring explicit choice when a prefix has multiple matches, so users do not confuse a search prefix with an exact account code.

## Capabilities not found in the tested Accounting UI

The visible scope is configuration, manual entries, installed-module imports, and statements. The following workflows were not exposed in the 14 menus or relevant account/entry screens inspected. Confirm which belong in Accounting, another module, or the product roadmap.

| Gap | Evidence / present limitation | Why it matters if in scope |
| --- | --- | --- |
| Bank reconciliation | No bank-statement import, statement-line matching, reconciliation session, or unmatched-bank-item screen found. | Ledger balances alone do not reconcile bank statements. |
| Customer/supplier matching (lettrage) and open items | Customer account actions expose detail, edit, statement, and close. The invoice and partial receipt remain independent entries in the running statement; no allocation/matching action was found. | Identifying which invoices are settled requires more than an account balance. |
| Aging, due dates, and collections/payables follow-up | Entry fields contain date, journal, account, label, amounts, and detail; no due-date/aging workflow appeared in the tested screens. | An outstanding 30,000 balance cannot be analyzed by overdue invoice from this UI alone. |
| Per-report fiscal-year choice and comparative statements | Operation lists have an Exercice selector. Statement parameters expose dates and other filters but no fiscal-year selector; settings define the global current year. Bilan and result display one exercise column, without an exposed N−1 comparison. | Historical review and comparisons should not require changing a shared global working year. Behavior after changing that global year was not tested. |
| Cash-flow statement and fuller reporting package | Reports available: account statement, journal, general ledger, trial balance, balance sheet, income statement. No separate cash-flow statement or notes/report-package workflow found. | Broader financial analysis and reporting may require additional outputs. No statutory-compliance conclusion is drawn. |
| Monthly/period lock dates | Inspected controls include journal open/closed, fiscal-year closing, and validated-entry editing. No month-close or posting lock-date control was exposed. | Users may need to protect reconciled/reporting months while keeping a year open. No backend absence is asserted. |
| Multi-currency transactions/revaluation | Settings expose one bookkeeping currency. Entry rows show debit/credit in that currency; no original currency, transaction exchange rate, or revaluation workflow was found. | Foreign-currency books need more than changing a currency label. |
| Cost centers, projects, analytical dimensions, and budgets | No analytical dimension on entry lines and no corresponding report/menu appeared. | Department/project profitability and budget-versus-actual work would need another feature/module. |
| Fixed-asset register and depreciation schedules | A depreciation posting template exists, but no asset register or automated depreciation schedule was found in Accounting. | A template is not an asset-management lifecycle. |
| External accounting-file import/mapping | The Accounting import wizard offers G-Booking, G-HR & Payroll, and G-Business; no CSV/Excel accounting-file mapping flow was exposed there. Generic Administration import facilities were not evaluated for this purpose. | Data migration and external system interfaces may require a separate importer. |
| VAT workflow beyond postings | A monthly VAT liquidation template exists; no dedicated VAT reconciliation/declaration workflow was exposed. | Posting templates alone do not establish end-to-end tax processing. Legal correctness was not evaluated. |

**Deployment limitation:** G-Business is explicitly marked **non installé** in the import wizard. Its integration was therefore unavailable in this instance; that is not proof of a missing implementation.

## Tests that passed

| Area | Executed result |
| --- | --- |
| Imbalanced entry | A 100,000 debit / 90,000 credit draft was allowed as a draft; direct validation was disabled; server validation rejected the 10,000 imbalance. |
| Balanced posting | Correcting the credit to 100,000 posted successfully with journal numbering. |
| Expense posting | A 40,000 QA expense posted and appeared in statements. |
| Customer account | QA account 41199 created; 50,000 invoice and 20,000 receipt produced a 30,000 debit balance and correct running statement. |
| Hierarchy protection | Creating 7019 below already-posted account 701 was rejected: the parent was already movemented. |
| Draft exclusion | The unvalidated payroll import was excluded from the income statement even with a 31 December cutoff that included its posting date. |
| Payroll import | Preview and import matched the validated QA payroll at 354,902 debit/credit; one balanced draft batch created. |
| Import deduplication | Exact repeated import was blocked. Changing from all agencies to Siège social also remained blocked, referencing the original transaction. |
| Batch posting | Payroll transaction validated and its liability/expense totals reconciled. |
| Transport import preview | 7,000 debit cash; 5,000 passenger revenue and 2,000 baggage revenue. Preview matched source QA receipts; this preview was not imported. |
| Controlled template | Two lines configured, including automatic credit balancing; initial amounts balanced at 1,000 each. |
| Template account rule | Using 41199 where only 5711 was allowed blocked draft save with a model/account error. |
| Required attachment | A balanced entry using the QA template could not validate without a supporting file. It was retained as a draft. |
| Signed opening balance | Negative input remained negative. No changed opening balance was saved. |
| Fiscal-year overlap | A new year overlapping December 2026 was rejected. |
| Fiscal-year duration | Reversed dates were rejected; valid separate 2027 dates saved. 2026 stayed current. |
| Posting date | Changing a draft date to 1 January 2028, outside every open year, was rejected. The edit was discarded. |
| Journal status | QA journal QAJ closed successfully and disappeared from new-entry choices. |
| Validated edit protection | With `allow_edit_validated = false`, Modifier opened a read-only posted-entry view rather than an editable form. |
| Reversal | A separate mirror draft was created, preserving the original. Debit/credit sides were verified and the reversal validated. |
| Statement arithmetic | Trial balance, general ledger, journal, account statement, balance sheet, and income statement reconciled for the controlled scenarios. |
| Credit treasury presentation | The balance sheet moved the QA cash account's 20,000 credit balance to treasury liabilities and remained balanced. |

## Reconciliation evidence

| Stage / cutoff | Observed result |
| --- | --- |
| Sale 100,000 less expense 40,000 | Cash 60,000; profit 60,000; trial balance debit/credit movements 140,000 each. |
| Payroll batch still draft, cutoff 31 December | Profit remained 60,000: draft excluded. |
| Payroll validated, before invoice/receipt/reversal, cutoff 31 December | Assets 60,000; payroll liabilities 354,902; result −294,902; balance sheet balanced. |
| Customer invoice and partial receipt | Account 41199: debit 50,000, credit 20,000, closing debit 30,000. Cash became 80,000 before sale reversal. |
| After sale reversal, cutoff 28 November | Journal movements 310,000 debit and credit; income-statement revenue 50,000, expense 40,000, profit 10,000. |
| After reversal, cutoff 31 December | Assets 30,000; payroll liabilities 354,902; treasury liabilities 20,000; result −344,902; total liabilities/equity 30,000. |

The future payroll entry explains the legitimate difference between 28 November and 31 December statements. The dashboard incorrectly labels the latter scope as the former (ACC-01).

## All 14 screens — coverage

| # | Screen | Depth reached |
| --- | --- | --- |
| 1 | Tableau de bord | Initial empty and final populated views; aggregates compared with statements; cutoff defect reproduced. |
| 2 | Paramétrage | Posting, final-account, balance, date, edit, import, attachment, numbering, closing, currency, and alert settings inspected. None changed. |
| 3 | Exercices | Overlap/duration rejection, creation of non-current 2027, and closing preview. No year closed. |
| 4 | Plan comptable | Search, account creation, signed input, hierarchy protection, account detail/actions. |
| 5 | Modèles de saisie | Existing templates, QA template creation, line editor, balancing, account and attachment restrictions. |
| 6 | Journaux comptables | Existing journals, QA journal creation, closing, and new-entry exclusion. |
| 7 | Opérations | Draft/save/post, imbalance, numbering, invalid date, read-only validated record, reversal, template use, amount normalization, mobile form. |
| 8 | Transactions | Payroll preview/import/validation, duplicate checks, Transport preview, metadata/history. Batch invalidation not executed. |
| 9 | Relevé de compte | Customer statement generated; opening/movements/running/closing balances inspected. |
| 10 | Journal | Generated through 28 November; lines, journal references, totals, and reversal inspected. |
| 11 | Grand livre | Generated; account sections and progressive balances reconciled. |
| 12 | Balance | Generated; debit/credit and account balances reconciled; attempted CSV export. |
| 13 | Bilan | Generated at current and year-end cutoffs; assets/liabilities/result and credit treasury classification checked. |
| 14 | Compte de résultat | Generated with 28 November and 31 December cutoffs; payroll/draft effects and dashboard discrepancy checked. |

## Blockers and unverified areas

- **CSV:** clicking Balance → Exporter (CSV) navigated to its export URL, but Chrome displayed `ERR_BLOCKED_BY_CLIENT`. Downloaded bytes, formatting, escaping, and reconciliation of the exported file remain unverified. This is not classified as an application defect.
- **Print/PDF and uploads:** no physical print or PDF output was verified; no document uploaded. Missing-required-attachment behavior was tested.
- **Fiscal-year close:** preview inspected only. No final closing, opening-balance generation, carry-forward, reopening, result appropriation, or sequential-year execution was performed.
- **Permissions/security:** administrator session only. Manager restrictions, other users, cross-agency authorization, API bypasses, concurrent posting/import, and segregation of duties require further testing. UI success is not proof of backend security across roles.
- **Other integrations:** Transport receipts previewed only. Transport expense/parcel import, HR payment import, altered-source resynchronization, and unavailable G-Business integration were not completed.
- **Account/report boundaries:** all opening-balance migrations, date-range opening carryovers, account-class aggregation modes, multi-year transitions, all sorts/pages/filters, and all account closing/reopening paths were not exhaustively tested.
- **Operational depth:** no full data-volume/performance test, complete keyboard/accessibility audit, browser matrix, or all mobile screens.
- **Compliance/source review:** no source-code/database audit or independent statutory/accounting-framework certification. The feature-gap table describes the UI, not backend proof of absence.

## Retained QA records and final state

No real funds were transferred. Posting these entries changes the application's general ledger; it does not represent actual trading. Test entries remain clearly labeled for reproduction. No permanent deletion was performed.

| Record | Final state |
| --- | --- |
| Current year | 2026 remains open and current. |
| Added year | 2027, 1 January–31 December, open, not current, no entries. |
| Added customer account | 41199 — QA TEST customer receivable; initial balance zero; net debit 30,000. |
| Added template | QAMOD — QA TEST required support; two controlled lines; supporting document required. |
| Added journal | QAJ — QA TEST journal control, closed, no entries. |
| 00001/2026 | QA TEST cash sale, 100,000, validated; original preserved. |
| 00002/2026 | QA TEST operating expense, 40,000, validated to account 6051. |
| 00003/2026 | QA payroll import, dated 30 November, 354,902, validated in PAIE. |
| Import batch | 261128-004150, G-HR & Payroll / November salaries, validated, one operation. |
| 00004/2026 | QA TEST customer invoice, 50,000, validated. |
| 00005/2026 | QA TEST customer partial receipt, 20,000, validated. |
| 00006/2026 | Negative-input test normalized to positive 100; draft; rejected 2028 date edit not saved. |
| 00007/2026 | Supporting-document test, 1,000; draft, not validated. |
| 00008/2026 | Mirror of 00001, 100,000; validated reversal. |

Final totals: **six validated entries, two drafts**. Account 5711 has a **20,000 XAF credit balance** after the QA reversal. This is a general-ledger test result, not an actual cash transfer. The shared Transport/HR cash-ledger balance was not modified by these manual Accounting journal entries. The app was left on the Accounting dashboard with the normal viewport restored.

## Priorities

1. Fix dashboard cutoff consistency and mobile action visibility.
2. Clarify treasury-total semantics, signed amount normalization, and future-year closing safeguards.
3. Confirm the desired business scope for bank reconciliation, matching/aging, per-report fiscal years, comparative/cash-flow reports, period locks, multi-currency, and analytical dimensions.
4. Complete role, concurrency, export/print, integration, migration, and actual closing-cycle tests before claiming full coverage.
