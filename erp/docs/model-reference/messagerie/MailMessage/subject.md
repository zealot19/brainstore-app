# messagerie.MailMessage.subject

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The short subject/heading of the message or explanation request.

**Model context:** A local cache of an external mailbox message; the remote mail server remains authoritative for mailbox contents.

## Definition

- Display label: **subject**.
- Django type: `CharField`.
- Model attribute: `subject`; stored value attribute: `subject`.
- Database column: `subject` in `messagerie_mailmessage`.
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

- [Declaration](../../../../apps/messagerie/models.py#L90).
- ORM reference: [create()](../../../../apps/messagerie/services/sending.py#L41).
- ORM reference: [create()](../../../../apps/messagerie/services/sending.py#L48).
- ORM reference: [update_or_create()](../../../../apps/messagerie/services/servers.py#L169).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
subject = models.CharField(max_length=255, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
