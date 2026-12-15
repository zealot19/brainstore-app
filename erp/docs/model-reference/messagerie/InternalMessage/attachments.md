# messagerie.InternalMessage.attachments

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The uploaded attachment records associated with this internal message. A stored relation does not imply every compose/send path implements attachment transmission.

**Model context:** A message/draft inside the application, distinct from SMTP/IMAP mail.

## Definition

- Display label: **attachments**.
- Django type: `ManyToManyField`.
- Model attribute: `attachments`; stored value attribute: `attachments`.
- Storage: association rows in the intermediate table, not a scalar column on the owner.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- SQL nullability on the owner: not applicable to this many-to-many association.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- For a many-to-many field, blank controls selection validation; null/column flags do not represent a nullable column on the owner table.

## Relationship

- Target: [core.Attachment](../../core/Attachment/README.md).
- Cardinality: **many to many**.
- Reverse accessor configuration: `"_messagerie_internalmessage_attachments_+"` (`+` suppresses a reverse accessor).
- Intermediate model: [messagerie.InternalMessage_attachments](../InternalMessage_attachments/README.md).

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/messagerie/models.py#L118).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
attachments = models.ManyToManyField("core.Attachment", blank=True, related_name="+")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
