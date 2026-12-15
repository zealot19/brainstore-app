# business.StockMove.direction

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The purchase/sale, inbound/outbound or synchronization direction selecting the owning workflow. Exact stored choices below define the valid directions.

**Model context:** An append-only stock movement with before/after quantities, costing and reversal lineage.

## Definition

- Display label: **Sens**.
- Django type: `CharField`.
- Model attribute: `direction`; stored value attribute: `direction`.
- Database column: `direction` in `business_stockmove`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **3** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| IN | Entrée |
| OUT | Sortie |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=3, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L367).
- ORM reference: [filter()](../../../../apps/business/reports.py#L297).
- ORM reference: [create()](../../../../apps/business/stock.py#L74).
- ORM reference: [filter()](../../../../apps/business/stock.py#L244).
- ORM reference: [filter()](../../../../apps/business/stock.py#L246).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
direction = models.CharField("Sens", max_length=3, choices=[("IN", "Entrée"), ("OUT", "Sortie")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
