# hr.ExpenseType.gl_account

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A general-ledger account number/prefix supplied to accounting integration. It is text, not a database foreign key to accounting.Account.

**Model context:** An HR payment category and its accounting mapping.

## Definition

- Display label: **Compte comptable**.
- Django type: `CharField`.
- Model attribute: `gl_account`; stored value attribute: `gl_account`.
- Database column: `gl_account` in `hr_expensetype`.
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

- [Declaration](../../../../apps/hr/models.py#L243).
- ORM reference: [get_or_create()](../../../../apps/hr/seeds.py#L120).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
gl_account = models.CharField("Compte comptable", max_length=12)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
