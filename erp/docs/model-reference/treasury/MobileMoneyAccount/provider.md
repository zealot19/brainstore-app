# treasury.MobileMoneyAccount.provider

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Provider adapter identity; currently the implemented MTN lifecycle, not an arbitrary payment-mode label.

**Model context:** Company merchant configuration for provider-confirmed treasury collections/refunds, with encrypted credentials and an explicitly selected provider endpoint.

## Definition

- Display label: **provider**.
- Django type: `CharField`.
- Model attribute: `provider`; stored value attribute: `provider`.
- Database column: `provider` in `treasury_mobilemoneyaccount`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"MTN"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| MTN | MTN MoMo |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L282).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
provider=models.CharField(max_length=12,default='MTN',choices=[('MTN','MTN MoMo')])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
