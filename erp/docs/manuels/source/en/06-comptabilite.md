---
titre: Equilibra · Keep and review the accounts
sous-titre: Task guide
accroche: Your daily, period-end and occasional jobs, step by step.
roles: Authorized users and managers
version: 2.0
date: 15 December 2026
task_pages: true
---

# Choose your job

Choose your job in the contents first. Each task gives prerequisites, actions and an outcome to check. Examples use Amour Mezam and XAF amounts. Use dates from your actual period. Setup tasks are at the end: use them when a reference is missing.

# Daily work

## EQU-01 — Enter a balanced manual entry

**For :** Accountant

**Goal :** Record a supported voucher as a draft for review. Training example: two XAF 10000 lines.

**Before you start :** The year and journal are open. Accounts exist and accept posting. You can create entries. The actual account allocation has been approved.

1. Open **Accounting entries › Operations**.
2. Click **New entry**.
3. Choose **Branch** and **Journal**.
4. Leave **Template: No template** for this free entry.
5. Enter the actual voucher **Date**.
6. Enter **Label**; example: Supplies purchase FC-15.
7. On the first line, enter the debited **Account** and select the suggested posting account.
8. Enter its **Label**, then **Debit: 10000**, leaving Credit blank.
9. On a second line, choose the credited account; use **Add a line** if needed.
10. Enter **Credit: 10000**, leaving Debit blank.
11. Check totals and **Balanced entry**.
12. Click **Save draft**.
13. Keep the entry number to attach its supporting document and validate using [EQU-02](#equ-02-attach-evidence-and-validate-an-entry).


**Result :** The entry appears as Draft. Drafts are not yet included in reports based on validated entries.

**If something goes wrong :** Negative amount: enter a positive value in the correct debit/credit column. Account refused: check account state and allowed journal prefixes. Balance does not choose the correct accounting allocation.

## EQU-02 — Attach evidence and validate an entry

**For :** Accountant

**Goal :** Include a reviewed entry in accounting reports.

**Before you start :** The [EQU-01](#equ-01-enter-a-balanced-manual-entry) draft exists. You can attach evidence and validate. Any documents required by its template are available.

1. In **Accounting entries › Operations**, search for the number.
2. Open **Detail**.
3. Check branch, date, journal, accounts and equal debits/credits.
4. Read **Avant de valider** for missing evidence or data.
5. Click **Send an attachment**.
6. Select the voucher PDF, JPG or PNG and wait for it to appear in **Attachments**.
7. Click **Validate**.
8. Confirm if the confirmation dialog requests it.
9. Check **Validated** status, then its presence in the period journal.


**Result :** The validated entry is included in reports covering its date, branch and journal.

**If something goes wrong :** Validate disabled: read Before validating. A balanced entry can still fail for missing evidence, a closed/non-posting account or a journal rule. Correct the cause; do not remove a rule merely to force validation.

## EQU-03 — Correct a draft entry

**For :** Accountant

**Goal :** Correct the existing voucher without creating another entry.

**Before you start :** The entry is Draft and its period is open. You can edit it.

1. Find the entry in **Accounting entries › Operations**.
2. Open **Edit** on its row.
3. Correct the field or line identified by the supporting document.
4. Use **Add a line** for a missing line, or **Delete the line** for an incorrect removable line.
5. Check equal totals.
6. Click **Save draft**.
7. Reopen the entry and check the correction before [EQU-02](#equ-02-attach-evidence-and-validate-an-entry).


**Result :** The same entry number retains corrected data and its history.

**If something goes wrong :** A validated or system entry may not be editable. Use approved invalidation or reversal, never deletion of its source document to hide the error.

## EQU-V01 — Review: Print — Operations

**For :** Authorized accountant

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Accounting entries › Operations**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Print**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

# End of day or period

## EQU-05 — Import operations from a business module

**For :** Accountant

**Goal :** Import reviewed source data without recreating its payments.

**Before you start :** The source module is installed. Sources, treasury/item accounts and import journal have been checked. You can import transactions.

1. Open **Accounting entries › Transactions**.
2. Click **Import**.
3. Choose **Module**: Transvia, Talencia or Mercantis, and wait for types to reload.
4. Choose the **Import type** matching the reviewed sources, for example payments for settled payroll.
5. Choose **Branch** and **Journal**.
6. Choose **Month** then month/year, or **Dates** then start/end.
7. Click **Preview**.
8. Check count, dates, accounts, amounts and warnings for each entry.
9. If scope is wrong, click **Modifier la source** and revise the selections.
10. Click **Importer … entry(ies)** when the preview is approved.
11. In Transactions, open the created batch and check its state.


**Result :** A batch groups generated entries. Depending on settings, they are drafts or validated; money is not paid again.

**If something goes wrong :** Already imported: review the existing batch. Monthly imports may date entries at month-end, so earlier cut-off reports exclude them. Do not repeat imports to compensate for filter differences.

## EQU-06 — Validate a batch and find rejected entries

**For :** Accountant

**Goal :** Review an import through full validation or identify specific rejections.

**Before you start :** The [EQU-05](#equ-05-import-operations-from-a-business-module) batch exists. You can view its operations and validate transactions.

1. Open **Accounting entries › Transactions** and search for the batch number.
2. Open **Actions › Voir les opérations**.
3. Check entry dates, journals, accounts and amounts.
4. Return to the batch and click **Validate**.
5. Read the result; if Partial, note entry numbers and rejection reasons.
6. Open each rejected entry and correct the approved allocation or missing evidence.
7. Return to the batch to validate remaining pending entries.
8. Check the final state and that no rejection remains unhandled.


**Result :** Accepted entries are Validated. A Partial batch remains unfinished even when some entries are balanced.

**If something goes wrong :** Amour Mezam example: the PAIE journal rejected an account outside its allowed prefixes. Correct the allocation; do not pay salary or tax again to correct the batch.

## EQU-REPORT-balance — Produce a trial balance

**For :** Accountant

**Goal :** Produce a report with the same period, accounts and scope as your review.

**Before you start :** Entries to include are Validated. Opening balances are prepared and you can view reports; export requires the corresponding permission.

1. Open **Financial statements › Trial balance**.
2. Choose **Fiscal year**; it fills that year’s dates.
3. Choose **Display mode** and **Account type**; leave All accounts for an overall view.
4. Choose **Branch** or all authorized branches.
5. Enter **Start date** and **End date**; example: 01/12/2026 to 31/12/2026.
6. Click **Generate**.
7. Check title and period in the resulting document.
8. Use **Export (CSV)** or **Print** after review.


**Result :** The report uses validated entries selected by its filters. Keep the period and parameters with the export.

**If something goes wrong :** Missing amount: compare status, voucher date, branch, journal and account filters. A trial balance limited to one class need not balance overall. Balance sheet and income statement need accounting review before distribution.

## EQU-REPORT-releve — Explain an account balance

**For :** Accountant

**Goal :** Produce a report with the same period, accounts and scope as your review.

**Before you start :** Entries to include are Validated. Opening balances are prepared and you can view reports; export requires the corresponding permission.

1. Open **Financial statements › Account statement**.
2. Choose **Fiscal year**; it fills that year’s dates.
3. In **Account**, enter the exact number and select its suggestion.
4. Choose **Branch** or all authorized branches.
5. Enter **Start date** and **End date**; example: 01/12/2026 to 31/12/2026.
6. Click **Generate**.
7. Check title and period in the resulting document.
8. Use **Export (CSV)** or **Print** after review.


**Result :** The report uses validated entries selected by its filters. Keep the period and parameters with the export.

**If something goes wrong :** Missing amount: compare status, voucher date, branch, journal and account filters. A trial balance limited to one class need not balance overall. Balance sheet and income statement need accounting review before distribution.

## EQU-REPORT-journal — Review entries in a journal

**For :** Accountant

**Goal :** Produce a report with the same period, accounts and scope as your review.

**Before you start :** Entries to include are Validated. Opening balances are prepared and you can view reports; export requires the corresponding permission.

1. Open **Financial statements › Journal**.
2. Choose **Fiscal year**; it fills that year’s dates.
3. Choose **Journal**, or All journals for the general journal.
4. Choose **Branch** or all authorized branches.
5. Enter **Start date** and **End date**; example: 01/12/2026 to 31/12/2026.
6. Click **Generate**.
7. Check title and period in the resulting document.
8. Use **Export (CSV)** or **Print** after review.


**Result :** The report uses validated entries selected by its filters. Keep the period and parameters with the export.

**If something goes wrong :** Missing amount: compare status, voucher date, branch, journal and account filters. A trial balance limited to one class need not balance overall. Balance sheet and income statement need accounting review before distribution.

## EQU-REPORT-grandlivre — Review general-ledger movements

**For :** Accountant

**Goal :** Produce a report with the same period, accounts and scope as your review.

**Before you start :** Entries to include are Validated. Opening balances are prepared and you can view reports; export requires the corresponding permission.

1. Open **Financial statements › General ledger**.
2. Choose **Fiscal year**; it fills that year’s dates.
3. Choose **Account type** and use **Accounts starting with** only to restrict accounts.
4. Choose **Branch** or all authorized branches.
5. Enter **Start date** and **End date**; example: 01/12/2026 to 31/12/2026.
6. Click **Generate**.
7. Check title and period in the resulting document.
8. Use **Export (CSV)** or **Print** after review.


**Result :** The report uses validated entries selected by its filters. Keep the period and parameters with the export.

**If something goes wrong :** Missing amount: compare status, voucher date, branch, journal and account filters. A trial balance limited to one class need not balance overall. Balance sheet and income statement need accounting review before distribution.

## EQU-REPORT-bilan — Produce a balance sheet at a cut-off date

**For :** Accountant

**Goal :** Produce a report with the same period, accounts and scope as your review.

**Before you start :** Entries to include are Validated. Opening balances are prepared and you can view reports; export requires the corresponding permission.

1. Open **Financial statements › Balance sheet**.
2. Choose **Fiscal year**; it fills that year’s dates.
3. Choose **Branch** or all authorized branches.
4. Enter the cut-off **Reference date**; example: 31/12/2026.
5. Click **Generate**.
6. Check title and period in the resulting document.
7. Use **Export (CSV)** or **Print** after review.


**Result :** The report uses validated entries selected by its filters. Keep the period and parameters with the export.

**If something goes wrong :** Missing amount: compare status, voucher date, branch, journal and account filters. A trial balance limited to one class need not balance overall. Balance sheet and income statement need accounting review before distribution.

## EQU-REPORT-resultat — Produce an income statement

**For :** Accountant

**Goal :** Produce a report with the same period, accounts and scope as your review.

**Before you start :** Entries to include are Validated. Opening balances are prepared and you can view reports; export requires the corresponding permission.

1. Open **Financial statements › Income statement**.
2. Choose **Fiscal year**; it fills that year’s dates.
3. Choose **Branch** or all authorized branches.
4. Enter the cut-off **Reference date**; example: 31/12/2026.
5. Click **Generate**.
6. Check title and period in the resulting document.
7. Use **Export (CSV)** or **Print** after review.


**Result :** The report uses validated entries selected by its filters. Keep the period and parameters with the export.

**If something goes wrong :** Missing amount: compare status, voucher date, branch, journal and account filters. A trial balance limited to one class need not balance overall. Balance sheet and income statement need accounting review before distribution.

# When needed

## EQU-04 — Reverse a validated entry

**For :** Accounting manager

**Goal :** Create a traceable reversing entry before an approved correction.

**Before you start :** The entry is Validated, is not a system entry and is eligible for reversal. You have the specific permission; the current date and journal can accept the inverse.

1. Open **Detail** on the entry to correct.
2. Check its number, date and amounts.
3. Click **Reverse**.
4. Read the confirmation: the inverse is created as a draft dated today in the same journal.
5. Confirm with **Reverse**.
6. Find the new entry and check its reference to the original.
7. Check reversed accounts/amounts and validate it with [EQU-02](#equ-02-attach-evidence-and-validate-an-entry) if approved.


**Result :** A reversing draft linked to the original exists. Creation alone does not include it in validated reports.

**If something goes wrong :** Missing action: check status, system-entry restrictions and permission. If today is outside an open period, ask the manager to resolve the correction date before making another entry.

## EQU-CLOSE — Close a fiscal year after review

**For :** Accounting manager

**Goal :** Run an approved year-end close with its carry-forward entries.

**Before you start :** Entries, imports and balances are reviewed. Closing/opening accounts and journals are configured. A checked backup exists. You can close the year.

1. Open **Configurations › Fiscal years**.
2. On the relevant year, open **Actions › Close the fiscal year**.
3. Read blocking issues and the proposed entry plan.
4. If blocked, click **Cancel**, correct the cause and reopen the check.
5. For an approved early close, tick the explicit early-closing confirmation.
6. Click **Close the fiscal year** once.
7. Check that the old year is Closed and review the following year.
8. Check the result and opening entries announced in the preview.


**Result :** The year is closed and planned carry-forwards are created. Subsequent profit appropriation remains a separate accounting job.

**If something goes wrong :** After a technical error, check system entries and both year states before retrying. Do not manually edit a system closing entry.

## EQU-SUBACCOUNT — Create a sub-account under an account

**For :** Authorized accountant

**Goal :** Add an approved detailed account without changing existing numbers.

**Before you start :** The parent account and new number are approved. You can create accounts.

1. Open **Configurations › Chart of accounts** and find the parent.
2. Open **Actions › Create a sub-account**.
3. Check **Account number** and enter the approved final number.
4. Enter **Title** and **Branch** if restricted.
5. Enter **Opening balance (+ debit, − credit)** only from an approved opening trial balance; otherwise leave zero.
6. Leave series creation off for this single account.
7. Click **Create**, then check the account and posting eligibility.


**Result :** The sub-account exists under the selected number. Its opening balance is not an additional opening entry.

**If something goes wrong :** Existing number: find the account before retrying. A non-final account may not permit posting under current settings.

## EQU-TEMPLATE-LINES — Define the lines of an entry template

**For :** Accounting manager

**Goal :** Prepare accounts and flows offered for recurring entry.

**Before you start :** The template exists. Its accounting scheme is approved and you can edit its lines.

1. Open **Configurations › Entry templates** and find the template.
2. Click **Template lines (flow)**.
3. Choose **Type de flux** and **Obligatoire** for the first line.
4. Enter **Comptes autorisés** as approved numbers/prefixes separated by commas.
5. Enter **Label**, any default **Amount**, and useful **Commentaire**.
6. Click **Add a line** to complete the debit/credit scheme.
7. Use Balance flow for the line intended to receive the template’s difference.
8. Click **Save**.


**Result :** Saved lines are offered for the next entry using the template; a controlled template can prevent adding/removing lines.

**If something goes wrong :** Do not use an excessively broad prefix to bypass allocation rules. Check the template on a draft before repeated use.

## EQU-TEMPLATE-USE — Enter a voucher using a template

**For :** Accountant

**Goal :** Reuse approved lines instead of rebuilding the entry.

**Before you start :** The template is active, lines configured and accounts open.

1. In **Configurations › Entry templates**, find the template.
2. Click **Enter with this template**.
3. Check the selected **Template** in the editor.
4. Choose **Branch**, **Journal**, **Date** and enter **Label**.
5. Check suggested accounts and enter supporting-document amounts on permitted lines.
6. Check balance and required evidence.
7. Click **Save draft**.
8. Use [EQU-02](#equ-02-attach-evidence-and-validate-an-entry) to attach evidence and validate.


**Result :** A draft retains its template reference and voucher-specific data.

**If something goes wrong :** Lines cannot be changed: the template may enforce controlled editing. Request a suitable template rather than broadening permissions or changing accounting rules.

## EQU-A01 — Reopen: Fiscal years

**For :** Authorized accountant

**Goal :** Apply the “Reopen” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Closed.

1. Open **Configurations › Fiscal years**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Reopen**.
6. In **Motif de la réouverture**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Reopen**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## EQU-A02 — Cancel the fiscal year: Fiscal years

**For :** Authorized accountant

**Goal :** Apply the “Cancel the fiscal year” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: In progress.

1. Open **Configurations › Fiscal years**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel the fiscal year**.
6. In **Reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Cancel the fiscal year**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## EQU-A03 — Set as current fiscal year: Fiscal years

**For :** Authorized accountant

**Goal :** Apply the “Set as current fiscal year” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action.

1. Open **Configurations › Fiscal years**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Set as current fiscal year**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## EQU-A04 — Close the account: Chart of accounts

**For :** Authorized accountant

**Goal :** Apply the “Close the account” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Open. Announced effect: No further entry can be posted to this account or its sub-accounts.

1. Open **Configurations › Chart of accounts**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Close the account**.
6. Read the confirmation, then confirm with **Close the account**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## EQU-A05 — Open the account: Chart of accounts

**For :** Authorized accountant

**Goal :** Apply the “Open the account” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Closed.

1. Open **Configurations › Chart of accounts**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Open the account**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## EQU-A06 — Close: Accounting journals

**For :** Authorized accountant

**Goal :** Apply the “Close” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Open. Announced effect: No further entry can be recorded in this journal.

1. Open **Configurations › Accounting journals**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Close**.
6. Read the confirmation, then confirm with **Close**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## EQU-A07 — Open: Accounting journals

**For :** Authorized accountant

**Goal :** Apply the “Open” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Closed.

1. Open **Configurations › Accounting journals**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Open**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## EQU-A08 — Deactivate: Entry templates

**For :** Authorized accountant

**Goal :** Apply the “Deactivate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Active.

1. Open **Configurations › Entry templates**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Deactivate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## EQU-A09 — Activate: Entry templates

**For :** Authorized accountant

**Goal :** Apply the “Activate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Inactive.

1. Open **Configurations › Entry templates**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Activate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## EQU-A10 — Invalidate: Operations

**For :** Authorized accountant

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Validated.

1. Open **Accounting entries › Operations**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. In **Invalidation reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Invalidate**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## EQU-A11 — Invalidate: Transactions

**For :** Authorized accountant

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Validated, Partielle.

1. Open **Accounting entries › Transactions**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. In **Reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Invalidate**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

# Prepare the required data

## EQU-S01 — Set up: Current fiscal year

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. The current fiscal year sets the default period for entries and statements.

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configurations › Settings** in the module.
2. Click the **Current fiscal year** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Current fiscal year** * | Select the existing record matching your source. |
| **Accounting currency** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## EQU-S02 — Set up: Numbering

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. %n = sequence number padded to the specified length; %Y = 4-digit year; %y %m %d %H %M %S = date and time. Example: 00377/2026. The last number applies to the current fiscal year.

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configurations › Settings** in the module.
2. Click the **Numbering** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Operation no. format** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Operation no. size** * | Enter the approved number. Minimum: 0. |
| **Last operation no.** | Enter the approved number. Minimum: 0. |
| **Transaction no. format** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Transaction no. size** * | Enter the approved number. Minimum: 0. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## EQU-S03 — Set up: Entry rules

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. The debit = credit balance is enforced by the database: it cannot be disabled.

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configurations › Settings** in the module.
2. Click the **Entry rules** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Post to final accounts only** | Switch on only when this rule applies; otherwise leave it off. |
| **Debit = credit balance required to validate** | System-enforced value; cannot be changed here. |
| **Allow a date outside an open fiscal year** | Switch on only when this rule applies; otherwise leave it off. |
| **Allow editing a validated entry** | Switch on only when this rule applies; otherwise leave it off. |
| **Automatically validate imported entries** | Switch on only when this rule applies; otherwise leave it off. |
| **Attachment required to validate** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## EQU-S04 — Set up: Closing

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. Accounts and journals used by the fiscal-year closing and opening balances.

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configurations › Settings** in the module.
2. Click the **Closing** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Result: profit** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Result: loss** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Retained earnings (credit)** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Retained earnings (debit)** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Opening-balance journal** * | Select the existing record matching your source. |
| **Closing journal** * | Select the existing record matching your source. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## EQU-S05 — Set up: Alerts

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. 

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configurations › Settings** in the module.
2. Click the **Alerts** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Treasury alert threshold (XAF)** * | Enter the approved number. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## EQU-R01 — Add: Fiscal years

**For :** Authorized accountant

**Goal :** Register a new Fiscal years record for your operations.

**Before you start :** Your profile can view and create Fiscal years. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configurations › Fiscal years**.
2. Search for the name or code to check that the record does not exist.
3. Click **New fiscal year**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Year** * | Enter the approved number. Minimum: 0. |
| **Start date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **End date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **Tax regime** * | Choose : Actual, Simplified. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## EQU-R02 — Add: Chart of accounts

**For :** Authorized accountant

**Goal :** Register a new Chart of accounts record for your operations.

**Before you start :** Your profile can view and create Chart of accounts. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configurations › Chart of accounts**.
2. Search for the name or code to check that the record does not exist.
3. Click **New account**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Account number** * | Use a unique code following your numbering scheme; search for a duplicate first. Digits only; the parent account must exist. |
| **Title** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Branch** | Select the existing record matching your source. |
| **Opening balance (+ debit, − credit)** * | Enter the approved number (XAF). Suggested value: 0. Opening balances only (first fiscal year). |
| **Description** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Create a series of sub-accounts** | Switch on only when this rule applies; otherwise leave it off. |
| **Number to create** | Enter the approved number. Minimum: 1. Shown when Create a series of sub-accounts = on. |
| **Start number** | Enter the approved number. Suggested value: 1. Minimum: 0. E.g. 4011 + 001 → 4011001, 4011002… Shown when Create a series of sub-accounts = on. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## EQU-R03 — Add: Accounting journals

**For :** Authorized accountant

**Goal :** Register a new Accounting journals record for your operations.

**Before you start :** Your profile can view and create Accounting journals. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configurations › Accounting journals**.
2. Search for the name or code to check that the record does not exist.
3. Click **New journal**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Branch** | Select the existing record matching your source. |
| **Posting** * | Choose : Manual, Automatic. Automatic: fed by imports from the other modules. |
| **Offsetting accounts** | Copy the value from the source document or approved setup sheet; do not invent missing data. Prefixes separated by commas (e.g. 5211). Empty = all. |
| **Voucher no. format** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Size** * | Enter the approved number. Suggested value: 4. Minimum: 0. |
| **Managers** | Select the existing records matching your source; multiple selections are allowed. No manager: journal open to all accountants. |
| **Last number** | Enter the approved number. Minimum: 0. Current fiscal year: next voucher no. = last + 1. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## EQU-R04 — Add: Entry templates

**For :** Authorized accountant

**Goal :** Register a new Entry templates record for your operations.

**Before you start :** Your profile can view and create Entry templates. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configurations › Entry templates**.
2. Search for the name or code to check that the record does not exist.
3. Click **New template**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Branch** | Select the existing record matching your source. |
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Print type** * | Choose : Free editing, Controlled editing. |
| **Group** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Default journal** | Select the existing record matching your source. |
| **Expected supporting documents (one per line)** | Copy the value from the source document or approved setup sheet; do not invent missing data. Set: an attachment is required to validate. |
| **Description** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Managers (authorised users)** | Select the existing records matching your source; multiple selections are allowed. No manager: template offered to everyone. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

# Solve common problems

### The documented button is missing
Check your active module, branch and record status. Read the task prerequisites. Give the administrator your username, record reference and button name; never give your password. An action reserved for another role is unavailable to your account.

### A field stays red or rejects a value
Read the message below it. Check the date format, digits, list selection and fields made required by another choice. Correct the value and save once. An already-used reference calls for finding the existing record.

### A list or report is empty
Clear search and filters, check branch and dates, then reload. For a report, apply its parameters with the generation button. An empty list does not mean records were deleted.

### An error appears after payment or validation
Record the reference and exact message. Review the detail, history and relevant journal before retrying. Concurrent writes can fail on a SQLite installation. An on-screen error does not prove no movement occurred: never repeat a payment without checking.

### A document does not print or a message does not arrive
Check preview/PDF, downloads and the print queue. For email or SMS, inspect status and error. “Queued” or “sent” alone does not certify actual delivery. Ask the recipient or service owner to check.

# Understand the terms

### Branch
A work site that limits visible data and operations. One company can have several branches.

### Profile and privilege
A profile groups permissions. A privilege permits a specific action. Module access does not automatically grant every permission within it.

### Draft, validation and closure
A draft prepares work. Validation applies the effects described by its task. Closing locks a period or session; it does not replace payment.

### History
The record’s action trail: author, date and operation. Also check the financial journal when money is involved.

### XAF
Central African CFA franc. Enter a number in monetary fields without adding “XAF” to the value.

### A payroll import batch stays Partial
Open its operations and record errors. A known case conflicts between PAIE journal prefixes (42, 43, 44, 66) and an operation from 6412 to 5711. Have mapping/journal corrections approved; do not pay employees a second time. Retry only affected operations after correction.

### A monthly import is missing from a weekly report
The import may be dated at month-end. Check operation accounting dates and report boundaries; an earlier cutoff excludes them.

### Financial year and closed period
The financial year is the reference accounting year. A closed period is locked for affected operations. Reopening requires the permission and checks in its procedure; do not change a date to bypass the lock.

### Reversal
A new inverse entry corrects a validated entry while preserving its trail. Review and separately validate the inverse draft.

### Journal, account and supporting document
A journal groups a category of entries. An account classifies their nature. A supporting document substantiates the operation. Journal/template rules can restrict permitted accounts.
