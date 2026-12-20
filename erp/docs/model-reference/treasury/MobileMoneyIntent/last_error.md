# treasury.MobileMoneyIntent.last_error

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Bounded diagnostic code for uncertain submission, unverified status, identity mismatch or local posting failure; no raw provider secret/body.

**Model context:** Durable provider reference, request identity, verification state and linked treasury effect for one collection or full refund.

## Definition

- Display label: **last error**.
- Django type: `CharField`.
- Model attribute: `last_error`; stored value attribute: `last_error`.
- Database column: `last_error` in `treasury_mobilemoneyintent`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **32** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=32, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L316).
- Model behavior: [error_label()](../../../../apps/treasury/models.py#L321).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
last_error=models.CharField(max_length=32,blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
