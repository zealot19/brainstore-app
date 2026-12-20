# accounting.Entry.date

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The business/accounting date assigned to this operation; it can differ from the technical creation timestamp.

**Model context:** A balanced accounting entry header, manual/import/system/reversal origin and validation stamps.

## Definition

- Display label: **Date**.
- Django type: `DateField`.
- Model attribute: `date`; stored value attribute: `date`.
- Database column: `date` in `accounting_entry`.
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

- [Declaration](../../../../apps/accounting/models.py#L249).
- ORM reference: [create()](../../../../apps/accounting/services.py#L669).
- ORM reference: [create()](../../../../apps/accounting/services.py#L697).
- ORM reference: [create()](../../../../apps/accounting/services.py#L826).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
date = models.DateField("Date", default=timezone.localdate)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
