# plateforme.MaintenanceRun

A record of a maintenance operation and the space/items it freed.

[Pilotis / modules and platform](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `plateforme_maintenancerun`.
- Source: [Declaration](../../../../apps/plateforme/models.py#L146).
- Default ordering: `["-at"]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [kind](kind.md) | `CharField` | The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below. |
| [freed_bytes](freed_bytes.md) | `BigIntegerField` | The number of storage bytes recorded as reclaimed by a maintenance run. |
| [items](items.md) | `PositiveIntegerField` | The structured summary/count of items handled by this maintenance run, with the exact shape determined by the maintenance kind. |
| [user](user.md) | `ForeignKey` | The user who requested/performed the maintenance operation. |
| [at](at.md) | `DateTimeField` | When this event, action or snapshot was recorded. |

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
