# courier.ParcelEvent

A chronological freight tracking event for a parcel.

[Transvia / baggage and parcels](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `courier_parcelevent`.
- Source: [Declaration](../../../../apps/courier/models.py#L108).
- Default ordering: `["at"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [parcel](parcel.md) | `ForeignKey` | Links this courier.ParcelEvent record to its associated parcel (courier.Parcel). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [kind](kind.md) | `CharField` | The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below. |
| [trip](trip.md) | `ForeignKey` | Links this courier.ParcelEvent record to its associated trip (trips.Trip). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [note](note.md) | `CharField` | A short contextual note recorded with this event or action. |
| [user](user.md) | `ForeignKey` | The user who recorded the shipment tracking event. |
| [at](at.md) | `DateTimeField` | When this event, action or snapshot was recorded. |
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
