# business.Settlement.request_key

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The client request idempotency key used to recognize a repeated settlement submission.

**Model context:** A customer/supplier receipt/payment or credit/deposit treatment linked to shared treasury movements.

## Definition

- Display label: **request key**.
- Django type: `CharField`.
- Model attribute: `request_key`; stored value attribute: `request_key`.
- Database column: `request_key` in `business_settlement`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **64** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=64, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L608).
- ORM reference: [filter()](../../../../apps/business/payments.py#L135).
- ORM reference: [create()](../../../../apps/business/payments.py#L179).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
request_key = models.CharField(max_length=64, blank=True, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
