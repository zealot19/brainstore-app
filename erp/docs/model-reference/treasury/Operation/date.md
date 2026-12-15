# treasury.Operation.date

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The business/accounting date assigned to this operation; it can differ from the technical creation timestamp.

**Model context:** The shared validated treasury movement journal for expenses, receipts and transfers, including producer/reversal links.

## Definition

- Display label: **Date**.
- Django type: `DateField`.
- Model attribute: `date`; stored value attribute: `date`.
- Database column: `date` in `treasury_operation`.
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

- [Declaration](../../../../apps/treasury/models.py#L163).
- ORM reference: [filter()](../../../../apps/business/payments.py#L338).
- ORM reference: [filter()](../../../../apps/business/reconciliation.py#L84).
- ORM reference: [filter()](../../../../apps/business/reports.py#L136).
- ORM reference: [filter()](../../../../apps/stats/reports.py#L89).
- ORM reference: [filter()](../../../../apps/stats/reports.py#L114).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
date = models.DateField("Date", default=timezone.localdate)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
