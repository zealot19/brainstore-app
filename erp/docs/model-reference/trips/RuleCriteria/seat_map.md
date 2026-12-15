# trips.RuleCriteria.seat_map

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this trips.RuleCriteria record to its associated seat map (transport.SeatMap). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** Abstract optional match criteria shared by commission and road-fee rules; blank criteria mean unrestricted matching.

## Definition

- Display label: **Plan de bus**.
- Django type: `ForeignKey`.
- Model attribute: `seat_map`; stored value attribute: `seat_map_id`.
- Database column: `seat_map_id` in `trips_rulecriteria`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Abstract base: this model has no standalone database table; concrete descendants receive these field definitions.

## Relationship

- Target: [transport.SeatMap](../../transport/SeatMap/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/trips/models.py#L27).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
seat_map = models.ForeignKey("transport.SeatMap", null=True, blank=True, on_delete=models.CASCADE,
                                 related_name="+", verbose_name="Plan de bus")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
