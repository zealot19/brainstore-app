# treasury.MobileMoneyIntent.payer_hint

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Last four telephone digits displayed to identify the payer without exposing the full number.

**Model context:** Durable provider reference, request identity, verification state and linked treasury effect for one collection or full refund.

## Definition

- Display label: **payer hint**.
- Django type: `CharField`.
- Model attribute: `payer_hint`; stored value attribute: `payer_hint`.
- Database column: `payer_hint` in `treasury_mobilemoneyintent`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **4** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=4, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L303).
- ORM reference: [create()](../../../../apps/treasury/momo.py#L59).
- ORM reference: [create()](../../../../apps/treasury/momo.py#L81).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
payer_hint=models.CharField(max_length=4,blank=True,editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
