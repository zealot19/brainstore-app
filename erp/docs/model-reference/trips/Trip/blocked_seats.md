# trips.Trip.blocked_seats

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A JSON list of numbered seats excluded from normal sale on this trip.

**Model context:** An actual planned/departed/arrived journey with frozen seating, crew, sales controls and execution timestamps.

## Definition

- Display label: **Sièges bloqués**.
- Django type: `JSONField`.
- Model attribute: `blocked_seats`; stored value attribute: `blocked_seats`.
- Database column: `blocked_seats` in `trips_trip`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.list` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/trips/models.py#L124).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
blocked_seats = models.JSONField("Sièges bloqués", default=list, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
