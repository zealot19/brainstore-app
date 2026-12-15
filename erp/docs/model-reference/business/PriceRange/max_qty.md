# business.PriceRange.max_qty

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The upper quantity boundary of an article price bracket; nullable values permit an open-ended range.

**Model context:** One quantity bracket offering a discount or fixed sales price for an article.

## Definition

- Display label: **max qty**.
- Django type: `DecimalField`.
- Model attribute: `max_qty`; stored value attribute: `max_qty`.
- Database column: `max_qty` in `business_pricerange`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **14** total digits, **3** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L271).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
max_qty = models.DecimalField(**Q3)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
