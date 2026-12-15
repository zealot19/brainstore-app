# payroll.PayPeriod

A company payroll month and its open/closed lifecycle.

[Talencia / payroll](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `payroll_payperiod`.
- Source: [Declaration](../../../../apps/payroll/models.py#L86).
- Default ordering: `["-period"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [period](period.md) | `CharField` | The payroll or billing period key associated with this record. For payroll it is a YYYY-MM string; model-specific overrides explain other period selectors. |
| [year](year.md) | `PositiveSmallIntegerField` | The reference year used to select/group this exercise, period, numbering sequence or qualification. |
| [month](month.md) | `PositiveSmallIntegerField` | The numeric calendar month used with the year to identify a payroll period. |
| [start_date](start_date.md) | `DateField` | The beginning date of this record’s effective/event interval. Related end-date and business-state checks determine when it applies. |
| [end_date](end_date.md) | `DateField` | The ending date of this record’s effective/event interval. Blank/null has the meaning defined by the owning workflow, rather than automatically meaning today. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [closed_at](closed_at.md) | `DateTimeField` | When this period/session was closed by its workflow. |
| [closed_by](closed_by.md) | `ForeignKey` | The user recorded as closing this period/session. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

Unique-together groups: `[["company", "period"]]`.


## Declared model methods

- [__str__()](../../../../apps/payroll/models.py#L103).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [payroll.DipeDeclaration.period](../DipeDeclaration/period.md)
- [payroll.PayRun.period](../PayRun/period.md)
- [payroll.Payslip.period](../Payslip/period.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
