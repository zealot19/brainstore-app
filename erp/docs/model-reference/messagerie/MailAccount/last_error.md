# messagerie.MailAccount.last_error

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The most recently recorded service/connection/worker error.

**Model context:** A user/system mailbox connection, with encrypted credentials and synchronization/test state.

## Definition

- Display label: **last error**.
- Django type: `TextField`.
- Model attribute: `last_error`; stored value attribute: `last_error`.
- Database column: `last_error` in `messagerie_mailaccount`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/messagerie/models.py#L56).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
last_error = models.TextField(blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
