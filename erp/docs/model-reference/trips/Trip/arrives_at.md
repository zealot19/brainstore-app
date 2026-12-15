# trips.Trip.arrives_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The actual trip’s scheduled arrival date and time; actual arrival is recorded separately in arrived_at.

**Model context:** An actual planned/departed/arrived journey with frozen seating, crew, sales controls and execution timestamps.

## Definition

- Display label: **Arrivée**.
- Django type: `DateTimeField`.
- Model attribute: `arrives_at`; stored value attribute: `arrives_at`.
- Database column: `arrives_at` in `trips_trip`.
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

- [Declaration](../../../../apps/trips/models.py#L116).
- ORM reference: [filter()](../../../../apps/trips/services.py#L142).
- ORM reference: [__init__()](../../../../apps/trips/services.py#L399).
- ORM reference: [filter()](../../../../apps/trips/services.py#L609).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
arrives_at = models.DateTimeField("Arrivée")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
