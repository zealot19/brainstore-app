# treasury.Treasury.iban

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The supplied international bank-account identifier.

**Model context:** The shared cash, bank or Mobile Money account used by transport, payroll and commerce.

## Definition

- Display label: **IBAN**.
- Django type: `CharField`.
- Model attribute: `iban`; stored value attribute: `iban`.
- Database column: `iban` in `treasury_treasury`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **34** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=34, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L54).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
iban = models.CharField("IBAN", max_length=34, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
