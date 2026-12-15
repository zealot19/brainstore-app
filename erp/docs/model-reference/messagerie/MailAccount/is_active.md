# messagerie.MailAccount.is_active

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether this account/reference is enabled. Disabling it is different from deleting historical records.

**Model context:** A user/system mailbox connection, with encrypted credentials and synchronization/test state.

## Definition

- Display label: **Actif**.
- Django type: `BooleanField`.
- Model attribute: `is_active`; stored value attribute: `is_active`.
- Database column: `is_active` in `messagerie_mailaccount`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `true`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/messagerie/models.py#L51).
- Model behavior: [status()](../../../../apps/messagerie/models.py#L68).
- ORM reference: [filter()](../../../../apps/espace/views.py#L159).
- ORM reference: [filter()](../../../../apps/espace/views.py#L181).
- ORM reference: [filter()](../../../../apps/espace/views.py#L232).
- ORM reference: [filter()](../../../../apps/iam/services/users.py#L138).
- ORM reference: [filter()](../../../../apps/messagerie/management/commands/mail_sync.py#L11).
- ORM reference: [filter()](../../../../apps/messagerie/services/sending.py#L81).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_active = models.BooleanField("Actif", default=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
