# messagerie.MailAccount.last_test_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

When the mail connection was last tested.

**Model context:** A user/system mailbox connection, with encrypted credentials and synchronization/test state.

## Definition

- Display label: **last test at**.
- Django type: `DateTimeField`.
- Model attribute: `last_test_at`; stored value attribute: `last_test_at`.
- Database column: `last_test_at` in `messagerie_mailaccount`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/messagerie/models.py#L55).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
last_test_at = models.DateTimeField(null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
