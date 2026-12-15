# business.Article.min_price

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The lower permitted selling-price bound for the article or parcel/baggage category.

**Model context:** A product/service in the commerce catalogue, with pricing, stock, recurring billing and account mappings.

## Definition

- Display label: **Prix minimal de vente**.
- Django type: `DecimalField`.
- Model attribute: `min_price`; stored value attribute: `min_price`.
- Database column: `min_price` in `business_article`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **18** total digits, **2** decimal places.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L235).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
min_price = models.DecimalField("Prix minimal de vente", null=True, blank=True, validators=[MinValueValidator(0)], **P2)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
