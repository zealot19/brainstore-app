# business.Partner.payment_days

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The agreed payment delay used to derive commercial due dates.

**Model context:** A commerce customer or supplier with credit, tax, payment, bank and delivery terms.

## Definition

- Display label: **Délai de paiement**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `payment_days`; stored value attribute: `payment_days`.
- Database column: `payment_days` in `business_partner`.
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

- [Declaration](../../../../apps/business/models.py#L148).
- ORM reference: [create()](../../../../apps/business/services.py#L182).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
payment_days = models.PositiveSmallIntegerField("Délai de paiement", default=30, validators=[MaxValueValidator(365)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
