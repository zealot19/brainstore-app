# business.DocumentLine.qty_returned

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The quantity already returned through linked return lines, used to prevent returning more than the eligible quantity.

**Model context:** An article/packaging quantity and price in a commercial document, with source/fulfilled/returned tracking.

## Definition

- Display label: **qty returned**.
- Django type: `DecimalField`.
- Model attribute: `qty_returned`; stored value attribute: `qty_returned`.
- Database column: `qty_returned` in `business_documentline`.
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

- [Declaration](../../../../apps/business/models.py#L554).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
qty_returned = models.DecimalField(default=D0, **Q3)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
