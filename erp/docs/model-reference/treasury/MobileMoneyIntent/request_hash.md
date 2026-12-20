# treasury.MobileMoneyIntent.request_hash

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Digest binding the local reference to the actor/account/amount/payer request; rejects changed-input reuse.

**Model context:** Durable provider reference, request identity, verification state and linked treasury effect for one collection or full refund.

## Definition

- Display label: **request hash**.
- Django type: `CharField`.
- Model attribute: `request_hash`; stored value attribute: `request_hash`.
- Database column: `request_hash` in `treasury_mobilemoneyintent`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **64** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=64, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L298).
- ORM reference: [create()](../../../../apps/treasury/momo.py#L59).
- ORM reference: [create()](../../../../apps/treasury/momo.py#L81).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
request_hash=models.CharField(max_length=64,editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
