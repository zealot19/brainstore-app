# Schedule a payroll rule change

Version 1 — 19 December 2026

**Goal:** prepare a future formula/parameter change without rewriting the baseline or recalculating earlier payroll.

## Before you start

You need **Talencia → Regulations → Edit**, MFA, the approved business change and its effective dates. Use values approved by your finance/payroll authority. The examples below are synthetic test values, not legal tax rates.

The scheduler covers payroll **Regulations**: formula source, parameters and activation. Salary grids, brackets, base settings and commercial VAT fields keep their existing configuration workflows; this feature does not silently schedule every setting in the ERP.

## Schedule the change

1. Open **Talencia → Configuration → Regulations**.
2. Find the rule and choose **Actions → Schedule a version**.
3. Enter **Effective from**. It must be in the future.
4. Enter **Effective through**, or leave it blank for an open-ended change.
5. Change **Parameters** or **Formula**, and set **Rule active**. For example, an internal test rule `return p.flat;` can change from `flat=100` to `flat=200` without changing application code.
6. Enter **Scheduling reason** identifying the approved change.
7. Choose **Schedule**.
8. Check the new row under **Scheduled versions** and retain its version number.

**Result:** the baseline source/parameters remain unchanged. A new version and effective window are retained with their author, time and reason. A later change closes an earlier open-ended version on the preceding day and links it as its predecessor. Bounded overlapping windows are rejected.

The payroll period's actual **start date** selects the version. If periods start on the 25th, a January-labelled period beginning on 25 December uses the version valid on 25 December. There is no automatic mid-period prorating. A date between period starts first affects the next period whose start is within that window. A temporary window falls back to the baseline after its end unless another scheduled version applies.

Existing rule **Edit** edits metadata only. Use **Schedule a version** for formula, parameter and activation changes.

## Check the payroll result

1. Simulate an appropriate future payroll period through the normal payroll workflow.
2. Review its deductions and allowances before validation.
3. Compare the rule version and run snapshot with the approved change.

**Result:** new run snapshots retain the selected source, parameters, activation, version and effective dates. New payslip lines retain their selected rule version. Existing validated/closed payslips and older run snapshots are not rewritten by scheduling. A schedule does not certify the legal correctness of a formula or the rest of payroll configuration.

## Withdraw a future change

1. Return to **Schedule a version** for the same rule.
2. Find the future version under **Scheduled versions**.
3. Enter **Cancellation reason**.
4. Choose **Cancel scheduled version**.

**Result:** the version and cancellation evidence remain. Its predecessor reopens if this change had closed it. Cancel later versions first. A version that has already started, or is used by validated/closed payroll, cannot be cancelled through this action.

**If something goes wrong:** review the period boundaries for an overlap error. Review later scheduled rows before cancelling an earlier one. Invalid formulas and missing reasons are rejected before a version is saved. If audit is unavailable, configuration changes roll back.
