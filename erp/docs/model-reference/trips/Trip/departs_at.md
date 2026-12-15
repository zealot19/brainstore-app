# trips.Trip.departs_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The actual trip’s scheduled departure date and time, used for sales windows, timing rules and reports.

**Model context:** An actual planned/departed/arrived journey with frozen seating, crew, sales controls and execution timestamps.

## Definition

- Display label: **Départ**.
- Django type: `DateTimeField`.
- Model attribute: `departs_at`; stored value attribute: `departs_at`.
- Database column: `departs_at` in `trips_trip`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/trips/models.py#L115).
- Model behavior: [__str__()](../../../../apps/trips/models.py#L141).
- Model behavior: [local_departure()](../../../../apps/trips/models.py#L157).
- ORM reference: [filter()](../../../../apps/stats/reports.py#L28).
- ORM reference: [filter()](../../../../apps/stats/reports.py#L169).
- ORM reference: [filter()](../../../../apps/stats/views.py#L24).
- ORM reference: [filter()](../../../../apps/ticketing/services.py#L303).
- ORM reference: [filter()](../../../../apps/ticketing/services.py#L359).
- ORM reference: [filter()](../../../../apps/ticketing/views.py#L58).
- ORM reference: [filter()](../../../../apps/trips/services.py#L142).
- ORM reference: [filter()](../../../../apps/trips/services.py#L382).
- 4 further located references are listed in `usage.json`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
departs_at = models.DateTimeField("Départ")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
