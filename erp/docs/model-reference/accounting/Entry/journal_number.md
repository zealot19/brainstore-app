# accounting.Entry.journal_number

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The journal/year voucher number assigned through validation, distinct from the global accounting entry number.

**Model context:** A balanced accounting entry header, manual/import/system/reversal origin and validation stamps.

## Definition

- Display label: **N° de pièce**.
- Django type: `CharField`.
- Model attribute: `journal_number`; stored value attribute: `journal_number`.
- Database column: `journal_number` in `accounting_entry`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **30** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=30, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L246).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
journal_number = models.CharField("N° de pièce", max_length=30, blank=True, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
