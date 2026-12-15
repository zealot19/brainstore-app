# trips.Trip.seat_assignment

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether the trip’s sale flow selects a seat automatically or accepts manual selection.

**Model context:** An actual planned/departed/arrived journey with frozen seating, crew, sales controls and execution timestamps.

## Definition

- Display label: **Attribution des sièges**.
- Django type: `CharField`.
- Model attribute: `seat_assignment`; stored value attribute: `seat_assignment`.
- Database column: `seat_assignment` in `trips_trip`.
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
| MANUAL | Manuel |
| AUTO | Automatique |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=6, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/trips/models.py#L125).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
seat_assignment = models.CharField("Attribution des sièges", max_length=6, choices=[("MANUAL", "Manuel"), ("AUTO", "Automatique")],
                                       default="MANUAL")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
