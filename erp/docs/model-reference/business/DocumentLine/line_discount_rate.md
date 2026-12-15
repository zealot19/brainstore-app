# business.DocumentLine.line_discount_rate

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The discount percentage applied to this commercial document line.

**Model context:** An article/packaging quantity and price in a commercial document, with source/fulfilled/returned tracking.

## Definition

- Display label: **line discount rate**.
- Django type: `DecimalField`.
- Model attribute: `line_discount_rate`; stored value attribute: `line_discount_rate`.
- Database column: `line_discount_rate` in `business_documentline`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"0"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **5** total digits, **2** decimal places.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=100, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..
- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L551).
- ORM reference: [__init__()](../../../../apps/business/documents.py#L408).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
line_discount_rate = models.DecimalField(default=D0, validators=[MinValueValidator(0), MaxValueValidator(100)], **R2)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
