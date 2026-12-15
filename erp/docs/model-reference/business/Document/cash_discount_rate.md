# business.Document.cash_discount_rate

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The cash/early-payment discount percentage applied by the document total calculation.

**Model context:** A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain.

## Definition

- Display label: **Escompte (%)**.
- Django type: `DecimalField`.
- Model attribute: `cash_discount_rate`; stored value attribute: `cash_discount_rate`.
- Database column: `cash_discount_rate` in `business_document`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"0"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **5** total digits, **2** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L458).
- ORM reference: [__init__()](../../../../apps/business/subscriptions.py#L163).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
cash_discount_rate = models.DecimalField("Escompte (%)", default=D0, **R2)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
