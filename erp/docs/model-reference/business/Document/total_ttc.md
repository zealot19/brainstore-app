# business.Document.total_ttc

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The calculated commercial document total including applicable taxes/charges, before considering payments already allocated.

**Model context:** A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain.

## Definition

- Display label: **total ttc**.
- Django type: `BigIntegerField`.
- Model attribute: `total_ttc`; stored value attribute: `total_ttc`.
- Database column: `total_ttc` in `business_document`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=-9223372036854775808, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L513).
- Model behavior: [rest()](../../../../apps/business/models.py#L526).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
total_ttc = models.BigIntegerField(default=0, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
