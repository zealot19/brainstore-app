---
titre: Talencia · Manage employees and payroll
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

## TAL-02 — Find an employee’s record

**For :** HR officer

**Goal :** Review identity, contract and events before making an HR decision.

**Before you start :** You can view Personnel and the employee dossier within your scope. Have the name or employee number ready.

1. Open **HR management › Staff**.
2. Enter NANA or the employee number in **Search**.
3. Press **Entry**.
4. Open the **•••** menu on the correct row.
5. Click **Open the file**.
6. Check the name and employee number before reviewing the contract, family, attachments and history.


**Result :** The selected employee’s dossier is open. A missing result can be caused by a filter or branch scope.

**If something goes wrong :** Clear status filters and check your branch. If access remains denied, ask the administrator to check the profile and scope; do not create a second employee record.

## TAL-V01 — Review: Attestation de stage — Interns

**For :** Authorized HR or payroll officer

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **HR management › Interns**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Attestation de stage**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## TAL-V02 — Review: Imprimer l'ordre de mission — Missions

**For :** Authorized HR or payroll officer

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **HR management › Missions**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Imprimer l'ordre de mission**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## TAL-V03 — Review: Échéancier — Loans / Advances

**For :** Authorized HR or payroll officer

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Payroll management › Loans / Advances**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Échéancier**.
5. Check the document reference, name and dates before using its figures.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

# End of day or period

## TAL-05 — Assign a variable bonus to the correct month

**For :** Payroll officer

**Goal :** Add a one-off bonus without changing permanent salary. Example: XAF 15000 for December 2026.

**Before you start :** The contract exists and an approved bonus item is configured. The period is open. You can assign payroll items.

