# trips.Trip.seat_map

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this trips.Trip record to its associated seat map (transport.SeatMap). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** An actual planned/departed/arrived journey with frozen seating, crew, sales controls and execution timestamps.

## Definition

- Display label: **Plan**.
- Django type: `ForeignKey`.
- Model attribute: `seat_map`; stored value attribute: `seat_map_id`.
- Database column: `seat_map_id` in `trips_trip`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [transport.SeatMap](../../transport/SeatMap/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/trips/models.py#L110).
- ORM reference: [filter()](../../../../apps/transport/screens.py#L63).
- ORM reference: [__init__()](../../../../apps/trips/services.py#L399).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
seat_map = models.ForeignKey("transport.SeatMap", on_delete=models.PROTECT, related_name="+", verbose_name="Plan")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
