# accounting.AccountingSettings.require_balance

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Compatibility/settings flag for balanced posting. The current entry validation and model guards require equal debit/credit and at least two lines; turning off a stored flag is not a safe bypass.

**Model context:** Company accounting year, journals, numbering and posting/validation policy.

## Definition

- Display label: **Équilibre débit = crédit obligatoire pour valider**.
- Django type: `BooleanField`.
- Model attribute: `require_balance`; stored value attribute: `require_balance`.
- Database column: `require_balance` in `accounting_accountingsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `true`.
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
require_balance = models.BooleanField("Équilibre débit = crédit obligatoire pour valider", default=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
