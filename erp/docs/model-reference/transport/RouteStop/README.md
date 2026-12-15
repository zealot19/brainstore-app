# transport.RouteStop

One station’s position in a route’s intermediate-stop sequence.

[Transvia / transport policy and references](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `transport_routestop`.
- Source: [Declaration](../../../../apps/transport/models.py#L274).
- Default ordering: `["position"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [route](route.md) | `ForeignKey` | Links this transport.RouteStop record to its associated route (transport.Route). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [station](station.md) | `ForeignKey` | Links this transport.RouteStop record to its associated station (transport.Station). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [position](position.md) | `PositiveSmallIntegerField` | The sequence/order of this child row within its parent, not an employee job position when stored as a number. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_route_stop

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_route_stop",
  "fields": [
    "route",
    "station"
  ],
  "definition": {
    "name": "uniq_route_stop",
    "fields": [
      "route",
      "station"
    ]
  }
}
```

### uniq_route_stop_pos

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_route_stop_pos",
  "fields": [
    "route",
    "position"
  ],
  "definition": {
    "name": "uniq_route_stop_pos",
    "fields": [
      "route",
      "position"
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
