# trips.Trip.road_fee_mode

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether road-fee movements are generated automatically at the applicable trip transition or handled manually.

**Model context:** An actual planned/departed/arrived journey with frozen seating, crew, sales controls and execution timestamps.

## Definition

- Display label: **Frais de route**.
- Django type: `CharField`.
- Model attribute: `road_fee_mode`; stored value attribute: `road_fee_mode`.
- Database column: `road_fee_mode` in `trips_trip`.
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

- [Declaration](../../../../apps/trips/models.py#L119).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
road_fee_mode = models.CharField("Frais de route", max_length=6, choices=MODES, default="MANUAL")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
