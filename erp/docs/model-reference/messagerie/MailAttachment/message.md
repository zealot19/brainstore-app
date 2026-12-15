# messagerie.MailAttachment.message

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this messagerie.MailAttachment record to its associated mail message (messagerie.MailMessage). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A file belonging to a cached external email message.

## Definition

- Display label: **message**.
- Django type: `ForeignKey`.
- Model attribute: `message`; stored value attribute: `message_id`.
- Database column: `message_id` in `messagerie_mailattachment`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [messagerie.MailMessage](../MailMessage/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"attachments"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/messagerie/models.py#L103).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
message = models.ForeignKey(MailMessage, on_delete=models.CASCADE, related_name="attachments")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
