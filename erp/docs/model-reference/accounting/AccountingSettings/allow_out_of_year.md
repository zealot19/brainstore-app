# accounting.AccountingSettings.allow_out_of_year

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Configured permission for dates outside the normal open-exercise selection policy, subject to accounting service checks.

**Model context:** Company accounting year, journals, numbering and posting/validation policy.

## Definition

- Display label: **Autoriser une date hors exercice ouvert**.
- Django type: `BooleanField`.
- Model attribute: `allow_out_of_year`; stored value attribute: `allow_out_of_year`.
- Database column: `allow_out_of_year` in `accounting_accountingsettings`.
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

- [Declaration](../../../../apps/accounting/models.py#L37).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
allow_out_of_year = models.BooleanField("Autoriser une date hors exercice ouvert", default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
