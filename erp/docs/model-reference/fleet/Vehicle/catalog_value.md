# fleet.Vehicle.catalog_value

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The vehicle’s recorded reference/catalogue value, distinct from acquisition and residual values.

**Model context:** A bus/vehicle used by trips, with ownership, seat map, technical classification, availability and revenue rates.

## Definition

- Display label: **Valeur catalogue**.
- Django type: `DecimalField`.
- Model attribute: `catalog_value`; stored value attribute: `catalog_value`.
- Database column: `catalog_value` in `fleet_vehicle`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **18** total digits, **2** decimal places.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/models.py#L76).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
catalog_value = models.DecimalField('Valeur catalogue', max_digits=18, decimal_places=2, null=True, blank=True, validators=[MinValueValidator(0)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
