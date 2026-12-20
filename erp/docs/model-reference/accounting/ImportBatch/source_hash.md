# accounting.ImportBatch.source_hash

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The accounting import fingerprint used to detect a repeated producer/module/type/branch/date-range selection; overlap checks provide an additional control.

**Model context:** A batch built from a producer module and date range, with duplicate fingerprint and validation report.

## Definition

- Display label: **source hash**.
- Django type: `CharField`.
- Model attribute: `source_hash`; stored value attribute: `source_hash`.
- Database column: `source_hash` in `accounting_importbatch`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **64** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=64, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L232).
- ORM reference: [create()](../../../../apps/accounting/imports.py#L522).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
source_hash = models.CharField(max_length=64, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
