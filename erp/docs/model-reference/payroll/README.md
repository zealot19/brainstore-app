# Talencia / payroll

[All applications and models](../README.md)

| Model | Field pages | Purpose |
|---|---:|---|
| [payroll.DipeDeclaration](DipeDeclaration/README.md) | 10 | A stored monthly declaration-file result, generation inputs and totals; storage does not prove external filing. |
| [payroll.Loan](Loan/README.md) | 25 | An employee loan/advance/gift and its repayment terms, disbursement and recovered balance. |
| [payroll.LoanInstallment](LoanInstallment/README.md) | 9 | One scheduled payroll recovery of a loan and the payslip that retained it. |
| [payroll.PayItemAssignment](PayItemAssignment/README.md) | 14 | A manual earning assigned permanently or for a selected month to one contract. |
| [payroll.PayPeriod](PayPeriod/README.md) | 11 | A company payroll month and its open/closed lifecycle. |
| [payroll.PayRun](PayRun/README.md) | 13 | One payroll simulation run, including filters, frozen settings/configuration and warnings/errors. |
| [payroll.Payment](Payment/README.md) | 26 | An HR disbursement order linking its beneficiary/source/payslips to the shared treasury movement. |
| [payroll.Payment_payslips](Payment_payslips/README.md) | 3 | Django-generated membership table connecting the two ends of a many-to-many relationship owned by payroll.Payment. Each row represents one association, not a separate business transaction. |
| [payroll.Payslip](Payslip/README.md) | 33 | One contract’s monthly payroll result and grouping snapshot, with separate approval and settlement states. |
| [payroll.PayslipLine](PayslipLine/README.md) | 14 | An earning, deduction or employer-charge line preserving its source and rule revision. |

[Final chapter: intermodule communication](../99-intermodule-communication.md)
