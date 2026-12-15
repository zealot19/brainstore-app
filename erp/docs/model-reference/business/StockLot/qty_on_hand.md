# business.StockLot.qty_on_hand

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The current on-hand quantity for this article/packaging lot and warehouse/location combination.

**Model context:** The on-hand quantity and cost of an article/packaging lot at a warehouse/location, optionally with expiry.

## Definition

- Display label: **qty on hand**.
- Django type: `DecimalField`.
- Model attribute: `qty_on_hand`; stored value attribute: `qty_on_hand`.
- Database column: `qty_on_hand` in `business_stocklot`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"0"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **14** total digits, **3** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L329).
- Model behavior: [state()](../../../../apps/business/models.py#L347).
- ORM reference: [filter()](../../../../apps/business/reports.py#L203).
- ORM reference: [filter()](../../../../apps/business/reports.py#L232).
- ORM reference: [filter()](../../../../apps/business/reports.py#L454).
- ORM reference: [filter()](../../../../apps/business/screens.py#L433).
- ORM reference: [filter()](../../../../apps/business/stock.py#L236).
- ORM reference: [filter()](../../../../apps/business/views.py#L320).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
qty_on_hand = models.DecimalField(default=D0, **Q3)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
