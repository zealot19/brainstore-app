# ticketing.SeatHold

A short-lived seat lock while a clerk completes a sale; it is not a paid ticket.

[Transvia / passenger sales](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `ticketing_seathold`.
- Source: [Declaration](../../../../apps/ticketing/models.py#L128).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [trip](trip.md) | `ForeignKey` | Links this ticketing.SeatHold record to its associated trip (trips.Trip). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [seat_number](seat_number.md) | `PositiveSmallIntegerField` | The numbered passenger seat assigned or temporarily held on a trip. |
| [user](user.md) | `ForeignKey` | The clerk/account temporarily holding this seat while completing a sale. |
| [expires_at](expires_at.md) | `DateTimeField` | The expiration timestamp after which this temporary token, hold, booking job or entitlement must no longer be treated as current. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_seat_hold

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_seat_hold",
  "fields": [
    "trip",
    "seat_number"
  ],
  "definition": {
    "name": "uniq_seat_hold",
    "fields": [
      "trip",
      "seat_number"
    ]
  }
}
```


## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
