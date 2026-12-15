# fleet.InterventionType.interval_km

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The mileage interval configured for this intervention/service type.

**Model context:** An intervention category with optional distance/time service intervals.

## Definition

- Display label: **Intervalle (km)**.
- Django type: `PositiveIntegerField`.
- Model attribute: `interval_km`; stored value attribute: `interval_km`.
- Database column: `interval_km` in `fleet_interventiontype`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/catalog_models.py#L88).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
interval_km = models.PositiveIntegerField('Intervalle (km)', null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
