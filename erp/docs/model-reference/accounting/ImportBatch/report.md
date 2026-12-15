# accounting.ImportBatch.report

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The structured import/validation outcome, including counts and rejected-operation errors. This explains a PARTIAL batch without recollecting source payments.

**Model context:** A batch built from a producer module and date range, with duplicate fingerprint and validation report.

## Definition

- Display label: **report**.
- Django type: `JSONField`.
- Model attribute: `report`; stored value attribute: `report`.
- Database column: `report` in `accounting_importbatch`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.dict` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L232).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
report = models.JSONField(default=dict, blank=True, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
