# Talencia / human resources

[All applications and models](../README.md)

| Model | Field pages | Purpose |
|---|---:|---|
| [hr.Absence](Absence/README.md) | 20 | An employee absence and its justification, pay and leave-balance treatment. |
| [hr.Allowance](Allowance/README.md) | 25 | An earning/benefit item with attribution, proration/tax and ledger-mapping rules. |
| [hr.CareerMove](CareerMove/README.md) | 23 | A dated promotion/reclassification decision with new compensation/job values and a reversible previous-value snapshot. |
| [hr.Contract](Contract/README.md) | 37 | An employee’s dated employment contract, organizational assignment, compensation and payment destination. |
| [hr.ContractAllowance](ContractAllowance/README.md) | 5 | A permanent earning amount attached to a contract. |
| [hr.ContractType](ContractType/README.md) | 15 | A contract category with duration, renewal and maximum-term limits. |
| [hr.Contract_extra_deductions](Contract_extra_deductions/README.md) | 3 | Django-generated membership table connecting the two ends of a many-to-many relationship owned by hr.Contract. Each row represents one association, not a separate business transaction. |
| [hr.Deduction](Deduction/README.md) | 27 | An employee withholding and/or employer contribution, calculated from a base, dependent item, scale or formula. |
| [hr.Department](Department/README.md) | 12 | A company department/service and its optional parent in the organization tree. |
| [hr.ExpenseType](ExpenseType/README.md) | 12 | An HR payment category and its accounting mapping. |
| [hr.ExternalStaff](ExternalStaff/README.md) | 27 | A non-employee/external worker’s assignment, supplying organization and payment terms. |
| [hr.Grade](Grade/README.md) | 11 | A personnel grade/rank and its display/report order. |
| [hr.Holiday](Holiday/README.md) | 14 | A non-working date range excluded by relevant HR calendar calculations. |
| [hr.HrSettings](HrSettings/README.md) | 42 | Company HR/payroll calculation policy, numbering, CNPS metadata, overtime/leave rules and approval segregation. |
| [hr.HrSettingsVersion](HrSettingsVersion/README.md) | 6 | A saved version of HR settings used to trace configuration changes. |
| [hr.Internship](Internship/README.md) | 28 | An intern’s placement, tutor, dates and compensation/payment terms. |
| [hr.LeavePermission](LeavePermission/README.md) | 11 | A type of absence permission and its paid/leave-deduction defaults. |
| [hr.LeaveRequest](LeaveRequest/README.md) | 22 | A requested/approved employee leave period and any associated allowance payout details. |
| [hr.Mission](Mission/README.md) | 23 | A business trip/mission, destination and expense allowance/payment treatment. |
| [hr.Partner](Partner/README.md) | 18 | An HR organization receiving deductions (tax/social/mutual) or supplying external staff. |
| [hr.PayPeriodField](PayPeriodField/README.md) | 1 | Abstract YYYY-MM selection for an HR event paid through a particular payroll month. |
| [hr.PayTarget](PayTarget/README.md) | 3 | Abstract payout method and bank/cash account selection reused by HR contracts, beneficiaries and loans. |
| [hr.Person](Person/README.md) | 41 | The employee’s personal and administrative dossier, separate from employment contracts and login accounts. |
| [hr.PersonChild](PersonChild/README.md) | 7 | One child/dependent record used in family and payroll context. |
| [hr.PersonDocument](PersonDocument/README.md) | 10 | A file stored in an employee dossier, with category and expiry evidence. |
| [hr.PersonEducation](PersonEducation/README.md) | 6 | One education/diploma entry in an employee dossier. |
| [hr.PersonExperience](PersonExperience/README.md) | 7 | One past-employment entry in an employee dossier. |
| [hr.Position](Position/README.md) | 15 | A job position with organizational, schedule and salary-category defaults. |
| [hr.Rule](Rule/README.md) | 16 | A versioned restricted-language payroll calculation formula and its parameters. |
| [hr.RuleSchedule](RuleSchedule/README.md) | 14 | Effective-date overlay selecting an immutable scripted payroll rule version for the actual payroll period start, with reasoned future cancellation. |
| [hr.RuleVersion](RuleVersion/README.md) | 8 | A historical formula revision preserved for calculation traceability. |
| [hr.SalaryBase](SalaryBase/README.md) | 14 | A named, optionally capped sum of selected earnings used as a deduction/calculation base. |
| [hr.SalaryBase_allowances](SalaryBase_allowances/README.md) | 3 | Django-generated membership table connecting the two ends of a many-to-many relationship owned by hr.SalaryBase. Each row represents one association, not a separate business transaction. |
| [hr.SalaryCategory](SalaryCategory/README.md) | 13 | A pay-grid category and its approved minimum salary. |
| [hr.Scale](Scale/README.md) | 12 | A calculation scale containing ordered threshold/rate/index brackets. |
| [hr.Suspension](Suspension/README.md) | 16 | A disciplinary/unpaid suspension with dates/duration and target payroll month. |
| [hr.Training](Training/README.md) | 21 | An employee training event, organizer, fees, certificate and attendance/completion state. |
| [hr.Transfer](Transfer/README.md) | 19 | A dated branch/department reassignment with application state and previous assignment snapshot. |
| [hr.WorkSchedule](WorkSchedule/README.md) | 15 | A weekly work-hour pattern, including daily time slots and night-work classification. |

[Final chapter: intermodule communication](../99-intermodule-communication.md)
