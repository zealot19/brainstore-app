# transport.OperationType.gl_account

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A general-ledger account number/prefix supplied to accounting integration. It is text, not a database foreign key to accounting.Account.

**Model context:** A classified treasury expense/receipt type with default amount and ledger-account mapping.

## Definition

- Display label: **Compte**.
- Django type: `CharField`.
- Model attribute: `gl_account`; stored value attribute: `gl_account`.
- Database column: `gl_account` in `transport_operationtype`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L232).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
gl_account = models.CharField("Compte", max_length=20, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
