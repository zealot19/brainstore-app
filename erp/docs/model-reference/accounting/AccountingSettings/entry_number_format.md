# accounting.AccountingSettings.entry_number_format

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The human-readable accounting entry numbering pattern interpreted by accounting formatting. Supported percent placeholders represent the sequence/date; see the numbering service.

**Model context:** Company accounting year, journals, numbering and posting/validation policy.

## Definition

- Display label: **Format n° opération**.
- Django type: `CharField`.
- Model attribute: `entry_number_format`; stored value attribute: `entry_number_format`.
- Database column: `entry_number_format` in `accounting_accountingsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"%n/%Y"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **30** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=30, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L30).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
entry_number_format = models.CharField("Format n° opération", max_length=30, default="%n/%Y")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
