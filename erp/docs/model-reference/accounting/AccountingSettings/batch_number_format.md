# accounting.AccountingSettings.batch_number_format

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The human-readable accounting import batch numbering pattern interpreted by accounting formatting. Supported percent placeholders represent the sequence/date; see the numbering service.

**Model context:** Company accounting year, journals, numbering and posting/validation policy.

## Definition

- Display label: **Format n° transaction**.
- Django type: `CharField`.
- Model attribute: `batch_number_format`; stored value attribute: `batch_number_format`.
- Database column: `batch_number_format` in `accounting_accountingsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"%y%m%d-%H%M%S"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **30** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=30, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L33).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
batch_number_format = models.CharField("Format n° transaction", max_length=30, default="%y%m%d-%H%M%S")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
