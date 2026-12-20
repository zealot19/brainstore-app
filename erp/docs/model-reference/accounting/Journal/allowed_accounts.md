# accounting.Journal.allowed_accounts

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Comma-separated ledger account numbers/prefixes accepted by this journal/template flow. This text restricts account selection; it is not a list of Account foreign keys.

**Model context:** An accounting journal with posting mode, permitted account prefixes, voucher numbering and authorized managers.

## Definition

- Display label: **Comptes de contrepartie**.
- Django type: `CharField`.
- Model attribute: `allowed_accounts`; stored value attribute: `allowed_accounts`.
- Database column: `allowed_accounts` in `accounting_journal`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **200** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=200, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L138).
- Model behavior: [prefixes()](../../../../apps/accounting/models.py#L155).
- ORM reference: [get_or_create()](../../../../apps/accounting/seeds.py#L282).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
allowed_accounts = models.CharField("Comptes de contrepartie", max_length=200, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
