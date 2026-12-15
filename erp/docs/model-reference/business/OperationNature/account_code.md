# business.OperationNature.account_code

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The general-ledger account number/prefix for this partner/category in accounting imports; it is stored as text rather than an Account foreign key.

**Model context:** A category/account/default for commercial miscellaneous operations.

## Definition

- Display label: **Compte comptable**.
- Django type: `CharField`.
- Model attribute: `account_code`; stored value attribute: `account_code`.
- Database column: `account_code` in `business_operationnature`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L637).
- ORM reference: [get_or_create()](../../../../apps/business/seeds.py#L37).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
account_code = models.CharField("Compte comptable", max_length=12, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
