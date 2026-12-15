# trips.Trip

An actual planned/departed/arrived journey with frozen seating, crew, sales controls and execution timestamps.

[Transvia / journeys](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `trips_trip`.
- Source: [Declaration](../../../../apps/trips/models.py#L93).
- Default ordering: `["departs_at", "route__code"]`.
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
| [time_band](time_band.md) | `ForeignKey` | Links this trips.Trip record to its associated time band (transport.TimeBand). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [voyage_type](voyage_type.md) | `ForeignKey` | Links this trips.Trip record to its associated voyage type (transport.VoyageType). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [revenue_rates](revenue_rates.md) | `JSONField` | A saved mapping for TICKET, PARCEL and BAGGAGE retention percentages, populated from the effective vehicle/rule context by the trip service. |
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [number](number.md) | `CharField` | The human-readable business/document reference used for lookup and printed evidence. It is separate from the database primary key. |
| [code](code.md) | `CharField` | A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique. |
| [route](route.md) | `ForeignKey` | Links this trips.Trip record to its associated route (transport.Route). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [fare_class](fare_class.md) | `ForeignKey` | Links this trips.Trip record to its associated fare class (transport.FareClass). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [schedule_slot](schedule_slot.md) | `ForeignKey` | Links this trips.Trip record to its associated schedule slot (trips.ScheduleSlot). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [seat_map](seat_map.md) | `ForeignKey` | Links this trips.Trip record to its associated seat map (transport.SeatMap). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [vehicle](vehicle.md) | `ForeignKey` | Links this trips.Trip record to its associated vehicle (fleet.Vehicle). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [seat_layout](seat_layout.md) | `JSONField` | A copy of the seat-map layout frozen for this particular trip so later edits to the reusable map do not silently change sold/blocked seats. |
| [seats_count](seats_count.md) | `PositiveSmallIntegerField` | The number of usable numbered seats computed from the stored layout/snapshot. |
| [departs_at](departs_at.md) | `DateTimeField` | The actual trip’s scheduled departure date and time, used for sales windows, timing rules and reports. |
| [arrives_at](arrives_at.md) | `DateTimeField` | The actual trip’s scheduled arrival date and time; actual arrival is recorded separately in arrived_at. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [status_mode](status_mode.md) | `CharField` | Whether trip-state transitions can be driven automatically or require manual operational actions. |
| [road_fee_mode](road_fee_mode.md) | `CharField` | Whether road-fee movements are generated automatically at the applicable trip transition or handled manually. |
| [road_fee_treasury](road_fee_treasury.md) | `ForeignKey` | Links this trips.Trip record to its associated treasury (treasury.Treasury). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [seats_on_sale](seats_on_sale.md) | `PositiveSmallIntegerField` | The trip’s sales capacity limit; it is distinct from total physical seats and blocked-seat identifiers. |
| [reservations_allowed](reservations_allowed.md) | `PositiveSmallIntegerField` | The maximum number of unpaid reservations permitted on the actual trip, according to its sales controls. |
| [blocked_seats](blocked_seats.md) | `JSONField` | A JSON list of numbered seats excluded from normal sale on this trip. |
| [seat_assignment](seat_assignment.md) | `CharField` | Whether the trip’s sale flow selects a seat automatically or accepts manual selection. |
| [retention_rate](retention_rate.md) | `DecimalField` | An optional trip-specific company-retention percentage used in the trip’s commission/rate selection logic. |
| [delay_minutes](delay_minutes.md) | `PositiveSmallIntegerField` | The trip’s recorded planned delay duration; it can produce a late display state without replacing the stored lifecycle status. |
| [delay_reason](delay_reason.md) | `TextField` | The explanation recorded for delaying the trip. |
| [suspension_reason](suspension_reason.md) | `TextField` | The explanation retained when the operational trip is suspended. |
| [cancellation_reason](cancellation_reason.md) | `TextField` | The explanation retained when this journey/ticket is cancelled. |
| [started_at](started_at.md) | `DateTimeField` | When this processing run or operational journey actually began. |
| [arrived_at](arrived_at.md) | `DateTimeField` | When the trip was recorded as actually arrived. |
| [cancelled_at](cancelled_at.md) | `DateTimeField` | When the trip cancellation was recorded. |
| [crew](crew.md) | `ManyToManyField` | The operational crew assigned to the plan/trip. CrewMember is a fleet record, separate from HR employment contracts. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

Additional model indexes:

```json
[
  {
    "name": "trips_trip_company_dc0a03_idx",
    "fields": [
      "company",
      "departs_at"
    ]
  },
  {
    "name": "trips_trip_vehicle_66be56_idx",
    "fields": [
      "vehicle",
      "departs_at"
    ]
  }
]
```

## Declared model methods

- [__str__()](../../../../apps/trips/models.py#L141).
- [is_delayed()](../../../../apps/trips/models.py#L145).
- [display_status()](../../../../apps/trips/models.py#L149).
- [display_status_label()](../../../../apps/trips/models.py#L153).
- [local_departure()](../../../../apps/trips/models.py#L157).
- [hour()](../../../../apps/trips/models.py#L161).

## Computed properties (not stored fields)

### is_delayed

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/trips/models.py#L145)

```python
def is_delayed(self):
        return self.status == self.SCHEDULED and bool(self.delay_minutes)
```

### display_status

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/trips/models.py#L149)

```python
def display_status(self):
        return "LATE" if self.is_delayed else self.status
```

### display_status_label

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/trips/models.py#L153)

```python
def display_status_label(self):
        return "En retard" if self.is_delayed else self.get_status_display()
```

### local_departure

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/trips/models.py#L157)

```python
def local_departure(self):
        return timezone.localtime(self.departs_at)
```

### hour

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/trips/models.py#L161)

```python
def hour(self):
        return self.local_departure.strftime("%H:%M")
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [courier.Baggage.trip](../../courier/Baggage/trip.md)
- [courier.Parcel.trip](../../courier/Parcel/trip.md)
- [courier.ParcelEvent.trip](../../courier/ParcelEvent/trip.md)
- [ticketing.SeatHold.trip](../../ticketing/SeatHold/trip.md)
- [ticketing.Ticket.trip](../../ticketing/Ticket/trip.md)
- [treasury.Operation.trip](../../treasury/Operation/trip.md)
- [trips.PredepartureCheck.trip](../PredepartureCheck/trip.md)
- [trips.TripEvent.trip](../TripEvent/trip.md)
- [trips.Trip_crew.trip](../Trip_crew/trip.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
