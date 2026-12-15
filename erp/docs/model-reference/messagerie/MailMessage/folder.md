# messagerie.MailMessage.folder

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The remote mailbox folder identifier/name used with UID to distinguish cached messages.

**Model context:** A local cache of an external mailbox message; the remote mail server remains authoritative for mailbox contents.

## Definition

- Display label: **folder**.
- Django type: `CharField`.
- Model attribute: `folder`; stored value attribute: `folder`.
- Database column: `folder` in `messagerie_mailmessage`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"INBOX"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| INBOX | Réception |
| SENT | Envoyés |
| DRAFTS | Brouillons |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/messagerie/models.py#L83).
- ORM reference: [filter()](../../../../apps/espace/views.py#L26).
- ORM reference: [filter()](../../../../apps/espace/views.py#L78).
- ORM reference: [filter()](../../../../apps/espace/views.py#L155).
- ORM reference: [filter()](../../../../apps/espace/views.py#L203).
- ORM reference: [create()](../../../../apps/messagerie/services/sending.py#L41).
- ORM reference: [create()](../../../../apps/messagerie/services/sending.py#L48).
- ORM reference: [update_or_create()](../../../../apps/messagerie/services/servers.py#L169).
- ORM reference: [filter()](../../../../apps/plateforme/services/maintenance.py#L42).
- 1 further located references are listed in `usage.json`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
folder = models.CharField(max_length=20, choices=FOLDERS, default="INBOX")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
