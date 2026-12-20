# accounting.ImportBatch.period_from

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The beginning of the producer-date interval included in an accounting import batch.

**Model context:** A batch built from a producer module and date range, with duplicate fingerprint and validation report.

## Definition

- Display label: **period from**.
- Django type: `DateField`.
- Model attribute: `period_from`; stored value attribute: `period_from`.
- Database column: `period_from` in `accounting_importbatch`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L226).
- ORM reference: [filter()](../../../../apps/accounting/imports.py#L464).
- ORM reference: [create()](../../../../apps/accounting/imports.py#L522).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
period_from = models.DateField()
```

---

[How the modules communicate](../../99-intermodule-communication.md)
