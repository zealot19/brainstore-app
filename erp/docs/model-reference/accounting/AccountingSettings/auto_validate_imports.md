# accounting.AccountingSettings.auto_validate_imports

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Requests validation after import creation; individual rejected entries can leave the batch partially validated.

**Model context:** Company accounting year, journals, numbering and posting/validation policy.

## Definition

- Display label: **Valider automatiquement les écritures importées**.
- Django type: `BooleanField`.
- Model attribute: `auto_validate_imports`; stored value attribute: `auto_validate_imports`.
- Database column: `auto_validate_imports` in `accounting_accountingsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L40).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
auto_validate_imports = models.BooleanField("Valider automatiquement les écritures importées", default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
