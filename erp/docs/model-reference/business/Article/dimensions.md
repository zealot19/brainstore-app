# business.Article.dimensions

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The catalogue item’s descriptive dimensions used in identification and logistics.

**Model context:** A product/service in the commerce catalogue, with pricing, stock, recurring billing and account mappings.

## Definition

- Display label: **Dimensions (cm)**.
- Django type: `CharField`.
- Model attribute: `dimensions`; stored value attribute: `dimensions`.
- Database column: `dimensions` in `business_article`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **40** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=40, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L227).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
dimensions = models.CharField("Dimensions (cm)", max_length=40, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
