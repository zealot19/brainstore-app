# fleet.Intervention.cost

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The recorded vehicle-intervention cost; recording it is distinct from validating a treasury payment.

**Model context:** A dated vehicle service/contract intervention, its mileage and cost.

## Definition

- Display label: **Coût**.
- Django type: `DecimalField`.
- Model attribute: `cost`; stored value attribute: `cost`.
- Database column: `cost` in `fleet_intervention`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **18** total digits, **2** decimal places.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/catalog_models.py#L129).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
cost = models.DecimalField('Coût', max_digits=18, decimal_places=2, default=0, validators=[MinValueValidator(0)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
