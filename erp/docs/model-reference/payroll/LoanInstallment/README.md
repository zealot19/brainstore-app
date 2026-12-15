# payroll.LoanInstallment

One scheduled payroll recovery of a loan and the payslip that retained it.

[Talencia / payroll](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `payroll_loaninstallment`.
- Source: [Declaration](../../../../apps/payroll/models.py#L70).
- Default ordering: `["seq"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [loan](loan.md) | `ForeignKey` | Links this payroll.LoanInstallment record to its associated loan (payroll.Loan). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [seq](seq.md) | `PositiveSmallIntegerField` | The installment’s ordinal position within the loan repayment schedule. |
| [period](period.md) | `CharField` | The payroll or billing period key associated with this record. For payroll it is a YYYY-MM string; model-specific overrides explain other period selectors. |
| [planned_amount](planned_amount.md) | `BigIntegerField` | The amount scheduled to be recovered by this loan installment. |
| [retained_amount](retained_amount.md) | `BigIntegerField` | The amount actually withheld for this loan installment, which may differ from its planned amount. |
| [payslip](payslip.md) | `ForeignKey` | Links this payroll.LoanInstallment record to its associated payslip (payroll.Payslip). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
