# business.Document.transport_fee

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The commercial document’s additional transport charge included by its total calculation.

**Model context:** A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain.

## Definition

- Display label: **Frais de transport**.
- Django type: `BigIntegerField`.
- Model attribute: `transport_fee`; stored value attribute: `transport_fee`.
- Database column: `transport_fee` in `business_document`.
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

- [Declaration](../../../../apps/business/models.py#L463).
- ORM reference: [__init__()](../../../../apps/business/subscriptions.py#L192).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
transport_fee = models.BigIntegerField("Frais de transport", default=0, validators=[MinValueValidator(0)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
