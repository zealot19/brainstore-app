# business.Operation.currency

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The currency code in which this configuration/price/account is denominated. It is not itself an exchange-rate history.

**Model context:** A commercial expense, receipt, transfer or partner-account operation with linked shared treasury movements.

## Definition

- Display label: **Devise**.
- Django type: `CharField`.
- Model attribute: `currency`; stored value attribute: `currency`.
- Database column: `currency` in `business_operation`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"XAF"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **3** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| XAF | XAF |
| USD | USD |
| EUR | EUR |
| GBP | GBP |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=3, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L673).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
currency = models.CharField("Devise", max_length=3, choices=CURRENCIES, default="XAF")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
