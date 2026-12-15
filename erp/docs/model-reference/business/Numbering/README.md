# business.Numbering

A per-document-object manual/automatic/semi-automatic numbering format.

[Mercantis / commerce and stock](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `business_numbering`.
- Source: [Declaration](../../../../apps/business/models.py#L89).
- Default ordering: `["id"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [key](key.md) | `CharField` | A named configuration/preference/sequence identifier. The owning model’s unique constraint defines whether it is per user, company or object type. |
| [mode](mode.md) | `CharField` | The workflow mode selecting how the owning operation is processed. The exact stored codes and meanings are listed below. |
| [format](format.md) | `CharField` | The commercial object-number pattern. %n is the sequence number; supported date/branch placeholders are expanded by the numbering service. |
| [size](size.md) | `PositiveSmallIntegerField` | The zero-padded numeric digit width of this object’s commercial number, not a file-size value. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

Unique-together groups: `[["company", "key"]]`.


## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
