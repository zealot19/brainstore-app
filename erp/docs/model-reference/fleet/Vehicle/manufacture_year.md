# fleet.Vehicle.manufacture_year

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The vehicle’s year of manufacture.

**Model context:** A bus/vehicle used by trips, with ownership, seat map, technical classification, availability and revenue rates.

## Definition

- Display label: **Année de fabrication**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `manufacture_year`; stored value attribute: `manufacture_year`.
- Database column: `manufacture_year` in `fleet_vehicle`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=1886, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=2200, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/models.py#L63).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
manufacture_year = models.PositiveSmallIntegerField('Année de fabrication', null=True, blank=True, validators=[MinValueValidator(1886), MaxValueValidator(2200)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
