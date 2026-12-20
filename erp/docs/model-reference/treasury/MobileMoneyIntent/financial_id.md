# treasury.MobileMoneyIntent.financial_id

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Provider transaction identity, unique when populated within the merchant account.

**Model context:** Durable provider reference, request identity, verification state and linked treasury effect for one collection or full refund.

## Definition

- Display label: **financial id**.
- Django type: `CharField`.
- Model attribute: `financial_id`; stored value attribute: `financial_id`.
- Database column: `financial_id` in `treasury_mobilemoneyintent`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **120** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=120, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L306).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
financial_id=models.CharField(max_length=120,blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
