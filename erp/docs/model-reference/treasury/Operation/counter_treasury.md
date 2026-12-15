# treasury.Operation.counter_treasury

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The opposite account for a transfer, paired with treasury; its debit/credit effect is applied by the transfer service.

**Model context:** The shared validated treasury movement journal for expenses, receipts and transfers, including producer/reversal links.

## Definition

- Display label: **Trésorerie (+)**.
- Django type: `ForeignKey`.
- Model attribute: `counter_treasury`; stored value attribute: `counter_treasury_id`.
- Database column: `counter_treasury_id` in `treasury_operation`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [treasury.Treasury](../Treasury/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L154).
- ORM reference: [filter()](../../../../apps/business/screens.py#L252).
- ORM reference: [create()](../../../../apps/treasury/services.py#L178).
- ORM reference: [create()](../../../../apps/treasury/services.py#L301).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
counter_treasury = models.ForeignKey(Treasury, null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                                         verbose_name="Trésorerie (+)")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
