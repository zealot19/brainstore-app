# accounting.FiscalYear.snapshot

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The closing workflow’s stored account/result summary for the exercise, used to preserve closure evidence alongside generated opening/closing entries.

**Model context:** An accounting exercise with dates, open/closed state and stored closing result/snapshot.

## Definition

- Display label: **snapshot**.
- Django type: `JSONField`.
- Model attribute: `snapshot`; stored value attribute: `snapshot`.
- Database column: `snapshot` in `accounting_fiscalyear`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L82).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
snapshot = models.JSONField(null=True, blank=True, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
