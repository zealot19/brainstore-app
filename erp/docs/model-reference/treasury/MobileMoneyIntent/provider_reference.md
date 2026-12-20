# treasury.MobileMoneyIntent.provider_reference

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Stable UUID supplied to the provider and reused on uncertain or duplicate submission.

**Model context:** Durable provider reference, request identity, verification state and linked treasury effect for one collection or full refund.

## Definition

- Display label: **provider reference**.
- Django type: `UUIDField`.
- Model attribute: `provider_reference`; stored value attribute: `provider_reference`.
- Database column: `provider_reference` in `treasury_mobilemoneyintent`.
- Primary key: **False**; individually unique: **True**; declared field index: **False**.
- Default: `uuid.uuid4` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **32** characters.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L296).
- ORM reference: [filter()](../../../../apps/treasury/momo_views.py#L134).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
provider_reference=models.UUIDField(default=uuid.uuid4,unique=True,editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
