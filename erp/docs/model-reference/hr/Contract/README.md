# hr.Contract

An employee’s dated employment contract, organizational assignment, compensation and payment destination.

[Talencia / human resources](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `hr_contract`.
- Source: [Declaration](../../../../apps/hr/models.py#L552).
- Default ordering: `["person__last_name"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
| [created_by](created_by.md) | `ForeignKey` | The user recorded as the creator. BaseModel fills it from the current request context when available. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |
| [updated_by](updated_by.md) | `ForeignKey` | The most recently recorded modifying user; BaseModel takes it from the current request context when available. |
| [version](version.md) | `PositiveIntegerField` | The revision counter used to identify successive saved states. For BaseModel it increments on updates; that increment alone is not a compare-and-swap lock. |
| [is_deleted](is_deleted.md) | `BooleanField` | Logical-deletion marker. BaseModel.objects hides marked rows while all_objects retains them for history/synchronization; this is different from physically deleting a row. |
| [deleted_at](deleted_at.md) | `DateTimeField` | When logical deletion was recorded. It allows retained rows to be distinguished from currently usable data. |
| [pay_mode](pay_mode.md) | `CharField` | The payout method used for this HR record, such as cash, transfer, cheque or inclusion in salary. |
| [bank](bank.md) | `ForeignKey` | The configured payout bank account when this HR record uses bank/cheque/transfer treatment. |
| [cash](cash.md) | `ForeignKey` | The configured payout cash account when this HR record uses cash payment. |
| [person](person.md) | `ForeignKey` | The HR person/dossier associated with this contract, payslip or payment; it is separate from the login account. |
| [contract_type](contract_type.md) | `ForeignKey` | Links this hr.Contract record to its associated contract type (hr.ContractType). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [grade](grade.md) | `ForeignKey` | Links this hr.Contract record to its associated grade (hr.Grade). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [hired_on](hired_on.md) | `DateField` | The employee’s original hiring date used in seniority/employment context; it may precede the current contract start. |
| [start_date](start_date.md) | `DateField` | The beginning date of this record’s effective/event interval. Related end-date and business-state checks determine when it applies. |
| [trial_end_date](trial_end_date.md) | `DateField` | The employment contract’s trial/probation end date, used by contract checks and alerts. |
| [end_date](end_date.md) | `DateField` | The ending date of this record’s effective/event interval. Blank/null has the meaning defined by the owning workflow, rather than automatically meaning today. |
| [is_retired](is_retired.md) | `BooleanField` | Records the contract holder’s retired-worker classification for applicable payroll rules. |
| [leave_days_per_month](leave_days_per_month.md) | `DecimalField` | The configured/accruing leave entitlement in days per month for the company/contract. |
| [leave_allowance_pct](leave_allowance_pct.md) | `DecimalField` | The percentage used to value the employee’s leave allowance under the configured calculation method. |
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [department](department.md) | `ForeignKey` | Links this hr.Contract record to its associated department (hr.Department). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [position](position.md) | `ForeignKey` | Links this hr.Contract record to its associated position (hr.Position). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [schedule](schedule.md) | `ForeignKey` | Links this hr.Contract record to its associated work schedule (hr.WorkSchedule). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [pay_kind](pay_kind.md) | `CharField` | The remuneration basis (monthly/hourly/daily/weekly/task) determining how the salary amount is interpreted. |
| [category](category.md) | `ForeignKey` | Links this hr.Contract record to its associated salary category (hr.SalaryCategory). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [base_salary](base_salary.md) | `BigIntegerField` | The contractual base remuneration for the selected pay frequency, subject to salary-grid and payroll rules. |
| [monthly_hours](monthly_hours.md) | `DecimalField` | The monthly hours basis used with the selected salary frequency to compute hourly/daily equivalents. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [stop_reason](stop_reason.md) | `CharField` | The recorded reason the employment contract was ended. |
| [stopped_on](stopped_on.md) | `DateField` | The effective date on which the employment contract was stopped. |
| [suspend_reason](suspend_reason.md) | `TextField` | The reason retained when the employment contract is suspended. |
| [renewal_count](renewal_count.md) | `PositiveSmallIntegerField` | The number of renewals already applied to this employment contract. |
| [previous_contract](previous_contract.md) | `ForeignKey` | Links this hr.Contract record to its associated contract (hr.Contract). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [extra_deductions](extra_deductions.md) | `ManyToManyField` | The additional deduction configurations specifically assigned to this employment contract. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_hr_live_contract

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_hr_live_contract",
  "fields": [
    "company",
    "person"
  ],
  "definition": {
    "name": "uniq_hr_live_contract",
    "fields": [
      "company",
      "person"
    ],
    "condition": "(AND: ('is_deleted', False), (NOT (AND: ('status', 'STOPPED'))))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/hr/models.py#L591).
- [seniority()](../../../../apps/hr/models.py#L594).

## Computed properties (not stored fields)

### treasury

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/hr/models.py#L41)

```python
def treasury(self):
        return self.cash if self.pay_mode == "CASH" else self.bank if self.pay_mode in ("TRANSFER", "CHEQUE") else None
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [hr.Absence.contract](../Absence/contract.md)
- [hr.CareerMove.contract](../CareerMove/contract.md)
- [hr.Contract.previous_contract](previous_contract.md)
- [hr.ContractAllowance.contract](../ContractAllowance/contract.md)
- [hr.Contract_extra_deductions.contract](../Contract_extra_deductions/contract.md)
- [hr.LeaveRequest.contract](../LeaveRequest/contract.md)
- [hr.Mission.contract](../Mission/contract.md)
- [hr.Suspension.contract](../Suspension/contract.md)
- [hr.Training.contract](../Training/contract.md)
- [hr.Transfer.contract](../Transfer/contract.md)
- [payroll.Loan.contract](../../payroll/Loan/contract.md)
- [payroll.PayItemAssignment.contract](../../payroll/PayItemAssignment/contract.md)
- [payroll.Payslip.contract](../../payroll/Payslip/contract.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
