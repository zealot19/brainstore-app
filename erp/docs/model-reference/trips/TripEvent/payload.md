# trips.TripEvent.payload

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Structured details supplied by the event producer, such as previous/new trip or transfer context; event kind determines its schema.

**Model context:** A chronological operational event for a trip, with actor and optional structured details.

## Definition

- Display label: **payload**.
- Django type: `JSONField`.
- Model attribute: `payload`; stored value attribute: `payload`.
- Database column: `payload` in `trips_tripevent`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.dict` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/trips/models.py#L187).
- ORM reference: [create()](../../../../apps/trips/services.py#L15).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
payload = models.JSONField(default=dict, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
