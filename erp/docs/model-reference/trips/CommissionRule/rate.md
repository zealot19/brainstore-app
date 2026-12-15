# trips.CommissionRule.rate

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The percentage or conversion factor used by this rule; the specific calculation is described by the owning model.

**Model context:** A percentage commission rule selected for a matching trip/route/vehicle context.

## Definition

- Display label: **Taux**.
- Django type: `DecimalField`.
- Model attribute: `rate`; stored value attribute: `rate`.
- Database column: `rate` in `trips_commissionrule`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **6** total digits, **3** decimal places.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=100, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..
- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/trips/models.py#L46).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
rate = models.DecimalField("Taux", max_digits=6, decimal_places=3, validators=RATE)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
