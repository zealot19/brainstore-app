# business.BizSettings.default_payment_days

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The company default payment delay proposed when commercial terms do not supply another value.

**Model context:** Company commercial tax, credit, stock, default-payment and archiving policy.

## Definition

- Display label: **Délai de paiement par défaut (jours)**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `default_payment_days`; stored value attribute: `default_payment_days`.
- Database column: `default_payment_days` in `business_bizsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `30`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MaxValueValidator`: limit_value=365, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..
- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L43).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
default_payment_days = models.PositiveSmallIntegerField("Délai de paiement par défaut (jours)", default=30,
                                                            validators=[MaxValueValidator(365)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
