# business.Document.external_number

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The number supplied by the customer/supplier on the external document, distinct from the ERP’s internal document number.

**Model context:** A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain.

## Definition

- Display label: **N° du fournisseur**.
- Django type: `CharField`.
- Model attribute: `external_number`; stored value attribute: `external_number`.
- Database column: `external_number` in `business_document`.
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

- [Declaration](../../../../apps/business/models.py#L447).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
external_number = models.CharField("N° du fournisseur", max_length=40, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
