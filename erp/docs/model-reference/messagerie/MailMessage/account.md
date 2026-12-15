# messagerie.MailMessage.account

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The actual ledger Account posted by this entry line, subject to posting eligibility and journal/template restrictions.

**Model context:** A local cache of an external mailbox message; the remote mail server remains authoritative for mailbox contents.

## Definition

- Display label: **account**.
- Django type: `ForeignKey`.
- Model attribute: `account`; stored value attribute: `account_id`.
- Database column: `account_id` in `messagerie_mailmessage`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [messagerie.MailAccount](../MailAccount/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"messages"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/messagerie/models.py#L82).
- ORM reference: [filter()](../../../../apps/espace/views.py#L26).
- ORM reference: [filter()](../../../../apps/espace/views.py#L62).
- ORM reference: [filter()](../../../../apps/espace/views.py#L78).
- ORM reference: [filter()](../../../../apps/espace/views.py#L111).
- ORM reference: [filter()](../../../../apps/espace/views.py#L155).
- ORM reference: [filter()](../../../../apps/espace/views.py#L203).
- ORM reference: [filter()](../../../../apps/espace/views.py#L213).
- ORM reference: [create()](../../../../apps/messagerie/services/sending.py#L41).
- 4 further located references are listed in `usage.json`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
account = models.ForeignKey(MailAccount, on_delete=models.CASCADE, related_name="messages")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
