# courier.ParcelHandover

One actual handover of some/all received pieces, including recipient identity and home-delivery fee.

[Transvia / baggage and parcels](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `courier_parcelhandover`.
- Source: [Declaration](../../../../apps/courier/models.py#L125).
- Default ordering: `["at"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [parcel](parcel.md) | `ForeignKey` | The shipment whose received-piece balance this particular handover reduces. |
| [quantity](quantity.md) | `PositiveSmallIntegerField` | The number of units/SMS/pieces recorded by this operation; the owning model defines the unit. |
| [recipient_name](recipient_name.md) | `CharField` | The parcel/handover recipient’s name preserved for release evidence. |
| [id_number](id_number.md) | `CharField` | The identity-document number recorded for the person participating in this sale, crew record or handover. |
| [home_address](home_address.md) | `CharField` | The home-delivery address recorded for this particular handover. |
| [home_fee](home_fee.md) | `PositiveIntegerField` | The home-delivery fee associated with this specific handover, separate from freight charges. |
| [user](user.md) | `ForeignKey` | The user who confirmed the physical parcel handover. |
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
