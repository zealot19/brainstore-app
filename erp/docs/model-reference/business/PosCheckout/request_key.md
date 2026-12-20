# business.PosCheckout.request_key

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Stable browser request reference retained across retries; unique within its company.

**Model context:** Instance-local durable checkout identity linking an unchanged cashier request to its original document/change without replaying sale effects. Excluded from replication and module restore.

## Definition

- Display label: **request key**.
- Django type: `CharField`.
- Model attribute: `request_key`; stored value attribute: `request_key`.
- Database column: `request_key` in `business_poscheckout`.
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

- [Declaration](../../../../apps/business/models.py#L764).
- ORM reference: [filter()](../../../../apps/business/pos_recovery.py#L39).
- ORM reference: [filter()](../../../../apps/business/pos_recovery.py#L52).
- ORM reference: [filter()](../../../../apps/business/subscriptions.py#L164).
- ORM reference: [create()](../../../../apps/business/subscriptions.py#L168).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
request_key=models.CharField(max_length=64)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
