# accounting.EntryTemplateLine.allowed_accounts

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Comma-separated ledger account numbers/prefixes accepted by this journal/template flow. This text restricts account selection; it is not a list of Account foreign keys.

**Model context:** One expected debit/credit/balancing flow in an entry template, with allowed account prefixes.

## Definition

- Display label: **Comptes autorisés**.
- Django type: `CharField`.
- Model attribute: `allowed_accounts`; stored value attribute: `allowed_accounts`.
- Database column: `allowed_accounts` in `accounting_entrytemplateline`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **200** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=200, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L201).
- Model behavior: [prefixes()](../../../../apps/accounting/models.py#L210).
- ORM reference: [create()](../../../../apps/accounting/seeds.py#L292).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
allowed_accounts = models.CharField("Comptes autorisés", max_length=200)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
