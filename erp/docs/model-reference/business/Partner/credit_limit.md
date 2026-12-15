# business.Partner.credit_limit

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The customer/supplier’s configured credit ceiling checked by relevant commercial validation.

**Model context:** A commerce customer or supplier with credit, tax, payment, bank and delivery terms.

## Definition

- Display label: **Seuil d'endettement**.
- Django type: `BigIntegerField`.
- Model attribute: `credit_limit`; stored value attribute: `credit_limit`.
- Database column: `credit_limit` in `business_partner`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

**Source help text:** 0 = aucun plafond.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L135).
- ORM reference: [create()](../../../../apps/business/services.py#L182).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
credit_limit = models.BigIntegerField("Seuil d'endettement", default=0, validators=[MinValueValidator(0)],
                                          help_text="0 = aucun plafond.")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
