# messagerie.MailAccount.server

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this messagerie.MailAccount record to its associated Serveur de messagerie (messagerie.MailServer). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A user/system mailbox connection, with encrypted credentials and synchronization/test state.

## Definition

- Display label: **Serveur**.
- Django type: `ForeignKey`.
- Model attribute: `server`; stored value attribute: `server_id`.
- Database column: `server_id` in `messagerie_mailaccount`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [messagerie.MailServer](../MailServer/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"accounts"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/messagerie/models.py#L47).
- ORM reference: [filter()](../../../../apps/messagerie/management/commands/mail_sync.py#L11).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
server = models.ForeignKey(MailServer, on_delete=models.PROTECT, related_name="accounts", verbose_name="Serveur")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
