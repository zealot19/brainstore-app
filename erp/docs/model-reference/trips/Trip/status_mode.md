# trips.Trip.status_mode

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether trip-state transitions can be driven automatically or require manual operational actions.

**Model context:** An actual planned/departed/arrived journey with frozen seating, crew, sales controls and execution timestamps.

## Definition

- Display label: **Statut**.
- Django type: `CharField`.
- Model attribute: `status_mode`; stored value attribute: `status_mode`.
- Database column: `status_mode` in `trips_trip`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"MANUAL"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **6** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| AUTO | Automatique |
| MANUAL | Manuel |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=6, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/trips/models.py#L118).
- ORM reference: [__init__()](../../../../apps/trips/services.py#L399).
- ORM reference: [filter()](../../../../apps/trips/services.py#L597).
- ORM reference: [filter()](../../../../apps/trips/services.py#L609).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
status_mode = models.CharField("Statut", max_length=6, choices=MODES, default="MANUAL")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
