# treasury.MobileMoneyIntent.currency

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The currency code in which this configuration/price/account is denominated. It is not itself an exchange-rate history.

**Model context:** Durable provider reference, request identity, verification state and linked treasury effect for one collection or full refund.

## Definition

- Display label: **currency**.
- Django type: `CharField`.
- Model attribute: `currency`; stored value attribute: `currency`.
- Database column: `currency` in `treasury_mobilemoneyintent`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"XAF"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **3** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=3, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L301).
- ORM reference: [create()](../../../../apps/treasury/momo.py#L81).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
currency=models.CharField(max_length=3,default='XAF')
```

---

[How the modules communicate](../../99-intermodule-communication.md)
