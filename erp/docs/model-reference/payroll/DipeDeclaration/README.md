# payroll.DipeDeclaration

A stored monthly declaration-file result, generation inputs and totals; storage does not prove external filing.

[Talencia / payroll](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `payroll_dipedeclaration`.
- Source: [Declaration](../../../../apps/payroll/models.py#L239).
- Default ordering: `["-generated_at"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [period](period.md) | `ForeignKey` | The payroll period whose lifecycle controls this run/payslip/declaration. |
| [params](params.md) | `JSONField` | The declaration-generation inputs (period/employer/registration and format parameters) retained with the produced file. |
| [line_count](line_count.md) | `PositiveIntegerField` | The number of generated declaration output lines. |
| [totals](totals.md) | `JSONField` | The aggregate declaration amounts/counts retained alongside the generated file for reconciliation. |
| [content](content.md) | `TextField` | The generated declaration text itself, retained for later download/review. Storing it does not submit it to an external authority. |
| [generated_by](generated_by.md) | `ForeignKey` | The user who generated the stored declaration output. |
| [generated_at](generated_at.md) | `DateTimeField` | When the declaration output was generated and stored. |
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
