# business.StockLot.location

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The physical location identifier within a warehouse/parking context.

**Model context:** The on-hand quantity and cost of an article/packaging lot at a warehouse/location, optionally with expiry.

## Definition

- Display label: **Emplacement**.
- Django type: `CharField`.
- Model attribute: `location`; stored value attribute: `location`.
- Database column: `location` in `business_stocklot`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"A1"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L328).
- ORM reference: [create()](../../../../apps/business/stock.py#L101).
- ORM reference: [create()](../../../../apps/business/stock.py#L153).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
location = models.CharField("Emplacement", max_length=20, default="A1")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
