# accounting.AccountingSettings.account_loss

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured ledger account number used to close a loss-making exercise.

**Model context:** Company accounting year, journals, numbering and posting/validation policy.

## Definition

- Display label: **Résultat : perte**.
- Django type: `CharField`.
- Model attribute: `account_loss`; stored value attribute: `account_loss`.
- Database column: `account_loss` in `accounting_accountingsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"139"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L42).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
account_loss = models.CharField("Résultat : perte", max_length=12, default="139")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
