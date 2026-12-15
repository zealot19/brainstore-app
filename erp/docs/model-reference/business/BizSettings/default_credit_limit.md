# business.BizSettings.default_credit_limit

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The default customer-credit ceiling proposed by commercial setup.

**Model context:** Company commercial tax, credit, stock, default-payment and archiving policy.

## Definition

- Display label: **Seuil d'endettement client par défaut (XAF)**.
- Django type: `BigIntegerField`.
- Model attribute: `default_credit_limit`; stored value attribute: `default_credit_limit`.
- Database column: `default_credit_limit` in `business_bizsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `5000000`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L45).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
default_credit_limit = models.BigIntegerField("Seuil d'endettement client par défaut (XAF)", default=5_000_000,
                                                  validators=[MinValueValidator(0)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
