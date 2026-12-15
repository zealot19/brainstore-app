# messagerie.MailMessage.has_attachments

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Cached indication that an external email contains attachments; attachment rows/files are stored separately.

**Model context:** A local cache of an external mailbox message; the remote mail server remains authoritative for mailbox contents.

## Definition

- Display label: **has attachments**.
- Django type: `BooleanField`.
- Model attribute: `has_attachments`; stored value attribute: `has_attachments`.
- Database column: `has_attachments` in `messagerie_mailmessage`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/messagerie/models.py#L93).
- ORM reference: [create()](../../../../apps/messagerie/services/sending.py#L41).
- ORM reference: [update_or_create()](../../../../apps/messagerie/services/servers.py#L169).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
has_attachments = models.BooleanField(default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
