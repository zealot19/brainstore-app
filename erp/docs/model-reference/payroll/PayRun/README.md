# payroll.PayRun

One payroll simulation run, including filters, frozen settings/configuration and warnings/errors.

[Talencia / payroll](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `payroll_payrun`.
- Source: [Declaration](../../../../apps/payroll/models.py#L108).
- Default ordering: `["-started_at"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [period](period.md) | `ForeignKey` | The payroll period whose lifecycle controls this run/payslip/declaration. |
| [filters](filters.md) | `JSONField` | The branch/contract-type and other supported selection criteria for this simulation run; these determine which contracts are calculated. |
| [settings_snapshot](settings_snapshot.md) | `JSONField` | The company HR/payroll settings frozen for the run, preserving the policy inputs used at calculation time. |
| [config_snapshot](config_snapshot.md) | `JSONField` | The calculation configuration/rules/base/item snapshot frozen for the run so later configuration changes can be distinguished from historical calculations. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [payslips_created](payslips_created.md) | `PositiveIntegerField` | The number of payslips recorded as created by the simulation run. |
| [warnings](warnings.md) | `JSONField` | A list of non-fatal calculation/contract findings raised by the run. DONE does not mean this list is empty or that payroll has been approved. |
| [error](error.md) | `TextField` | The error text recorded by the last failed processing attempt; it is diagnostic state, not a successful business result. |
| [user](user.md) | `ForeignKey` | The user who initiated this payroll simulation run. |
| [started_at](started_at.md) | `DateTimeField` | When this processing run or operational journey actually began. |
| [finished_at](finished_at.md) | `DateTimeField` | When the processing attempt finished, whether successfully or unsuccessfully as indicated by status. |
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

- [payroll.Payslip.run](../Payslip/run.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
