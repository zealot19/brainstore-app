# transport.RouteStop.station

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this transport.RouteStop record to its associated station (transport.Station). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** One station’s position in a route’s intermediate-stop sequence.

## Definition

- Display label: **station**.
- Django type: `ForeignKey`.
- Model attribute: `station`; stored value attribute: `station_id`.
- Database column: `station_id` in `transport_routestop`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [transport.Station](../Station/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L277).
- ORM reference: [filter()](../../../../apps/transport/screens.py#L119).
- ORM reference: [create()](../../../../apps/transport/screens.py#L209).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
station = models.ForeignKey(Station, on_delete=models.PROTECT, related_name="+")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
