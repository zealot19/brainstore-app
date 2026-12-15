# business.Document.delivery_address

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The delivery-address snapshot/default used for commercial documents.

**Model context:** A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain.

## Definition

- Display label: **Adresse de livraison**.
- Django type: `CharField`.
- Model attribute: `delivery_address`; stored value attribute: `delivery_address`.
- Database column: `delivery_address` in `business_document`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **200** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=200, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L468).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
delivery_address = models.CharField("Adresse de livraison", max_length=200, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
