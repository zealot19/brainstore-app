# hr.PersonChild

One child/dependent record used in family and payroll context.

[Talencia / human resources](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `hr_personchild`.
- Source: [Declaration](../../../../apps/hr/models.py#L512).
- Default ordering: `["birth_date"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [person](person.md) | `ForeignKey` | The HR person/dossier associated with this contract, payslip or payment; it is separate from the login account. |
| [full_name](full_name.md) | `CharField` | The complete display name for this person/dependent. |
| [birth_date](birth_date.md) | `DateField` | The person’s date of birth used for identity and age-related context. |
| [sex](sex.md) | `CharField` | The stored sex category used in the personal dossier and applicable reports/calculation context. |
| [is_dependent](is_dependent.md) | `BooleanField` | Whether this child is considered a dependent in the employee family context. |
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
