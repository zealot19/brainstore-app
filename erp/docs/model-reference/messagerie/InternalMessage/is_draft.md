# messagerie.InternalMessage.is_draft

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether the internal message is still a draft rather than a sent message.

**Model context:** A message/draft inside the application, distinct from SMTP/IMAP mail.

## Definition

- Display label: **is draft**.
- Django type: `BooleanField`.
- Model attribute: `is_draft`; stored value attribute: `is_draft`.
- Database column: `is_draft` in `messagerie_internalmessage`.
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

- [Declaration](../../../../apps/messagerie/models.py#L117).
- ORM reference: [filter()](../../../../apps/espace/views.py#L93).
- ORM reference: [filter()](../../../../apps/espace/views.py#L205).
- ORM reference: [create()](../../../../apps/messagerie/services/sending.py#L68).
- ORM reference: [filter()](../../../../apps/plateforme/services/maintenance.py#L44).
- ORM reference: [filter()](../../../../apps/plateforme/services/maintenance.py#L53).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_draft = models.BooleanField(default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
