# trips.Trip.number

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The human-readable business/document reference used for lookup and printed evidence. It is separate from the database primary key.

**Model context:** An actual planned/departed/arrived journey with frozen seating, crew, sales controls and execution timestamps.

## Definition

- Display label: **N° voyage**.
- Django type: `CharField`.
- Model attribute: `number`; stored value attribute: `number`.
- Database column: `number` in `trips_trip`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **30** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=30, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/trips/models.py#L105).
- Model behavior: [__str__()](../../../../apps/trips/models.py#L141).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
number = models.CharField("N° voyage", max_length=30, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
