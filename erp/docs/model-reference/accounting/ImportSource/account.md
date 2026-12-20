# accounting.ImportSource.account

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The destination ledger account number/prefix mapped to a producer code. It is text resolved against the chart of accounts during import.

**Model context:** A producer-source-code-to-ledger-account mapping used when importing other modules.

## Definition

- Display label: **Compte**.
- Django type: `CharField`.
- Model attribute: `account`; stored value attribute: `account`.
- Database column: `account` in `accounting_importsource`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L365).
- Model behavior: [__str__()](../../../../apps/accounting/models.py#L371).
- ORM reference: [get_or_create()](../../../../apps/accounting/imports.py#L76).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
account = models.CharField("Compte", max_length=12)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
