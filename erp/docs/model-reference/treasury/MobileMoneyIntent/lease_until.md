# treasury.MobileMoneyIntent.lease_until

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Expiry of the temporary processing lease, allowing controlled retry after worker interruption.

**Model context:** Durable provider reference, request identity, verification state and linked treasury effect for one collection or full refund.

## Definition

- Display label: **lease until**.
- Django type: `DateTimeField`.
- Model attribute: `lease_until`; stored value attribute: `lease_until`.
- Database column: `lease_until` in `treasury_mobilemoneyintent`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L318).
- ORM reference: [filter()](../../../../apps/treasury/momo.py#L107).
- ORM reference: [filter()](../../../../apps/treasury/momo.py#L140).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
lease_until=models.DateTimeField(null=True,blank=True,editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
