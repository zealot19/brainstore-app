# business.StockLot.expiry_date

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The stock lot’s expiry date used to identify expired/perishable inventory.

**Model context:** The on-hand quantity and cost of an article/packaging lot at a warehouse/location, optionally with expiry.

## Definition

- Display label: **Date de péremption**.
- Django type: `DateField`.
- Model attribute: `expiry_date`; stored value attribute: `expiry_date`.
- Database column: `expiry_date` in `business_stocklot`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L332).
- Model behavior: [state()](../../../../apps/business/models.py#L347).
- ORM reference: [create()](../../../../apps/business/stock.py#L101).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
expiry_date = models.DateField("Date de péremption", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
