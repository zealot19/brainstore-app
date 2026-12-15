# transport.Station

A departure/arrival/intermediate station, optionally associated with a company branch.

[Transvia / transport policy and references](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `transport_station`.
- Source: [Declaration](../../../../apps/transport/models.py#L97).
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
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [code](code.md) | `CharField` | A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [latitude](latitude.md) | `DecimalField` | The station’s north/south coordinate used to locate it geographically. |
| [longitude](longitude.md) | `DecimalField` | The station’s east/west coordinate used to locate it geographically. |
| [address](address.md) | `TextField` | The recorded postal/street address used for contact, documents or operational location. |
| [active](active.md) | `BooleanField` | Whether this reference/rule is enabled for normal selection or processing. Existing historical links are not physically deleted by switching it off. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_station_code

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_station_code",
  "fields": [
    "company",
    "code"
  ],
  "definition": {
    "name": "uniq_station_code",
    "fields": [
      "company",
      "code"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/transport/models.py#L114).
- [short()](../../../../apps/transport/models.py#L118).

## Computed properties (not stored fields)

### short

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/transport/models.py#L118)

```python
def short(self):
        return self.label.split(" (")[0]
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [courier.Parcel.to_station](../../courier/Parcel/to_station.md)
- [ticketing.Ticket.from_station](../../ticketing/Ticket/from_station.md)
- [ticketing.Ticket.to_station](../../ticketing/Ticket/to_station.md)
- [transport.Fare.from_station](../Fare/from_station.md)
- [transport.Fare.to_station](../Fare/to_station.md)
- [transport.Route.from_station](../Route/from_station.md)
- [transport.Route.to_station](../Route/to_station.md)
- [transport.RouteStop.station](../RouteStop/station.md)
- [trips.CommissionRule.from_station](../../trips/CommissionRule/from_station.md)
- [trips.CommissionRule.to_station](../../trips/CommissionRule/to_station.md)
- [trips.RoadFeeRule.from_station](../../trips/RoadFeeRule/from_station.md)
- [trips.RoadFeeRule.to_station](../../trips/RoadFeeRule/to_station.md)
- [trips.RuleCriteria.from_station](../../trips/RuleCriteria/from_station.md)
- [trips.RuleCriteria.to_station](../../trips/RuleCriteria/to_station.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
