# transport.SeatMap

A reusable physical seating-grid definition with a computed usable-seat count.

[Transvia / transport policy and references](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `transport_seatmap`.
- Source: [Declaration](../../../../apps/transport/models.py#L141).
- Default ordering: `["code"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
| [created_by](created_by.md) | `ForeignKey` | The user recorded as the creator. BaseModel fills it from the current request context when available. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |
| [updated_by](updated_by.md) | `ForeignKey` | The most recently recorded modifying user; BaseModel takes it from the current request context when available. |
| [version](version.md) | `PositiveIntegerField` | The revision counter used to identify successive saved states. For BaseModel it increments on updates; that increment alone is not a compare-and-swap lock. |
| [is_deleted](is_deleted.md) | `BooleanField` | Logical-deletion marker. BaseModel.objects hides marked rows while all_objects retains them for history/synchronization; this is different from physically deleting a row. |
| [deleted_at](deleted_at.md) | `DateTimeField` | When logical deletion was recorded. It allows retained rows to be distinguished from currently usable data. |
| [code](code.md) | `CharField` | A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [layout](layout.md) | `JSONField` | The normalized seating grid. Rows/cells encode numbered seats and non-seat cells such as aisle, driver and door; normalization renumbers usable seats in reading order. |
| [seats_count](seats_count.md) | `PositiveSmallIntegerField` | The number of usable numbered seats computed from the stored layout/snapshot. |
| [active](active.md) | `BooleanField` | Whether this reference/rule is enabled for normal selection or processing. Existing historical links are not physically deleted by switching it off. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_seatmap_code

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_seatmap_code",
  "fields": [
    "company",
    "code"
  ],
  "definition": {
    "name": "uniq_seatmap_code",
    "fields": [
      "company",
      "code"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/transport/models.py#L153).
- [normalize()](../../../../apps/transport/models.py#L156).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [fleet.Vehicle.seat_map](../../fleet/Vehicle/seat_map.md)
- [trips.CommissionRule.seat_map](../../trips/CommissionRule/seat_map.md)
- [trips.RoadFeeRule.seat_map](../../trips/RoadFeeRule/seat_map.md)
- [trips.RuleCriteria.seat_map](../../trips/RuleCriteria/seat_map.md)
- [trips.ScheduleSlot.seat_map](../../trips/ScheduleSlot/seat_map.md)
- [trips.Trip.seat_map](../../trips/Trip/seat_map.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
