# fleet.Vehicle

A bus/vehicle used by trips, with ownership, seat map, technical classification, availability and revenue rates.

[Transvia / fleet](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `fleet_vehicle`.
- Source: [Declaration](../../../../apps/fleet/models.py#L42).
- Default ordering: `["plate"]`.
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
| [plate](plate.md) | `CharField` | The vehicle’s registration plate used in operational lookup and trip documents. |
| [name](name.md) | `CharField` | The human-readable name used to identify the record in lists and selections. |
| [brand](brand.md) | `CharField` | The manufacturer identity or linked brand catalogue, according to the field’s relationship type. |
| [kind](kind.md) | `CharField` | The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below. |
| [fuel](fuel.md) | `CharField` | The vehicle’s legacy free-text fuel description; the fuel_type relationship provides the structured catalogue alternative. |
| [tank_litres](tank_litres.md) | `PositiveSmallIntegerField` | The vehicle’s fuel-tank capacity in litres. |
| [partner](partner.md) | `ForeignKey` | Links this fleet.Vehicle record to its associated partner (fleet.Partner). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [seat_map](seat_map.md) | `ForeignKey` | Links this fleet.Vehicle record to its associated seat map (transport.SeatMap). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [retention_rate](retention_rate.md) | `DecimalField` | The vehicle’s legacy/default company revenue-retention percentage, used by the applicable commission fallback logic. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [out_of_service_reason](out_of_service_reason.md) | `TextField` | The recorded reason a vehicle is unavailable for operational use. |
| [odometer_km](odometer_km.md) | `PositiveIntegerField` | The recorded vehicle mileage in kilometres, used for service/history context. |
| [code](code.md) | `CharField` | A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique. |
| [color](color.md) | `CharField` | A display/vehicle color description; it does not define a business status. |
| [vin](vin.md) | `CharField` | The vehicle identification/chassis number. |
| [manufacture_year](manufacture_year.md) | `PositiveSmallIntegerField` | The vehicle’s year of manufacture. |
| [registration_date](registration_date.md) | `DateField` | The date the vehicle was registered. |
| [brand_catalog](brand_catalog.md) | `ForeignKey` | Links this fleet.Vehicle record to its associated vehicle brand (fleet.VehicleBrand). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [vehicle_model](vehicle_model.md) | `ForeignKey` | Links this fleet.Vehicle record to its associated vehicle model (fleet.VehicleModel). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [category](category.md) | `ForeignKey` | Links this fleet.Vehicle record to its associated vehicle category (fleet.VehicleCategory). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [fuel_type](fuel_type.md) | `ForeignKey` | Links this fleet.Vehicle record to its associated fuel type (fleet.FuelType). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [transmission](transmission.md) | `ForeignKey` | Links this fleet.Vehicle record to its associated transmission type (fleet.TransmissionType). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [traction](traction.md) | `ForeignKey` | Links this fleet.Vehicle record to its associated traction type (fleet.TractionType). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [parking](parking.md) | `ForeignKey` | Links this fleet.Vehicle record to its associated parking location (fleet.ParkingLocation). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [doors](doors.md) | `PositiveSmallIntegerField` | The number of vehicle doors. |
| [horsepower](horsepower.md) | `PositiveSmallIntegerField` | The vehicle’s rated power in horsepower. |
| [payload_kg](payload_kg.md) | `PositiveIntegerField` | The rated load capacity in kilograms. |
| [catalog_value](catalog_value.md) | `DecimalField` | The vehicle’s recorded reference/catalogue value, distinct from acquisition and residual values. |
| [purchase_value](purchase_value.md) | `DecimalField` | The vehicle’s recorded acquisition value. |
| [residual_value](residual_value.md) | `DecimalField` | The vehicle’s recorded residual value, distinct from acquisition/catalogue value. |
| [fiscal_horsepower](fiscal_horsepower.md) | `DecimalField` | The vehicle’s administrative/tax horsepower classification, separate from engine power. |
| [ticket_retention_rate](ticket_retention_rate.md) | `DecimalField` | The vehicle-specific company retention percentage for ticket revenue, when supplied. |
| [parcel_retention_rate](parcel_retention_rate.md) | `DecimalField` | The vehicle-specific company retention percentage for parcel revenue, when supplied. |
| [baggage_retention_rate](baggage_retention_rate.md) | `DecimalField` | The vehicle-specific company retention percentage for baggage revenue, when supplied. |
| [tags](tags.md) | `ManyToManyField` | Links this fleet.Vehicle record to its associated vehicle tag (fleet.VehicleTag). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_vehicle_plate

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_vehicle_plate",
  "fields": [
    "company",
    "plate"
  ],
  "definition": {
    "name": "uniq_vehicle_plate",
    "fields": [
      "company",
      "plate"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```

### uniq_vehicle_code

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_vehicle_code",
  "fields": [
    "company",
    "code"
  ],
  "definition": {
    "name": "uniq_vehicle_code",
    "fields": [
      "company",
      "code"
    ],
    "condition": "(AND: ('is_deleted', False), (NOT (AND: ('code', ''))))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/fleet/models.py#L89).
- [clean()](../../../../apps/fleet/models.py#L92).
- [save()](../../../../apps/fleet/models.py#L97).
- [revenue_share()](../../../../apps/fleet/models.py#L110).
- [expired_documents()](../../../../apps/fleet/models.py#L117).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [fleet.Breakdown.vehicle](../Breakdown/vehicle.md)
- [fleet.Intervention.vehicle](../Intervention/vehicle.md)
- [fleet.VehicleDocument.vehicle](../VehicleDocument/vehicle.md)
- [fleet.Vehicle_tags.vehicle](../Vehicle_tags/vehicle.md)
- [treasury.Operation.vehicle](../../treasury/Operation/vehicle.md)
- [trips.CommissionRule.vehicle](../../trips/CommissionRule/vehicle.md)
- [trips.RoadFeeRule.vehicle](../../trips/RoadFeeRule/vehicle.md)
- [trips.RuleCriteria.vehicle](../../trips/RuleCriteria/vehicle.md)
- [trips.ScheduleSlot.vehicle](../../trips/ScheduleSlot/vehicle.md)
- [trips.Trip.vehicle](../../trips/Trip/vehicle.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
