# trips.RoadFeeRule

A road-fee rule for a matching trip, with its operation type and amount.

[Transvia / journeys](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `trips_roadfeerule`.
- Source: [Declaration](../../../../apps/trips/models.py#L52).
- Default ordering: `["fee_type__code", "priority"]`.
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
| [route](route.md) | `ForeignKey` | Links this trips.RoadFeeRule record to its associated route (transport.Route). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [from_station](from_station.md) | `ForeignKey` | Links this trips.RoadFeeRule record to its associated station (transport.Station). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [to_station](to_station.md) | `ForeignKey` | Links this trips.RoadFeeRule record to its associated station (transport.Station). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [fare_class](fare_class.md) | `ForeignKey` | Links this trips.RoadFeeRule record to its associated fare class (transport.FareClass). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [partner](partner.md) | `ForeignKey` | Links this trips.RoadFeeRule record to its associated partner (fleet.Partner). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [seat_map](seat_map.md) | `ForeignKey` | Links this trips.RoadFeeRule record to its associated seat map (transport.SeatMap). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [vehicle](vehicle.md) | `ForeignKey` | Links this trips.RoadFeeRule record to its associated vehicle (fleet.Vehicle). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [priority](priority.md) | `PositiveSmallIntegerField` | The rule’s selection priority; a smaller number has higher priority. Other match criteria/specificity determine which eligible rule is selected. |
| [active](active.md) | `BooleanField` | Whether this reference/rule is enabled for normal selection or processing. Existing historical links are not physically deleted by switching it off. |
| [fee_type](fee_type.md) | `ForeignKey` | Links this trips.RoadFeeRule record to its associated operation type (transport.OperationType). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [amount](amount.md) | `PositiveIntegerField` | The financial amount attached to this record. Its direction and effect are determined by the owning workflow, not by the field alone. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

### specificity

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/trips/models.py#L41)

```python
def specificity(self):
        return sum(1 for c in self.CRITERIA if getattr(self, c + "_id"))
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
