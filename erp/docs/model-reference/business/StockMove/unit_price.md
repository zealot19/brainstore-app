# business.StockMove.unit_price

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The agreed price for one unit on this transaction line/movement.

**Model context:** An append-only stock movement with before/after quantities, costing and reversal lineage.

## Definition

- Display label: **Prix unitaire**.
- Django type: `DecimalField`.
- Model attribute: `unit_price`; stored value attribute: `unit_price`.
- Database column: `unit_price` in `business_stockmove`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **18** total digits, **2** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L370).
- ORM reference: [create()](../../../../apps/business/stock.py#L74).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
unit_price = models.DecimalField("Prix unitaire", null=True, blank=True, **P2)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
