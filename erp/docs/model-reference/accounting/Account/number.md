# accounting.Account.number

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The human-readable business/document reference used for lookup and printed evidence. It is separate from the database primary key.

**Model context:** A general-ledger account in the number-prefix hierarchy, with opening balance and posting eligibility.

## Definition

- Display label: **Numéro de compte**.
- Django type: `CharField`.
- Model attribute: `number`; stored value attribute: `number`.
- Database column: `number` in `accounting_account`.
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

- [Declaration](../../../../apps/accounting/models.py#L98).
- Model behavior: [__str__()](../../../../apps/accounting/models.py#L115).
- Model behavior: [save()](../../../../apps/accounting/models.py#L118).
- Model behavior: [level_label()](../../../../apps/accounting/models.py#L123).
- ORM reference: [filter()](../../../../apps/accounting/forms.py#L87).
- ORM reference: [filter()](../../../../apps/accounting/forms.py#L151).
- ORM reference: [filter()](../../../../apps/accounting/reports.py#L124).
- ORM reference: [filter()](../../../../apps/accounting/screens.py#L216).
- ORM reference: [filter()](../../../../apps/accounting/screens.py#L504).
- ORM reference: [__init__()](../../../../apps/accounting/seeds.py#L269).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L231).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L235).
- 9 further located references are listed in `usage.json`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
number = models.CharField("Numéro de compte", max_length=12)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
