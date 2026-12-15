# messagerie.MailMessage.seen

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The locally cached read/seen flag of an external mailbox message.

**Model context:** A local cache of an external mailbox message; the remote mail server remains authoritative for mailbox contents.

## Definition

- Display label: **seen**.
- Django type: `BooleanField`.
- Model attribute: `seen`; stored value attribute: `seen`.
- Database column: `seen` in `messagerie_mailmessage`.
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

- [Declaration](../../../../apps/messagerie/models.py#L92).
- ORM reference: [filter()](../../../../apps/espace/views.py#L26).
- ORM reference: [filter()](../../../../apps/espace/views.py#L155).
- ORM reference: [create()](../../../../apps/messagerie/services/sending.py#L41).
- ORM reference: [create()](../../../../apps/messagerie/services/sending.py#L48).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
seen = models.BooleanField(default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
