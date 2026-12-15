# trips.Trip.arrived_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

When the trip was recorded as actually arrived.

**Model context:** An actual planned/departed/arrived journey with frozen seating, crew, sales controls and execution timestamps.

## Definition

- Display label: **arrived at**.
- Django type: `DateTimeField`.
- Model attribute: `arrived_at`; stored value attribute: `arrived_at`.
- Database column: `arrived_at` in `trips_trip`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/trips/models.py#L133).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
arrived_at = models.DateTimeField(null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
