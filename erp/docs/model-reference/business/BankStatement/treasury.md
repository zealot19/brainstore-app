# business.BankStatement.treasury

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The shared cash/bank/Mobile Money account used by this operation or payout. Its account kind, branch, managers and allowed uses are checked by the workflow.

**Model context:** Imported bank evidence for reconciliation; importing does not itself create financial movements.

## Definition

- Display label: **treasury**.
- Django type: `ForeignKey`.
- Model attribute: `treasury`; stored value attribute: `treasury_id`.
- Database column: `treasury_id` in `business_bankstatement`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [treasury.Treasury](../../treasury/Treasury/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `null` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L729).
- ORM reference: [create()](../../../../apps/business/reconciliation.py#L74).
- ORM reference: [filter()](../../../../apps/business/visibility.py#L62).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
treasury = models.ForeignKey('treasury.Treasury', on_delete=models.PROTECT)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
