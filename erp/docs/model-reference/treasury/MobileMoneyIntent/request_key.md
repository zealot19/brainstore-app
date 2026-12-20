# treasury.MobileMoneyIntent.request_key

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Company-unique local request reference retained across browser retries.

**Model context:** Durable provider reference, request identity, verification state and linked treasury effect for one collection or full refund.

## Definition

- Display label: **request key**.
- Django type: `CharField`.
- Model attribute: `request_key`; stored value attribute: `request_key`.
- Database column: `request_key` in `treasury_mobilemoneyintent`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **64** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=64, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L297).
- ORM reference: [filter()](../../../../apps/treasury/momo.py#L53).
- ORM reference: [create()](../../../../apps/treasury/momo.py#L59).
- ORM reference: [get()](../../../../apps/treasury/momo.py#L62).
- ORM reference: [create()](../../../../apps/treasury/momo.py#L81).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
request_key=models.CharField(max_length=64)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
