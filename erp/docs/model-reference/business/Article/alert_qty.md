# business.Article.alert_qty

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The stock quantity threshold used to flag low stock.

**Model context:** A product/service in the commerce catalogue, with pricing, stock, recurring billing and account mappings.

## Definition

- Display label: **Stock d'alerte**.
- Django type: `DecimalField`.
- Model attribute: `alert_qty`; stored value attribute: `alert_qty`.
- Database column: `alert_qty` in `business_article`.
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

- [Declaration](../../../../apps/business/models.py#L239).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
alert_qty = models.DecimalField("Stock d'alerte", default=D0, **Q3)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
