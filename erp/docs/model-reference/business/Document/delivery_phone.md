# business.Document.delivery_phone

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The delivery contact’s telephone number.

**Model context:** A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain.

## Definition

- Display label: **Téléphone**.
- Django type: `CharField`.
- Model attribute: `delivery_phone`; stored value attribute: `delivery_phone`.
- Database column: `delivery_phone` in `business_document`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L469).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
delivery_phone = models.CharField("Téléphone", max_length=20, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
