# payroll.Payslip

One contract’s monthly payroll result and grouping snapshot, with separate approval and settlement states.

[Talencia / payroll](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `payroll_payslip`.
- Source: [Declaration](../../../../apps/payroll/models.py#L128).
- Default ordering: `["person__last_name"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [period](period.md) | `ForeignKey` | The payroll period whose lifecycle controls this run/payslip/declaration. |
| [run](run.md) | `ForeignKey` | The simulation run that produced this payslip, including its frozen calculation inputs. |
| [contract](contract.md) | `ForeignKey` | The employment/subscription contract governing this record; the relationship target below distinguishes HR contracts from commercial document contracts. |
| [person](person.md) | `ForeignKey` | The HR person/dossier associated with this contract, payslip or payment; it is separate from the login account. |
| [position](position.md) | `ForeignKey` | Links this payroll.Payslip record to its associated position (hr.Position). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [department](department.md) | `ForeignKey` | Links this payroll.Payslip record to its associated department (hr.Department). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [grade](grade.md) | `ForeignKey` | Links this payroll.Payslip record to its associated grade (hr.Grade). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [contract_type](contract_type.md) | `ForeignKey` | Links this payroll.Payslip record to its associated contract type (hr.ContractType). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [category](category.md) | `ForeignKey` | Links this payroll.Payslip record to its associated salary category (hr.SalaryCategory). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [pay_mode](pay_mode.md) | `CharField` | The payout method used for this HR record, such as cash, transfer, cheque or inclusion in salary. |
| [treasury](treasury.md) | `ForeignKey` | The shared cash/bank/Mobile Money account used by this operation or payout. Its account kind, branch, managers and allowed uses are checked by the workflow. |
| [paid_days](paid_days.md) | `DecimalField` | The number of payable days used in this payslip’s salary/proration calculation. |
| [seniority_years](seniority_years.md) | `DecimalField` | The employment seniority used/snapshotted during payroll calculation. |
| [base_amount](base_amount.md) | `BigIntegerField` | The base salary amount calculated for this payslip, after the relevant period/proration logic. |
| [allowances_amount](allowances_amount.md) | `BigIntegerField` | The total calculated earning/benefit additions on the payslip. |
| [gross](gross.md) | `BigIntegerField` | The calculated gross payroll amount, distinct from commercial gross sales and from employee net pay. |
| [cnps_base](cnps_base.md) | `BigIntegerField` | The social-security contribution base captured on the payslip after configured base/cap calculation. |
| [taxable_base](taxable_base.md) | `BigIntegerField` | The income-taxable salary base captured on the payslip. |
| [irpp](irpp.md) | `BigIntegerField` | The income-tax withholding result captured by payroll calculation; the model does not establish the legally applicable formula. |
| [employee_deductions](employee_deductions.md) | `BigIntegerField` | The total amounts deducted from the employee’s gross remuneration. |
| [employer_charges](employer_charges.md) | `BigIntegerField` | The employer-side contribution/charge total, separate from employee deductions. |
| [net](net.md) | `BigIntegerField` | The employee’s calculated net payable amount after employee-side deductions. |
| [employer_cost](employer_cost.md) | `BigIntegerField` | The employer’s calculated total payroll cost including employer-side charges. |
| [bases](bases.md) | `JSONField` | The named salary-calculation bases captured for this payslip (for example configured tax/social bases), allowing reports/rules to read the same simulation result. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [settlement_status](settlement_status.md) | `CharField` | The payslip payment state, separate from its simulated/validated/closed payroll approval state. |
| [validated_at](validated_at.md) | `DateTimeField` | When this record was approved/validated by its business workflow. |
| [validated_by](validated_by.md) | `ForeignKey` | The user recorded as approving/validating the transaction. |
| [computed_at](computed_at.md) | `DateTimeField` | When this payslip calculation result was produced. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

Unique-together groups: `[["period", "contract"]]`.


Additional model indexes:

```json
[
  {
    "name": "payroll_pay_period__f539cf_idx",
    "fields": [
      "period",
      "status"
    ]
  }
]
```

## Declared model methods

- [__str__()](../../../../apps/payroll/models.py#L173).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [payroll.LoanInstallment.payslip](../LoanInstallment/payslip.md)
- [payroll.Payment.payslips](../Payment/payslips.md)
- [payroll.Payment_payslips.payslip](../Payment_payslips/payslip.md)
- [payroll.PayslipLine.payslip](../PayslipLine/payslip.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
