# trips.Trip.schedule_slot

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this trips.Trip record to its associated schedule slot (trips.ScheduleSlot). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** An actual planned/departed/arrived journey with frozen seating, crew, sales controls and execution timestamps.

## Definition

- Display label: **schedule slot**.
- Django type: `ForeignKey`.
- Model attribute: `schedule_slot`; stored value attribute: `schedule_slot_id`.
- Database column: `schedule_slot_id` in `trips_trip`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [trips.ScheduleSlot](../ScheduleSlot/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"trips"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/trips/models.py#L109).
- ORM reference: [__init__()](../../../../apps/trips/services.py#L399).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
schedule_slot = models.ForeignKey(ScheduleSlot, null=True, blank=True, on_delete=models.SET_NULL, related_name="trips")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
