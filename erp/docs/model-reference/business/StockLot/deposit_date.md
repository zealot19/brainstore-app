# business.StockLot.deposit_date

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The date this stock lot entered storage; it supports lot history and expiry calculations.

**Model context:** The on-hand quantity and cost of an article/packaging lot at a warehouse/location, optionally with expiry.

## Definition

- Display label: **deposit date**.
- Django type: `DateField`.
- Model attribute: `deposit_date`; stored value attribute: `deposit_date`.
- Database column: `deposit_date` in `business_stocklot`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `django.utils.timezone.localdate` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L331).
- ORM reference: [create()](../../../../apps/business/stock.py#L101).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
deposit_date = models.DateField(default=timezone.localdate)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
