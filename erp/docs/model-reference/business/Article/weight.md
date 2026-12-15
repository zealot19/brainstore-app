# business.Article.weight

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The originally entered shipment weight before normalization to kilograms.

**Model context:** A product/service in the commerce catalogue, with pricing, stock, recurring billing and account mappings.

## Definition

- Display label: **Poids (kg)**.
- Django type: `DecimalField`.
- Model attribute: `weight`; stored value attribute: `weight`.
- Database column: `weight` in `business_article`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **14** total digits, **3** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L228).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
weight = models.DecimalField("Poids (kg)", null=True, blank=True, **Q3)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
