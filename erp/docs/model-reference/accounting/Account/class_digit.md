# accounting.Account.class_digit

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The first digit derived from the ledger account number, used to group accounts by class.

**Model context:** A general-ledger account in the number-prefix hierarchy, with opening balance and posting eligibility.

## Definition

- Display label: **Classe**.
- Django type: `CharField`.
- Model attribute: `class_digit`; stored value attribute: `class_digit`.
- Database column: `class_digit` in `accounting_account`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **1** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=1, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L101).
- Model behavior: [save()](../../../../apps/accounting/models.py#L119).
- ORM reference: [__init__()](../../../../apps/accounting/seeds.py#L269).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
class_digit = models.CharField("Classe", max_length=1, editable=False, db_index=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
