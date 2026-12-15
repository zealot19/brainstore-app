# business.PriceRange.price

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The price charged or offered by this item/rule. Model context determines whether it is a unit price, fixed fare or total fee.

**Model context:** One quantity bracket offering a discount or fixed sales price for an article.

## Definition

- Display label: **price**.
- Django type: `DecimalField`.
- Model attribute: `price`; stored value attribute: `price`.
- Database column: `price` in `business_pricerange`.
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

- [Declaration](../../../../apps/business/models.py#L274).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
price = models.DecimalField(null=True, blank=True, **P2)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
