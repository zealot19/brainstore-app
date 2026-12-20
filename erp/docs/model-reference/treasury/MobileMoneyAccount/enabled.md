# treasury.MobileMoneyAccount.enabled

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Explicit switch allowing real provider submissions for this merchant configuration.

**Model context:** Company merchant configuration for provider-confirmed treasury collections/refunds, with encrypted credentials and an explicitly selected provider endpoint.

## Definition

- Display label: **Actif**.
- Django type: `BooleanField`.
- Model attribute: `enabled`; stored value attribute: `enabled`.
- Database column: `enabled` in `treasury_mobilemoneyaccount`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L283).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
enabled=models.BooleanField('Actif',default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
