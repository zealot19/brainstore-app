# business.ContractEvent

A dated lifecycle event (for example suspension/restart/termination) for a recurring commercial contract.

[Mercantis / commerce and stock](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `business_contractevent`.
- Source: [Declaration](../../../../apps/business/models.py#L566).
- Default ordering: `["date", "created_at"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [contract](contract.md) | `ForeignKey` | The employment/subscription contract governing this record; the relationship target below distinguishes HR contracts from commercial document contracts. |
| [event](event.md) | `CharField` | The subscription contract lifecycle action recorded at this effective date. |
| [date](date.md) | `DateField` | The business/accounting date assigned to this operation; it can differ from the technical creation timestamp. |
| [reason](reason.md) | `CharField` | The recorded business reason for this decision, movement or adjustment. |
| [user](user.md) | `ForeignKey` | The user who recorded this subscription lifecycle decision. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |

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
