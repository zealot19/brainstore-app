# treasury.MobileMoneyAccount.label

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The display wording describing this record or transaction; it is separate from its technical identifier.

**Model context:** Company merchant configuration for provider-confirmed treasury collections/refunds, with encrypted credentials and an explicitly selected provider endpoint.

## Definition

- Display label: **Désignation**.
- Django type: `CharField`.
- Model attribute: `label`; stored value attribute: `label`.
- Database column: `label` in `treasury_mobilemoneyaccount`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **120** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=120, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L280).
- Model behavior: [__str__()](../../../../apps/treasury/models.py#L288).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
label=models.CharField('Désignation',max_length=120)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
