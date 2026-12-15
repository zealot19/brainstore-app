# treasury.Treasury.merchant_number

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The treasury/mobile-payment merchant identity used in collection details.

**Model context:** The shared cash, bank or Mobile Money account used by transport, payroll and commerce.

## Definition

- Display label: **N° marchand**.
- Django type: `CharField`.
- Model attribute: `merchant_number`; stored value attribute: `merchant_number`.
- Database column: `merchant_number` in `treasury_treasury`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **40** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=40, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L35).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
merchant_number = models.CharField("N° marchand", max_length=40, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
