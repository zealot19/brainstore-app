# business.Article.sale_price

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The article’s proposed unit selling price before applicable quantity prices/promotions/document adjustments.

**Model context:** A product/service in the commerce catalogue, with pricing, stock, recurring billing and account mappings.

## Definition

- Display label: **Prix unitaire de vente**.
- Django type: `DecimalField`.
- Model attribute: `sale_price`; stored value attribute: `sale_price`.
- Database column: `sale_price` in `business_article`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"0"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **18** total digits, **2** decimal places.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L234).
- ORM reference: [filter()](../../../../apps/business/views.py#L140).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
sale_price = models.DecimalField("Prix unitaire de vente", default=D0, validators=[MinValueValidator(0)], **P2)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
