# messagerie.InternalMessage.sender

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The application user composing/sending this internal message.

**Model context:** A message/draft inside the application, distinct from SMTP/IMAP mail.

## Definition

- Display label: **sender**.
- Django type: `ForeignKey`.
- Model attribute: `sender`; stored value attribute: `sender_id`.
- Database column: `sender_id` in `messagerie_internalmessage`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [iam.User](../../iam/User/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"sent_internal"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/messagerie/models.py#L113).
- ORM reference: [filter()](../../../../apps/espace/views.py#L93).
- ORM reference: [filter()](../../../../apps/espace/views.py#L205).
- ORM reference: [create()](../../../../apps/messagerie/services/sending.py#L68).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
sender = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="sent_internal")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
