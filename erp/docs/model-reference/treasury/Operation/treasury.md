# treasury.Operation.treasury

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The shared cash/bank/Mobile Money account used by this operation or payout. Its account kind, branch, managers and allowed uses are checked by the workflow.

**Model context:** The shared validated treasury movement journal for expenses, receipts and transfers, including producer/reversal links.

## Definition

- Display label: **Trésorerie**.
- Django type: `ForeignKey`.
- Model attribute: `treasury`; stored value attribute: `treasury_id`.
- Database column: `treasury_id` in `treasury_operation`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [treasury.Treasury](../Treasury/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"operations"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L153).
- ORM reference: [filter()](../../../../apps/business/screens.py#L252).
- ORM reference: [create()](../../../../apps/treasury/momo.py#L157).
- ORM reference: [create()](../../../../apps/treasury/services.py#L178).
- ORM reference: [create()](../../../../apps/treasury/services.py#L302).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
treasury = models.ForeignKey(Treasury, on_delete=models.PROTECT, related_name="operations", verbose_name="Trésorerie")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
