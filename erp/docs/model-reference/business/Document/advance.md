# business.Document.advance

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The advance payment entered while preparing the commercial document; linked advance_treasury/advance_operation trace the actual financial effect.

**Model context:** A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain.

## Definition

- Display label: **Avance**.
- Django type: `BigIntegerField`.
- Model attribute: `advance`; stored value attribute: `advance`.
- Database column: `advance` in `business_document`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L477).
- ORM reference: [filter()](../../../../apps/accounting/imports.py#L375).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
advance = models.BigIntegerField("Avance", default=0, validators=[MinValueValidator(0)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
