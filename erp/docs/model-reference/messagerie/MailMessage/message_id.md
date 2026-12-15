# messagerie.MailMessage.message_id

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The external email Message-ID header, used for message identification separately from the mailbox UID.

**Model context:** A local cache of an external mailbox message; the remote mail server remains authoritative for mailbox contents.

## Definition

- Display label: **message id**.
- Django type: `CharField`.
- Model attribute: `message_id`; stored value attribute: `message_id`.
- Database column: `message_id` in `messagerie_mailmessage`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **255** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=255, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/messagerie/models.py#L85).
- ORM reference: [update_or_create()](../../../../apps/messagerie/services/servers.py#L169).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
message_id = models.CharField(max_length=255, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
