# business.Document.reference_date

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The subscription’s anchor date used to align generated billing periods.

**Model context:** A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain.

## Definition

- Display label: **Date de référence**.
- Django type: `DateField`.
- Model attribute: `reference_date`; stored value attribute: `reference_date`.
- Database column: `reference_date` in `business_document`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L500).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
reference_date = models.DateField("Date de référence", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
