# treasury.MobileMoneyAccount.treasury

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The shared cash/bank/Mobile Money account used by this operation or payout. Its account kind, branch, managers and allowed uses are checked by the workflow.

**Model context:** Company merchant configuration for provider-confirmed treasury collections/refunds, with encrypted credentials and an explicitly selected provider endpoint.

## Definition

- Display label: **treasury**.
- Django type: `OneToOneField`.
- Model attribute: `treasury`; stored value attribute: `treasury_id`.
- Database column: `treasury_id` in `treasury_mobilemoneyaccount`.
- Primary key: **False**; individually unique: **True**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [treasury.Treasury](../Treasury/README.md).
- Cardinality: **one to one**.
- Reverse accessor configuration: `"mobile_money_account"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L281).
- ORM reference: [filter()](../../../../apps/treasury/momo_views.py#L104).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
treasury=models.OneToOneField(Treasury,on_delete=models.PROTECT,related_name='mobile_money_account')
```

---

[How the modules communicate](../../99-intermodule-communication.md)