1. Open **Payroll management › Pay elements**.
2. Click **Monthly variables**.
3. In **Month**, choose December 2026.
4. Click **By staff member**.
5. In **Employee**, choose Aline NANA’s contract.
6. Find the approved bonus under **Available elements**.
7. Click its **Add** arrow to move it into **Assigned**.
8. In the assigned row, replace **Amount** with 15000.
9. Click **Save** above the assigned items.
10. Review the same month and employee to verify the bonus before [TAL-06](#tal-06-calculate-this-months-payslips).


**Result :** The bonus is available to December payroll simulation. Assigning it does not make a payment.

**If something goes wrong :** Closed period: do not assign the bonus to another month simply to bypass the block. Ask for an approved reopening. Do not enter a benefit twice if it is already permanent.

<figure class="task-illustration"><h3>TAL-05 — Visual aid</h3><div class="annotated"><img src="img/en/v2-payroll-items.png" alt="The Add arrow, outlined in red, moves the selected item to Assigned. Interface example; select your own employee and month."><span class="target-box" style="left:38.5%;top:32.8%;width:3.3%;height:4.8%"></span></div><figcaption>The Add arrow, outlined in red, moves the selected item to Assigned. Interface example; select your own employee and month.</figcaption></figure>

## TAL-06 — Calculate this month’s payslips

**For :** Payroll officer

**Goal :** Prepare simulated payslips for review without approving or paying them.

**Before you start :** Contracts, leave, absences, loans and monthly variables are entered. The period is open. You have simulation permission.

1. Open **Payroll management › Salaries**.
2. In **Period**, choose December 2026.
3. Click **Run the simulation**.
4. Choose the **Branch** to calculate; **All** includes your permitted scope.
5. Choose the **Contract type**, or **All** for all types.
6. Click **Run** once.
7. Wait to return to **Salaries**.
8. Open **View** if warnings are present.
9. Click **Payslip** for Aline NANA.
10. Check paid days, base salary, the XAF 15000 bonus, deductions and net pay.


**Result :** Calculated payslips show Simulated status. Previously Validated payslips are retained.

**If something goes wrong :** Missing employee: check branch, contract dates and selected type. If simulation fails or times out, check existing payslips and the latest run before repeating it.

## TAL-07 — Approve reviewed payslips

**For :** Payroll approver

**Goal :** Approve this month’s payslips so payment preparation can continue.

**Before you start :** [TAL-06](#tal-06-calculate-this-months-payslips) is complete and discrepancies are corrected. You can validate payslips. Keep approval and payment separate where that rule is enabled.

1. Open **Payroll management › Salaries**.
2. Choose the reviewed **Period**.
3. Choose **Simulated** status to see payslips awaiting approval.
4. Open each **Payslip** that still needs review.
5. Select the rows to approve.
6. Click **Validate**.
7. Read the payslip count in the confirmation; cancel if the scope is wrong.
8. Confirm with **Validate**.
9. Verify **Validated** status on the selected rows.


**Result :** The selected payslips are approved and available to linked employees. Payment is still a separate step.

**If something goes wrong :** Without a selection, the action can affect all eligible payslips in the period. If Validate is unavailable, ask for a profile check instead of using the payer’s account.

## TAL-09 — Print one employee’s payslip

**For :** Payroll officer

**Goal :** Print a reviewed employee payslip without printing the entire ERP page.

**Before you start :** The payslip exists for the correct month and you can view/print it.

1. Open **Payroll management › Salaries**.
2. Choose the required **Period**.
3. Search for the employee’s name or number.
4. Click **Payslip** on that row.
5. Check the employee and period in the payslip.
6. Click **Print** within the payslip.
7. Choose the printer or PDF destination offered by your workstation.
8. Check the output before giving it to the employee.


**Result :** The document matches the selected employee and month. Printing neither validates nor pays the payslip.

**If something goes wrong :** If nothing prints, check the print queue and PDF before retrying. Do not use the Salaries page’s general browser print command.

## TAL-10 — Print a branch’s payslips

**For :** Payroll officer

**Goal :** Prepare a batch of payslips for one month and scope.

**Before you start :** The payslips have been reviewed and your print permission covers the employees concerned.

1. Open **Payroll management › Salaries**.
2. Select the **Period**.
3. Choose the batch’s **Branch**.
4. Click **Print the payslips**.
5. Check the month and names in the preview.
6. Use **Print** in that preview.
7. File the PDF or pages according to the company’s distribution procedure.


**Result :** A document batch is produced for the requested period and branch.

**If something goes wrong :** This button uses period and branch. Selected checkboxes do not guarantee the batch is limited to those rows. Always check names in the preview.

## TAL-11 — Prepare payroll payment orders

**For :** Payroll accountant

**Goal :** Turn validated unpaid payslips into payment drafts that finance can review.

**Before you start :** [TAL-07](#tal-07-approve-reviewed-payslips) is complete. Beneficiaries, agencies and treasury accounts are configured. You can generate payments.

1. Open **Payroll management › Payments**.
2. Click **Generate from payroll**.
3. In **Pay month**, choose December 2026.
4. Click **Generate**.
5. Find the new monthly drafts in Payments.
6. Open each draft and check beneficiary, method, treasury and amount.
7. Open **Bulletins réglés** to check the payslips linked to a salary payment.
8. Give the payer the references of the reviewed drafts.


**Result :** Drafts group net salaries by account/method and payee agencies where configured. They are not yet validated payments.

**If something goes wrong :** If an amount is missing, check Validated unpaid payslips, period and payee agencies. Search for an existing generated draft before replacing it with a manual payment.

## TAL-12 — Validate a salary payment

**For :** Finance officer

**Goal :** Record an approved payment and its treasury movement.

**Before you start :** The [TAL-11](#tal-11-prepare-payroll-payment-orders) draft has been reviewed and the account has funds. You can validate Payments and comply with approver/payer separation.

1. Open **Payroll management › Payments**.
2. Search for the draft reference provided by the accountant.
3. Open its detail and check beneficiary, amount, date and treasury.
4. Review **Bulletins réglés** to check the linked employees.
5. Click **Validate**.
6. Read the confirmation, then click **Validate** once.
7. Check that the payment is Validated and has a voucher number.
8. Check Settled status on the affected payslips and inspect the treasury voucher.


**Result :** The validated payment is linked to payslips and the treasury outflow. Keep bank or physical-payment evidence separately.

**If something goes wrong :** Insufficient funds: arrange funding before continuing. Payer prohibited: use an authorized account distinct from the approver. After a technical error, check the payment before trying again.

## TAL-13 — Close a reviewed payroll month

**For :** Payroll manager

**Goal :** Lock the month’s payslips and events after required checks.

**Before you start :** All period payslips are Validated. Loans, events and payments have been checked. You have close permission.

1. Open **Payroll management › Salaries**.
2. Select the month to close in **Period**.
3. Clear filters that could hide payslips.
4. Check that no payslips remain Simulated.
5. Click **Close the period**.
6. Read the confirmation about locking and loan deductions.
7. Confirm with **Close the period**.
8. Verify **Période clôturée** in the heading and Closed payslips.


**Result :** That month’s events and items become read-only. Loan closing treatments are applied; closing does not replace payment.

**If something goes wrong :** Unvalidated payslip: review it and follow [TAL-07](#tal-07-approve-reviewed-payslips). Do not move an absence or loan to another month to bypass locking.

## TAL-REPORT-presence — Prepare the monthly attendance sheet

**For :** HR officer

**Goal :** Prepare a reviewed HR or payroll report.

**Before you start :** You can access the report; exports and DIPE files need their own permissions. Review HR, CNPS and payroll data first.

1. Open **Reports › Attendance sheet**.
2. Choose **Month**, **Year**, then **Contract type**, **Branch**, **Position**, **Service** and **Display** (by day or week).
3. Click **Refresh**.
4. Check period, included employees and totals before sharing.
5. Click **Export (CSV)** or **Print** to keep the reviewed version.


**Result :** The report reflects displayed filters. Generating a DIPE file does not transmit it to an authority or certify acceptance.

**If something goes wrong :** Missing employee or incorrect total: check filters, contract, employee number, payroll data and payslip state. Correct the source through its permitted process, then refresh; do not edit only the CSV to hide a discrepancy.

## TAL-REPORT-paie — Review the payroll summary

**For :** HR officer

**Goal :** Prepare a reviewed HR or payroll report.

**Before you start :** You can access the report; exports and DIPE files need their own permissions. Review HR, CNPS and payroll data first.

1. Open **Reports › Pay slip**.
2. Choose **Month**, **Year**, **Branch**, **Position**, **Grade**, **Mode**, **Grouping** and **Status**. Do not confuse simulated and validated payroll.
3. Click **Refresh**.
4. Check period, included employees and totals before sharing.
5. Click **Export (CSV)** or **Print** to keep the reviewed version.


**Result :** The report reflects displayed filters. Generating a DIPE file does not transmit it to an authority or certify acceptance.

**If something goes wrong :** Missing employee or incorrect total: check filters, contract, employee number, payroll data and payslip state. Correct the source through its permitted process, then refresh; do not edit only the CSV to hide a discrepancy.

## TAL-REPORT-depenses — Review period HR expenses

**For :** HR officer

**Goal :** Prepare a reviewed HR or payroll report.

**Before you start :** You can access the report; exports and DIPE files need their own permissions. Review HR, CNPS and payroll data first.

1. Open **Reports › Expense sheet**.
2. Enter **From** and **To**, then choose **Type**, **Mode**, **Treasury** and **Status**.
3. Click **Refresh**.
4. Check period, included employees and totals before sharing.
5. Click **Export (CSV)** or **Print** to keep the reviewed version.


**Result :** The report reflects displayed filters. Generating a DIPE file does not transmit it to an authority or certify acceptance.

**If something goes wrong :** Missing employee or incorrect total: check filters, contract, employee number, payroll data and payslip state. Correct the source through its permitted process, then refresh; do not edit only the CSV to hide a discrepancy.

## TAL-REPORT-personnel — Produce an employee list

**For :** HR officer

**Goal :** Prepare a reviewed HR or payroll report.

**Before you start :** You can access the report; exports and DIPE files need their own permissions. Review HR, CNPS and payroll data first.

1. Open **Reports › Staff list**.
2. Choose **List**, **Sex** and **Marital status**, or leave filters on all for the unrestricted list.
3. Click **Refresh**.
4. Check period, included employees and totals before sharing.
5. Click **Export (CSV)** or **Print** to keep the reviewed version.


**Result :** The report reflects displayed filters. Generating a DIPE file does not transmit it to an authority or certify acceptance.

**If something goes wrong :** Missing employee or incorrect total: check filters, contract, employee number, payroll data and payslip state. Correct the source through its permitted process, then refresh; do not edit only the CSV to hide a discrepancy.

## TAL-REPORT-dipe — Prepare the monthly declaration file

**For :** HR officer

**Goal :** Prepare a reviewed HR or payroll report.

**Before you start :** You can access the report; exports and DIPE files need their own permissions. Review HR, CNPS and payroll data first.

1. Open **Reports › E-filing**.
2. Choose **Month**, **Year** and **Scheme**. Enter approved **Registration code**, **DIPE number**, **Key 1**, **NIU**, **Employer number**, **Key 2** and **Days**. Suggested values do not prove validity.
3. Click **Refresh**.
4. Check period, included employees and totals before sharing.
5. After review by the authorized officer, click **Generate the DIPE file**.
6. Save the text file and have its contents reviewed before transmission outside the app.


**Result :** The report reflects displayed filters. Generating a DIPE file does not transmit it to an authority or certify acceptance.

**If something goes wrong :** Missing employee or incorrect total: check filters, contract, employee number, payroll data and payslip state. Correct the source through its permitted process, then refresh; do not edit only the CSV to hide a discrepancy.

# When needed

## TAL-01 — Add a new employee

**For :** HR officer

**Goal :** Create the employee record needed before entering a contract. Example: Aline NANA joins the Douala office.

**Before you start :** You have create permission for Personnel. Have identity details, birth date and a phone number ready. Check that the person does not already exist.

1. In Talencia, open **HR management › Staff**.
2. Search for **NANA** to avoid a duplicate.
3. Click **New employee**.
4. In **Presentation**, leave **Employee no.** blank to use automatic numbering.
5. Enter **Name**: NANA and **First name**: Aline.
6. Choose **Country of birth**, then enter **Date of birth**, **Sex**, **Marital status** and **Number of children** from the supporting records.
7. Click **Next** to open **Identification**.
8. Enter the available identity-document and CNPS numbers; leave unknown optional information blank.
9. Click **Next** to open **Contacts**.
10. Enter **Phone 1**: 699000001. Add the real work email; it helps match the employee to a login account.
11. Click **Next** to open **Others**.
12. Add the emergency contact if known.
13. Click **Create**, then search for NANA in the list.


**Result :** The record appears with an employee number. Keep it and use [TAL-04](#tal-04-register-an-employees-employment-contract) to create the contract. A person record alone does not generate a payslip.

**If something goes wrong :** “This field is required”: return to the indicated step and complete the highlighted field. A phone number needs 8 to 15 digits. If the employee number already exists, find the existing record before trying again.

## TAL-03 — Update an employee’s identity and contact details

**For :** HR officer

**Goal :** Add a new identity document or correct contact details without creating another person.

**Before you start :** You can edit Personnel. Verify the new information with the employee first.

1. Find the employee using [TAL-02](#tal-02-find-an-employees-record).
2. Return to the **Staff** list.
3. Click the row’s **Edit** pencil.
4. Click **Next** to open **Identification**.
5. Enter **ID card / Residence permit** and its **Issued on** and **Expires on** dates.
6. Update confirmed CNPS details if they have changed.
7. Click **Next** to open **Contacts**.
8. Correct the relevant phone, email or bank-account details.
9. Go to the last step, then click **Save**.
10. Reopen the dossier to verify the saved value.


**Result :** The employee keeps the same employee number and history with updated details.

**If something goes wrong :** A stale form can cause a version conflict. Close it, reload the list and compare values before reapplying your correction.

## TAL-04 — Register an employee’s employment contract

**For :** HR officer

**Goal :** Make an employee eligible for payroll during the contract dates.

**Before you start :** The [TAL-01](#tal-01-add-a-new-employee) person record exists. The branch, department, position, contract type, pay and payment method have been approved. You can create a contract.

1. Open **HR management › Employed staff**.
2. Click **New contract**.
3. Choose Aline NANA in **Staff**.
4. Choose the approved **Contract type**.
5. Enter **Hire date** and **Contract start**: 15/12/2026 in this example.
6. For a temporary contract, enter **End of contract**; do not leave it blank.
7. Check **Leave entitl. (d/month)** and **Leave allowance (%)** against the company’s approved rules.
8. Click **Next** to open **Filing**.
9. Choose **Branch**, **Department**, **Position** and the applicable **Timetable**.
10. Click **Next** to open **Pay**.
11. Choose **Pay** and **Category**; enter the approved **Base salary**, for example XAF 180000.
12. Choose **Payment method**, then a **Bank** for transfer or a **Cash desk** for cash.
13. Click **Next** to open **Benefits**.
14. Use **Add a benefit** for each approved permanent benefit and enter its monthly amount.
15. Click **Create**, then check the dates and status in the contract detail.


**Result :** The contract appears in Employed personnel. Payroll simulation can include it during an active month; no salary has been paid yet.

**If something goes wrong :** A missing bank or cash desk blocks that payment method. Correct the selected account. If an incompatible contract exists, check its dates and termination before creating a duplicate.

## TAL-08 — Correct a payslip before payment

**For :** Payroll officer

**Goal :** Correct source data and recalculate the affected payslip.

**Before you start :** Identify the employee, month and error. A paid payslip or closed period needs management review before correction.

1. Open **Payroll management › Salaries** for the affected month.
2. Find the employee and check **Payment**.
3. If the payslip is Validated but unpaid, select only that row.
4. Click **Invalidate**, then confirm the employee and month.
5. Correct the source: contract, absence or variable item.
6. Return to the same **Salaries** month.
7. On the Simulated row, click **Recalculate**.
8. Open **Payslip** and check the corrected lines against the original error.
9. Have the payslip approved again using [TAL-07](#tal-07-approve-reviewed-payslips).


**Result :** The corrected payslip is recalculated and approved again. No duplicate payslip or payment is created.

**If something goes wrong :** Invalidation refused: check whether the payslip is paid or the period closed. Give HR/finance the references; do not delete a payment to bypass the control.

## TAL-14 — Reopen a payroll month for an approved correction

**For :** Payroll manager

**Goal :** Undo an approved closing before correcting that month’s data.

**Before you start :** Reopening is approved. No payslip in the month may already be settled. You can cancel closing.

1. Open **Payroll management › Salaries** and select the Closed period.
2. Check payslip settlement statuses.
3. Click **Annuler la clôture**.
4. Read the effects on loan deductions.
5. Confirm with **Annuler la clôture**.
6. Verify that payslips are Validated again before any [TAL-08](#tal-08-correct-a-payslip-before-payment) invalidation.


**Result :** Closing and its loan deductions are undone. Payslips are not automatically recalculated.

**If something goes wrong :** If payslips are already paid, reopening is refused. Refer the case to HR, finance and accounting; do not delete settlements to force reopening.

## TAL-STOP — End a departing employee’s contract

**For :** HR officer

**Goal :** Record the approved departure and prepare final payroll.

**Before you start :** Reason and date are approved. Effects on leave, benefits and loans have been reviewed. You can end the contract.

1. Open **HR management › Employed staff** and find the contract.
2. Open **Actions › Terminate the contract**.
3. Choose **Reason** and enter **Date d'arrêt**.
4. Read the effects on future promotions and final payroll.
5. Click **Terminate the contract**.
6. In the confirmation, click **Arrêter** after checking the person.
7. Open **Solde de tout compte** and review the estimate with the manager.
8. Then handle final payslip and payment using [TAL-06](#tal-06-calculate-this-months-payslips) through [TAL-12](#tal-12-validate-a-salary-payment).


**Result :** The contract is ended; the settlement preview is indicative. Final net pay appears on the final payslip, not merely in a gross estimate.

**If something goes wrong :** A closed period or dependency may block correction. Do not create a parallel contract to bypass termination.

## TAL-SLOTS — Enter a work schedule’s time slots

**For :** HR officer

**Goal :** Describe approved working time slots by day.

**Before you start :** The work schedule exists and you can edit time slots. Have the approved timetable ready.

1. Open **Configuration › Timetable**.
2. Open **Schedules** on the correct record.
3. For the day, enter **Plage 1** as 08h00-12h00.
4. Complete other slots for that day; leave non-working slots blank.
5. Use **Copier lundi sur la semaine (lun.–ven.)** only if all five days share the same slots.
6. Check other days and total hours.
7. Click **Save**.


**Result :** Slots are saved for that work schedule. Overnight slots are accepted, for example 21h00-05h00.

**If something goes wrong :** Correct invalid formats; do not replace a clock time with an hour count. Review contracts using the schedule before changing it.

## TAL-BRACKETS — Configure an approved scale’s brackets

**For :** HR officer

**Goal :** Enter boundaries and coefficients supplied by the business owner.

**Before you start :** The scale exists. Its calculation grid and expected test result are approved. You can edit scales.

1. Open **Configuration › Scales** and find the code.
2. Open **Range configuration**.
3. Enter the first bracket’s **Plage 1 (de)** and **Plage 2 (à)**.
4. Enter **Coefficient %** and **Indice** from the approved grid.
5. Click **Ajouter une tranche** for each following bracket.
6. Keep brackets continuous: next lower bound equals previous upper bound + 1. Leave the final upper bound blank for an unlimited bracket.
7. In **Tester avec un montant**, enter the check value and compare the expected result.
8. Click **Save** if the test matches.


**Result :** The grid is saved; business correctness depends on approval and testing, not simply saving.

**If something goes wrong :** Discontinuous brackets or different result: cancel and have the grid corrected. This procedure does not define applicable statutory rates.

## TAL-FORMULA — Test a formula before using it in payroll

**For :** HR officer

**Goal :** Compare a rule with an expected case without saving the test into payslips.

**Before you start :** The rule exists and you can test it. Have an approved reference case; do not invent a tax formula.

1. Open **Configuration › Regulations** and find the rule.
2. Click **Test the formula**.
3. Choose an **Contrat réel (facultatif)**, or keep **Saisie manuelle des variables**.
4. For manual entry, set displayed variables such as SALBASE or SALBRUT from your reference case.
5. Check **Settings** and **Source code**.
6. Click **Évaluer**.
7. Compare result and errors with the expected case, then click **Close**.


**Result :** The test runs without saving a new rule or changing payslips. A permanent change requires an approved save of the rule.

**If something goes wrong :** Correct and retest formula errors before payroll simulation. Do not validate salaries merely to see whether the calculation “looks right”.

## TAL-PROMOTE — Prepare and apply a promotion

**For :** HR officer

**Goal :** Update a contract through a dated, traceable decision.

**Before you start :** The contract is active. The decision, dates and new values are approved; you can create and apply this change.

1. In **HR management › Employed staff**, find the active contract.
2. Open **Actions › Promotion / reclassification**.
3. Check **Person** and choose **Type** from the signed decision.
4. Enter **Effective date** and complete the fields in the table below from the decision.
5. Click **Create**.
6. Find the record in **HR management › Promotions** and review its detail.
7. After approval, open **Actions › Validate and apply** and confirm.
8. Check the decision and contract data for its effective date before recalculating payroll.

### Entry table

| Field | Entry and check |
|---|---|
| **Person** * | Select the existing record matching your source. |
| **Type** * | Choose : Promotion, Demotion, Temporary work, Rotation, Reclassification. |
| **Effective date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **Timetable** | Select the existing record matching your source. |
| **Position** * | Select the existing record matching your source. |
| **Grade** | Select the existing record matching your source. |
| **Pay** * | Choose : Monthly salary, Hourly wage, Daily wage, Weekly salary, Piece-rate pay. |
| **Category** | Select the existing record matching your source. |
| **New base salary** * | Enter the approved number (XAF). |
| **Monthly rate** * | Enter the approved number (h). Suggested value: 173.33. Minimum: 0. |
| **Comments** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The decision is saved and applied according to its date; a draft alone is insufficient. Check the contract and next simulation.

**If something goes wrong :** A future change may have no immediate effect on the current contract. Do not recalculate validated payroll without the approved correction process.

## TAL-TRANSFER — Prepare and apply a transfer

**For :** HR officer

**Goal :** Update a contract through a dated, traceable decision.

**Before you start :** The contract is active. The decision, dates and new values are approved; you can create and apply this change.

1. In **HR management › Employed staff**, find the active contract.
2. Open **Actions › Transfer / assignment**.
3. Check **Person** and choose **Type** from the signed decision.
4. Enter **Transfer date** and complete the fields in the table below from the decision.
5. Click **Create**.
6. Find the record in **HR management › Transfers** and review its detail.
7. After approval, open **Actions › Validate and apply** and confirm.
8. Check the decision and contract data for its effective date before recalculating payroll.

### Entry table

| Field | Entry and check |
|---|---|
| **Person** * | Select the existing record matching your source. |
| **Type** * | Choose : Transfer, Assignment, Secondment. |
| **Transfer date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **Timetable** | Select the existing record matching your source. |
| **Arrival branch** * | Select the existing record matching your source. |
| **Department** * | Select the existing record matching your source. |
| **Comments** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The decision is saved and applied according to its date; a draft alone is insufficient. Check the contract and next simulation.

**If something goes wrong :** A future change may have no immediate effect on the current contract. Do not recalculate validated payroll without the approved correction process.

## TAL-A01 — Deactivate: Staff

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Deactivate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Active. Announced effect: The employee will no longer appear in selection lists.

1. Open **HR management › Staff**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Deactivate**.
6. Read the confirmation, then confirm with **Deactivate**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A02 — Reactivate: Staff

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Reactivate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Inactive.

1. Open **HR management › Staff**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Reactivate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A03 — Suspend the contract: Employed staff

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Suspend the contract” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: In progress.

1. Open **HR management › Employed staff**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Suspend the contract**.
6. In **Suspension reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Suspend the contract**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A04 — Lift the suspension: Employed staff

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Lift the suspension” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Suspended.

1. Open **HR management › Employed staff**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Lift the suspension**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A05 — Cancel the suspension: Employed staff

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Cancel the suspension” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Terminated. Announced effect: The contract goes back to “In progress”.

1. Open **HR management › Employed staff**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel the suspension**.
6. Read the confirmation, then confirm with **Cancel the suspension**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A06 — Start: External staff

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Start” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Pending.

1. Open **HR management › External staff**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Start**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A07 — Finish: External staff

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Finish” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: In progress. Announced effect: The service will be closed.

1. Open **HR management › External staff**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Finish**.
6. Read the confirmation, then confirm with **Finish**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A08 — Invalidate: External staff

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: In progress, Finished.

1. Open **HR management › External staff**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A09 — Start the internship: Interns

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Start the internship” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Pending.

1. Open **HR management › Interns**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Start the internship**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A10 — End the internship: Interns

**For :** Authorized HR or payroll officer

**Goal :** Apply the “End the internship” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: In progress.

1. Open **HR management › Interns**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **End the internship**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A11 — Invalidate: Interns

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: In progress, Finished.

1. Open **HR management › Interns**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A12 — Validate: Leave

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Validate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Pending.

1. Open **HR management › Leave**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Validate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A13 — Rejeter: Leave

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Rejeter” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Pending.

1. Open **HR management › Leave**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Rejeter**.
6. In **Motif du rejet**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Rejeter**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A14 — Invalidate: Leave

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Validated, Rejected.

1. Open **HR management › Leave**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A15 — Mark the allowance paid: Leave

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Mark the allowance paid” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Validated. Announced effect: A “Leave allowance” payment will be created (or the LEAVE item added to the payslip).

1. Open **HR management › Leave**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Mark the allowance paid**.
6. Read the confirmation, then confirm with **Mark the allowance paid**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A16 — Validate: Absences

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Validate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Entry.

1. Open **HR management › Absences**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Validate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A17 — Invalidate: Absences

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Validated.

1. Open **HR management › Absences**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A18 — Lift the suspension: Suspensions

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Lift the suspension” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: In progress.

1. Open **HR management › Suspensions**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Lift the suspension**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A19 — Invalidate: Suspensions

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Lifted.

1. Open **HR management › Suspensions**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A20 — Invalidate: Promotions

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Applied.

1. Open **HR management › Promotions**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A21 — Cancel: Promotions

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Cancel” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Pending.

1. Open **HR management › Promotions**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A22 — Invalidate: Transfers

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Applied.

1. Open **HR management › Transfers**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A23 — Cancel: Transfers

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Cancel” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Pending.

1. Open **HR management › Transfers**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A24 — Validate: Missions

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Validate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Draft.

1. Open **HR management › Missions**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Validate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A25 — Invalidate: Missions

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Validated.

1. Open **HR management › Missions**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A26 — Pay the fees: Missions

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Pay the fees” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Validated. Announced effect: A “Mission expenses” payment will be generated (or the MISSION item added to the payslip).

1. Open **HR management › Missions**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Pay the fees**.
6. Read the confirmation, then confirm with **Pay the fees**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A27 — Cancel: Missions

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Cancel” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Draft.

1. Open **HR management › Missions**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A28 — Start: Training

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Start” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Scheduled.

1. Open **HR management › Training**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Start**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A29 — Validate the end: Training

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Validate the end” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: In progress. Announced effect: Any costs will create a “Training costs” payment as a draft.

1. Open **HR management › Training**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Validate the end**.
6. Read the confirmation, then confirm with **Validate the end**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A30 — Invalidate: Training

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: In progress, Finished.

1. Open **HR management › Training**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A31 — Cancel: Training

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Cancel” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Scheduled.

1. Open **HR management › Training**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A32 — Validate: Loans / Advances

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Validate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Pending. Announced effect: The loan will be disbursed and instalments deducted from the start month.

1. Open **Payroll management › Loans / Advances**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Validate**.
6. Read the confirmation, then confirm with **Validate**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A33 — Rejeter: Loans / Advances

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Rejeter” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Pending.

1. Open **Payroll management › Loans / Advances**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Rejeter**.
6. In **Reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Rejeter**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A34 — Invalidate: Loans / Advances

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Validated, Rejected.

1. Open **Payroll management › Loans / Advances**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A35 — Settle: Loans / Advances

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Settle” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Validated. Announced effect: The remaining amount will be considered repaid.

1. Open **Payroll management › Loans / Advances**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Settle**.
6. Read the confirmation, then confirm with **Settle**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A36 — Invalidate: Payments

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Validated.

1. Open **Payroll management › Payments**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. In **Motif (l'écriture de trésorerie est contre-passée)**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Invalidate**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TAL-A37 — Cancel: Payments

**For :** Authorized HR or payroll officer

**Goal :** Apply the “Cancel” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Draft.

1. Open **Payroll management › Payments**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

# Prepare the required data

## TAL-S01 — Set up: Employee registration

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. The employee number is generated when an employee is created if the mode is Automatic; {0000} is replaced by the number padded to the size.

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configuration › Settings** in the module.
2. Click the **Employee registration** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Assignment mode** * | Choose : Automatic, Manual. |
| **Number format** * | Copy the value from the source document or approved setup sheet; do not invent missing data. The {0000} block is replaced with the number. |
| **Number size** * | Enter the approved number. Minimum: 0. |
| **Last number assigned** * | Enter the approved number. Minimum: 0. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## TAL-S02 — Set up: Employer social security

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. 

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configuration › Settings** in the module.
2. Click the **Employer social security** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Employer CNPS no.** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Registration date** | Use the calendar for the source document date; example: 15/12/2026. |
| **Registration centre** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## TAL-S03 — Set up: Salary settings

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. Monthly CNPS ceiling applied to the SALCNPS base.

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configuration › Settings** in the module.
2. Click the **Salary settings** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **First day of the period** * | Enter the approved number. Minimum: 0. |
| **Contribution ceiling (XAF)** * | Enter the approved number. Minimum: 0. |
| **13th month** | Switch on only when this rule applies; otherwise leave it off. |
| **Automatic base salary (grid)** | Switch on only when this rule applies; otherwise leave it off. |
| **Use the salary grid** | Switch on only when this rule applies; otherwise leave it off. A salary below the category minimum blocks the operation. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## TAL-S04 — Set up: Overtime premium

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. 

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configuration › Settings** in the module.
2. Click the **Overtime premium** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Non-working days (%)** * | Enter the approved number. |
| **Sundays (%)** * | Enter the approved number. |
| **Night hours (%)** * | Enter the approved number. |
| **Night range** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## TAL-S05 — Set up: Annual leave

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. 

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configuration › Settings** in the module.
2. Click the **Annual leave** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Reference month** * | Choose : January, February, March, April, May, Jun, July, August, September, October, November, December. |
| **Leave entitlement (days / month)** * | Enter the approved number. |
| **Start of entitlement (months)** * | Enter the approved number. Minimum: 0. |
| **Allowance (%)** * | Enter the approved number. |
| **Allowance calculation** * | Choose : Average of the last 12 months (legal), Current salary. Average SALCONGE base from closed payslips; current salary is used when no history exists. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## TAL-S06 — Set up: Report settings

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. Events carried over to the attendance sheet.

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configuration › Settings** in the module.
2. Click the **Report settings** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Absences** | Switch on only when this rule applies; otherwise leave it off. |
| **Leave** | Switch on only when this rule applies; otherwise leave it off. |
| **Missions** | Switch on only when this rule applies; otherwise leave it off. |
| **Training** | Switch on only when this rule applies; otherwise leave it off. |
| **Non-working days** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## TAL-S07 — Set up: Notifications

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. Lead times before expiry from which an alert is raised.

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configuration › Settings** in the module.
2. Click the **Notifications** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **End of contract (days)** * | Enter the approved number. Minimum: 0. |
| **End of probation (days)** * | Enter the approved number. Minimum: 0. |
| **Anniversary (days)** * | Enter the approved number. Minimum: 0. |
| **Document expiry (days)** * | Enter the approved number. Minimum: 0. |
| **Leave start (days)** * | Enter the approved number. Minimum: 0. |
| **Retirement (months)** * | Enter the approved number. Minimum: 0. |
| **Step promotion (days)** * | Enter the approved number. Minimum: 0. |
| **Step promotion delay (years)** * | Enter the approved number. Minimum: 0. |
| **Retirement age (years)** * | Enter the approved number. Minimum: 0. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## TAL-S08 — Set up: Safeguards

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. Warnings and internal controls.

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configuration › Settings** in the module.
2. Click the **Safeguards** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Assignable portion (share of base salary)** * | Enter the approved number. |
| **Maximum internship duration (months)** * | Enter the approved number. Minimum: 0. |
| **Maximum suspension (days)** * | Enter the approved number. Minimum: 0. |
| **Payroll / payment segregation of duties** | Switch on only when this rule applies; otherwise leave it off. The person who validated a month's payslips cannot validate their payment. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## TAL-R01 — Add: Departments

**For :** Authorized HR or payroll officer

**Goal :** Register a new Departments record for your operations.

**Before you start :** Your profile can view and create Departments. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Departments**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Parent department** | Select the existing record matching your source. |
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Department name** * | Enter the description from the approved source or decision; it must distinguish this record from others. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R02 — Add: Positions

**For :** Authorized HR or payroll officer

**Goal :** Register a new Positions record for your operations.

**Before you start :** Your profile can view and create Positions. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Positions**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Category** | Select the existing record matching your source. |
| **Timetable** | Select the existing record matching your source. |
| **Usual department** | Select the existing record matching your source. |
| **Tasks** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R03 — Add: Treasury

**For :** Authorized HR or payroll officer

**Goal :** Register a new Treasury record for your operations.

**Before you start :** Your profile can view and create Treasury. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Treasury**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Type** * | Choose : Bank, Cash desk. |
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Description** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Account number / RIB** | Copy the value from the source document or approved setup sheet; do not invent missing data. Shown when Type = Bank. |
| **Ledger account (OHADA)** * | Enter the approved ledger account; cash accounts use class 57, bank accounts class 52. Class 52 (banks) or 57 (cash desks). |
| **Branch** | Select the existing record matching your source. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R04 — Add: Grades

**For :** Authorized HR or payroll officer

**Goal :** Register a new Grades record for your operations.

**Before you start :** Your profile can view and create Grades. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Grades**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Order** * | Enter the approved number. Minimum: 0. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R05 — Add: Salary grid

**For :** Authorized HR or payroll officer

**Goal :** Register a new Salary grid record for your operations.

**Before you start :** Your profile can view and create Salary grid. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Salary grid**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Category** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Minimum salary** * | Enter the approved number (XAF). |
| **Agreement** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Display order** * | Enter the approved number. Suggested value: 0. Minimum: 0. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R06 — Add: Partners

**For :** Authorized HR or payroll officer

**Goal :** Register a new Partners record for your operations.

**Before you start :** Your profile can view and create Partners. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Partners**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Bank domiciliation** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Account no.** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Payment method** * | Choose : Cash payment, Bank transfer, Bank cheque. |
| **Bank** | Select the existing record matching your source. Shown when Payment method = Bank transfer/Bank cheque. |
| **Cash desk** | Select the existing record matching your source. Shown when Payment method = Cash payment. |
| **Partner account** | Enter the approved ledger account; cash accounts use class 57, bank accounts class 52. |
| **Address** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R07 — Add: Contract types

**For :** Authorized HR or payroll officer

**Goal :** Register a new Contract types record for your operations.

**Before you start :** Your profile can view and create Contract types. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Contract types**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Type** * | Choose : Permanent, Temporary. |
| **Number of months** | Enter the approved number. Minimum: 0. Shown when Type = Temporary. |
| **Renewal** * | Choose : Not renewable, Once, Twice, Unlimited. |
| **Maximum cumulative duration (months)** | Enter the approved number. Minimum: 0. Shown when Type = Temporary. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R08 — Add: Expense types

**For :** Authorized HR or payroll officer

**Goal :** Register a new Expense types record for your operations.

**Before you start :** Your profile can view and create Expense types. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Expense types**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Ledger account** * | Enter the approved ledger account; cash accounts use class 57, bank accounts class 52. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R09 — Add: Salary bases

**For :** Authorized HR or payroll officer

**Goal :** Register a new Salary bases record for your operations.

**Before you start :** Your profile can view and create Salary bases. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Salary bases**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Ceiling** | Enter the approved number (XAF). |
| **Salary benefits included** | Select the existing records matching your source; multiple selections are allowed. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R10 — Add: Salary benefits

**For :** Authorized HR or payroll officer

**Goal :** Register a new Salary benefits record for your operations.

**Before you start :** Your profile can view and create Salary benefits. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Salary benefits**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Benefit type** * | Choose : Base salary, Overtime hour, Bonus, Allowance, Exceptional element, Benefit in kind. |
| **Assignment** * | Choose : Manual, Automatic. |
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Salary base** * | Choose : Month, Week, Day, Time, Task. |
| **Permanent** | Switch on only when this rule applies; otherwise leave it off. |
| **Variable** | Switch on only when this rule applies; otherwise leave it off. |
| **Prorata temporis** | Switch on only when this rule applies; otherwise leave it off. Reduced pro rata to the days paid. |
| **Taxable** | Switch on only when this rule applies; otherwise leave it off. |
| **Regulation (formula)** | Select the existing record matching your source. Shown when Assignment = Automatic. |
| **Partner account** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Expense account 1** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Expense account 2** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Order on payslip** * | Enter the approved number. Suggested value: 50. Minimum: 0. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R11 — Add: Payroll deductions

**For :** Authorized HR or payroll officer

**Goal :** Register a new Payroll deductions record for your operations.

**Before you start :** Your profile can view and create Payroll deductions. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Payroll deductions**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Deduction type** * | Choose : Tax, Levy, Social contribution, Loans / advances. |
| **Assignment** * | Choose : Manual, Automatic. |
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Beneficiary** | Select the existing record matching your source. |
| **Calculation base** | Select the existing record matching your source. |
| **Calculated on the deduction** | Copy the value from the source document or approved setup sheet; do not invent missing data. E.g. CAC = 10% of IRPP: base = amount of the IRPP deduction. |
| **Calculation scale** | Select the existing record matching your source. |
| **Regulation** | Select the existing record matching your source. |
| **Employee rate** * | Enter the approved number (%). Suggested value: 0. Minimum: 0. |
| **Employer rate** * | Enter the approved number (%). Suggested value: 0. Minimum: 0. |
| **Settings** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Partner account** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Expense account 1** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Expense account 2** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Calculation order** * | Enter the approved number. Suggested value: 50. Minimum: 0. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R12 — Add: Leaves of absence

**For :** Authorized HR or payroll officer

**Goal :** Register a new Leaves of absence record for your operations.

**Before you start :** Your profile can view and create Leaves of absence. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Leaves of absence**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Number of days** * | Enter the approved number (j). Minimum: 0. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R13 — Add: Timetable

**For :** Authorized HR or payroll officer

**Goal :** Register a new Timetable record for your operations.

**Before you start :** Your profile can view and create Timetable. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Timetable**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Normal hours / week** * | Enter the approved number (h). Suggested value: 40. Minimum: 0. |
| **Night work** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R14 — Add: Scales

**For :** Authorized HR or payroll officer

**Goal :** Register a new Scales record for your operations.

**Before you start :** Your profile can view and create Scales. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Scales**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R15 — Add: Regulations

**For :** Authorized HR or payroll officer

**Goal :** Register a new Regulations record for your operations.

**Before you start :** Your profile can view and create Regulations. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Regulations**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |
| **Scale** | Select the existing record matching your source. |
| **Parameters (key=value;…)** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Source code** * | Copy the value from the source document or approved setup sheet; do not invent missing data. Variables: SALBASE, SALBRUT, SALIMP, SALCNPS, CNPS_SAL, ANCIENNETE, ENFANTS, JOURS_PAYES, MOIS, ANNEE, p., bareme(code, x), Math.min/max/floor/ceil/round. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R16 — Add: External staff

**For :** Authorized HR or payroll officer

**Goal :** Register a new External staff record for your operations.

**Before you start :** Your profile can view and create External staff. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **HR management › External staff**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step **Contract** using the entry table below.
5. Click **Next**.
6. Complete the fields in step **Mission** using the entry table below.
7. Click **Create** once.
8. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Person / team** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Status** * | Choose : Pending, In progress, Finished. |
| **Start date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **End date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **Pay** * | Choose : None, Periodic, Flat rate. |
| **Amount** * | Enter the approved number (XAF). Suggested value: 0. Shown when Pay = Periodic/Flat rate. |
| **Payment method** * | Choose : Cash payment, Bank transfer, Bank cheque. |
| **Bank** | Select the existing record matching your source. Shown when Payment method = Bank transfer/Bank cheque. |
| **Cash desk** | Select the existing record matching your source. Shown when Payment method = Cash payment. |
| **Type** * | Choose : Temporary worker, Consultant, Subcontractor, Loaned staff, Seconded staff. |
| **Qualification** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Branch** | Select the existing record matching your source. |
| **Company** | Select the existing record matching your source. |
| **Phone** | Enter 8 to 15 digits; example: 699000001. |
| **E-mail** | Enter the work address used; example: aline.nana@amour-mezam.example. |
| **Address** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Tasks** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R17 — Add: Interns

**For :** Authorized HR or payroll officer

**Goal :** Register a new Interns record for your operations.

**Before you start :** Your profile can view and create Interns. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **HR management › Interns**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step **Agreement** using the entry table below.
5. Click **Next**.
6. Complete the fields in step **Academic** using the entry table below.
7. Click **Create** once.
8. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Full name** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Status** * | Choose : Pending, In progress, Finished. |
| **Start date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **End date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **Stipend** * | Choose : None, Periodic, Flat rate. |
| **Amount** * | Enter the approved number (XAF). Suggested value: 0. Shown when Stipend = Periodic/Flat rate. |
| **Payment method** * | Choose : Cash payment, Bank transfer, Bank cheque. |
| **Bank** | Select the existing record matching your source. Shown when Payment method = Bank transfer/Bank cheque. |
| **Cash desk** | Select the existing record matching your source. Shown when Payment method = Cash payment. |
| **School** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Diploma in progress** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Field of study** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Speciality** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Level** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Internship topic** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Branch** | Select the existing record matching your source. |
| **Supervisor** | Select the existing record matching your source. |
| **Comments** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R18 — Add: Leave

**For :** Authorized HR or payroll officer

**Goal :** Register a new Leave record for your operations.

**Before you start :** Your profile can view and create Leave. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **HR management › Leave**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Person** * | Select the existing record matching your source. |
| **Leave type** * | Choose : Annual leave, Maternity leave, Sick leave, Accident leave, Training leave, Unpaid leave. |
| **Start date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **End date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **No. of days** | Enter the approved number. Suggested value: 0. Minimum: 0. Calculated (working days), editable. |
| **Allowance** | Enter the approved number (XAF). Suggested value: 0. Calculated, editable. |
| **Payment method** * | Choose : Cash payment, Bank transfer, Bank cheque, Salary element. |
| **Bank** | Select the existing record matching your source. Shown when Payment method = Bank transfer/Bank cheque. |
| **Cash desk** | Select the existing record matching your source. Shown when Payment method = Cash payment. |
| **Pay month** | Choose : June 2027, May 2027, April 2027, March 2027, February 2027, January 2027, December 2026, November 2026, October 2026, September 2026, August 2026, July 2026, June 2026, May 2026, April 2026, March 2026, February 2026, January 2026, December 2025. Shown when Payment method = Salary element. |
| **Comments** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R19 — Add: Absences

**For :** Authorized HR or payroll officer

**Goal :** Register a new Absences record for your operations.

**Before you start :** Your profile can view and create Absences. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **HR management › Absences**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Person** * | Select the existing record matching your source. |
| **Leave of absence** | Select the existing record matching your source. |
| **Start date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **End date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **No. of days** | Enter the approved number. Suggested value: 1. Minimum: 0. |
| **Charge to leave** | Switch on only when this rule applies; otherwise leave it off. |
| **Paid** | Switch on only when this rule applies; otherwise leave it off. |
| **Justified** | Switch on only when this rule applies; otherwise leave it off. |
| **Reason** | Copy the value from the source document or approved setup sheet; do not invent missing data. Taken from the permission label if empty. |
| **Comments** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R20 — Add: Suspensions

**For :** Authorized HR or payroll officer

**Goal :** Register a new Suspensions record for your operations.

**Before you start :** Your profile can view and create Suspensions. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **HR management › Suspensions**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Person** * | Select the existing record matching your source. |
| **Suspension date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **Pay month** * | Choose : June 2027, May 2027, April 2027, March 2027, February 2027, January 2027, December 2026, November 2026, October 2026, September 2026, August 2026, July 2026, June 2026, May 2026, April 2026, March 2026, February 2026, January 2026, December 2025. |
| **No. of days** * | Enter the approved number (j). Minimum: 0. |
| **Reason** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **More details** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R21 — Add: Non-working days

**For :** Authorized HR or payroll officer

**Goal :** Register a new Non-working days record for your operations.

**Before you start :** Your profile can view and create Non-working days. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **HR management › Non-working days**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Start date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **End date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **Reason** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Public holiday** | Switch on only when this rule applies; otherwise leave it off. |
| **Comments** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R22 — Add: Missions

**For :** Authorized HR or payroll officer

**Goal :** Register a new Missions record for your operations.

**Before you start :** Your profile can view and create Missions. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **HR management › Missions**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Person** * | Select the existing record matching your source. |
| **Sequence no.** | Copy the value from the source document or approved setup sheet; do not invent missing data. Auto if empty. |
| **Start date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **End date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **Mission expenses** * | Enter the approved number (XAF). Suggested value: 0. |
| **Payment method** * | Choose : Cash payment, Bank transfer, Bank cheque, Salary element. |
| **Bank** | Select the existing record matching your source. Shown when Payment method = Bank transfer/Bank cheque. |
| **Cash desk** | Select the existing record matching your source. Shown when Payment method = Cash payment. |
| **Pay month** | Choose : June 2027, May 2027, April 2027, March 2027, February 2027, January 2027, December 2026, November 2026, October 2026, September 2026, August 2026, July 2026, June 2026, May 2026, April 2026, March 2026, February 2026, January 2026, December 2025. Shown when Payment method = Salary element. |
| **Transport mode** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Mission location** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Reason** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Comments** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R23 — Add: Training

**For :** Authorized HR or payroll officer

**Goal :** Register a new Training record for your operations.

**Before you start :** Your profile can view and create Training. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **HR management › Training**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Person** * | Select the existing record matching your source. |
| **Type** * | Choose : Internal training, External training. |
| **Start date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **End date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **Training costs** * | Enter the approved number (XAF). Suggested value: 0. |
| **Training title** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Trainer** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Contact** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Certificate** | Switch on only when this rule applies; otherwise leave it off. |
| **Training venue** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Comments** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R24 — Add: Loans / Advances

**For :** Authorized HR or payroll officer

**Goal :** Register a new Loans / Advances record for your operations.

**Before you start :** Your profile can view and create Loans / Advances. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Payroll management › Loans / Advances**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Person** * | Select the existing record matching your source. |
| **Reason** * | Choose : Salary advance, Credit refund, Ration deduction, Rent deduction. |
| **To pay over** | Switch on only when this rule applies; otherwise leave it off. No = gift (no deduction). |
| **Loan date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **Loan amount** * | Enter the approved number (XAF). |
| **Interest (%)** * | Enter the approved number (%). Suggested value: 0. Minimum: 0. |
| **Advance** * | Enter the approved number. Suggested value: 0. Already refunded at departure. |
| **Payment method** * | Choose : Cash payment, Bank transfer, Bank cheque. |
| **Bank** | Select the existing record matching your source. Shown when Payment method = Bank transfer/Bank cheque. |
| **Cash desk** | Select the existing record matching your source. Shown when Payment method = Cash payment. |
| **No. of months** * | Choose : 1, 2, 3, 4, 5, 6, 8, 10, 12, 18, 24. |
| **Start month** * | Choose : December 2027, November 2027, October 2027, September 2027, August 2027, July 2027, June 2027, May 2027, April 2027, March 2027, February 2027, January 2027, December 2026, November 2026. |
| **Comments** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TAL-R25 — Add: Payments

**For :** Authorized HR or payroll officer

**Goal :** Register a new Payments record for your operations.

**Before you start :** Your profile can view and create Payments. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Payroll management › Payments**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Expense type** * | Select the existing record matching your source. |
| **Payment method** * | Choose : Cash payment, Bank transfer, Bank cheque. |
| **Treasury** * | Select the existing record matching your source. |
| **Beneficiary** * | Choose : Staff, Partner, Other. |
| **Staff** | Select the existing record matching your source. Shown when Beneficiary = Staff. |
| **Partner** | Select the existing record matching your source. Shown when Beneficiary = Partner. |
| **Beneficiary (label)** | Copy the value from the source document or approved setup sheet; do not invent missing data. Shown when Beneficiary = Other/GROUP. |
| **Voucher no.** | Copy the value from the source document or approved setup sheet; do not invent missing data. Auto on validation if empty. |
| **Payment date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **Amount** * | Enter the approved number (XAF). |
| **Comments** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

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

### The leave-day count is unexpected
The current calculation excludes Sundays and registered non-working days. Saturdays count. Review dates and the calendar before approval; do not alter dates merely to force a desired count.

### Simulated, validated, settled and closed
Simulated: calculation awaiting review. Validated: approved payslip. Settled: payment handled. Closed: month locked under closing controls. Printing a payslip does not pay it.

### Monthly variable and permanent benefit
A variable applies to the selected month. A permanent benefit belongs to the contract and recurs under its setup. Check month, employee and amount before recalculation.

### Final settlement
Assessment of entitlements and deductions at contract end. Calculating it does not prove final payment was executed or validated.
