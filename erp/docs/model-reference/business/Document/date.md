# business.Document.date

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The business/accounting date assigned to this operation; it can differ from the technical creation timestamp.

**Model context:** A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain.

## Definition

- Display label: **Date**.
- Django type: `DateField`.
- Model attribute: `date`; stored value attribute: `date`.
- Database column: `date` in `business_document`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `django.utils.timezone.localdate` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L448).
- Model behavior: [due_date()](../../../../apps/business/models.py#L530).
- ORM reference: [filter()](../../../../apps/accounting/imports.py#L293).
- ORM reference: [filter()](../../../../apps/accounting/imports.py#L375).
- ORM reference: [filter()](../../../../apps/business/reports.py#L46).
- ORM reference: [filter()](../../../../apps/business/reports.py#L74).
- ORM reference: [filter()](../../../../apps/business/reports.py#L257).
- ORM reference: [filter()](../../../../apps/business/reports.py#L272).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
date = models.DateField("Date", default=timezone.localdate)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
