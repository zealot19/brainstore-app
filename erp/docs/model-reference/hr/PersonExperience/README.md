# hr.PersonExperience

One past-employment entry in an employee dossier.

[Talencia / human resources](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `hr_personexperience`.
- Source: [Declaration](../../../../apps/hr/models.py#L487).
- Default ordering: `["-start_month"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [person](person.md) | `ForeignKey` | The HR person/dossier associated with this contract, payslip or payment; it is separate from the login account. |
| [employer](employer.md) | `CharField` | The previous employer named in a personnel experience entry. |
| [position](position.md) | `CharField` | The sequence/order of this child row within its parent, not an employee job position when stored as a number. |
| [start_month](start_month.md) | `DateField` | The YYYY-MM beginning of a previous employment experience. |
| [end_month](end_month.md) | `DateField` | The YYYY-MM end of a previous employment experience; it differs from the dossier’s current contract dates. |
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
