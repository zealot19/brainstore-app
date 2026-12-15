# messagerie.MailMessage.sent_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The recorded send timestamp for the message; provider submission is not proof that the recipient read it.

**Model context:** A local cache of an external mailbox message; the remote mail server remains authoritative for mailbox contents.

## Definition

- Display label: **sent at**.
- Django type: `DateTimeField`.
- Model attribute: `sent_at`; stored value attribute: `sent_at`.
- Database column: `sent_at` in `messagerie_mailmessage`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `django.utils.timezone.now` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/messagerie/models.py#L91).
- ORM reference: [update_or_create()](../../../../apps/messagerie/services/servers.py#L169).
- ORM reference: [filter()](../../../../apps/plateforme/services/maintenance.py#L42).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
sent_at = models.DateTimeField(default=timezone.now)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
