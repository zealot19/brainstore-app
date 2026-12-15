# business.Article.shelf_life_months

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The storage-life duration in months used when expiry tracking is enabled.

**Model context:** A product/service in the commerce catalogue, with pricing, stock, recurring billing and account mappings.

## Definition

- Display label: **Durée de stockage (mois)**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `shelf_life_months`; stored value attribute: `shelf_life_months`.
- Database column: `shelf_life_months` in `business_article`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L241).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
shelf_life_months = models.PositiveSmallIntegerField("Durée de stockage (mois)", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
