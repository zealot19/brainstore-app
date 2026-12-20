# treasury.MobileMoneyAccount.target

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Provider target environment; live Cameroon XAF must not be confused with sandbox currency behavior.

**Model context:** Company merchant configuration for provider-confirmed treasury collections/refunds, with encrypted credentials and an explicitly selected provider endpoint.

## Definition

- Display label: **target**.
- Django type: `CharField`.
- Model attribute: `target`; stored value attribute: `target`.
- Database column: `target` in `treasury_mobilemoneyaccount`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"mtncameroon"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L285).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
target=models.CharField(max_length=20,default='mtncameroon')
```

---

[How the modules communicate](../../99-intermodule-communication.md)
