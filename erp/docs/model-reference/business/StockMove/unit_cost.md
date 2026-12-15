# business.StockMove.unit_cost

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The cost assigned to one stock unit for valuation and margin calculations.

**Model context:** An append-only stock movement with before/after quantities, costing and reversal lineage.

## Definition

- Display label: **Coût unitaire**.
- Django type: `DecimalField`.
- Model attribute: `unit_cost`; stored value attribute: `unit_cost`.
- Database column: `unit_cost` in `business_stockmove`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"0"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **18** total digits, **2** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L369).
- ORM reference: [create()](../../../../apps/business/stock.py#L74).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
unit_cost = models.DecimalField("Coût unitaire", default=D0, **P2)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
