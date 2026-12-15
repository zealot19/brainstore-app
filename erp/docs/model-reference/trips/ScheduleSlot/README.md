# trips.ScheduleSlot

A recurring, dated weekday/time plan from which individual trips can be generated.

[Transvia / journeys](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `trips_scheduleslot`.
- Source: [Declaration](../../../../apps/trips/models.py#L64).
- Default ordering: `["route__code", "departs_at"]`.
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
| [time_band](time_band.md) | `ForeignKey` | Links this trips.ScheduleSlot record to its associated time band (transport.TimeBand). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [voyage_type](voyage_type.md) | `ForeignKey` | Links this trips.ScheduleSlot record to its associated voyage type (transport.VoyageType). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [valid_from](valid_from.md) | `DateField` | The beginning of the period in which this rate/rule/plan can be selected. |
| [valid_to](valid_to.md) | `DateField` | The last date of applicability for this rate/rule/plan; nullable values permit an open-ended configuration where the selector supports it. |
| [route](route.md) | `ForeignKey` | Links this trips.ScheduleSlot record to its associated route (transport.Route). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [fare_class](fare_class.md) | `ForeignKey` | Links this trips.ScheduleSlot record to its associated fare class (transport.FareClass). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [seat_map](seat_map.md) | `ForeignKey` | Links this trips.ScheduleSlot record to its associated seat map (transport.SeatMap). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [vehicle](vehicle.md) | `ForeignKey` | Links this trips.ScheduleSlot record to its associated vehicle (fleet.Vehicle). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [weekdays](weekdays.md) | `JSONField` | A list of weekday numbers, Monday=1 through Sunday=7, on which the recurring plan generates trips. |
| [departs_at](departs_at.md) | `TimeField` | The recurring plan’s local departure time of day; individual trips add a concrete date. |
| [arrives_at](arrives_at.md) | `TimeField` | The recurring plan’s local arrival time of day, interpreted by trip generation with the relevant journey date. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [crew](crew.md) | `ManyToManyField` | The operational crew assigned to the plan/trip. CrewMember is a fleet record, separate from HR employment contracts. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [__str__()](../../../../apps/trips/models.py#L84).
- [weekdays_label()](../../../../apps/trips/models.py#L88).

## Computed properties (not stored fields)

### weekdays_label

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/trips/models.py#L88)

```python
def weekdays_label(self):
        d = dict(WEEKDAYS)
        return ", ".join(d[int(x)][:3].lower() + "." for x in sorted(int(x) for x in self.weekdays or []))
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [trips.ScheduleSlot_crew.scheduleslot](../ScheduleSlot_crew/scheduleslot.md)
- [trips.Trip.schedule_slot](../Trip/schedule_slot.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
