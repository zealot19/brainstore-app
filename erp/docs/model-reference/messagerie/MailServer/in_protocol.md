# messagerie.MailServer.in_protocol

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Selects IMAP or POP for incoming-mail retrieval.

**Model context:** Incoming and outgoing mail server settings shared by company mail accounts.

## Definition

- Display label: **Protocole**.
- Django type: `CharField`.
- Model attribute: `in_protocol`; stored value attribute: `in_protocol`.
- Database column: `in_protocol` in `messagerie_mailserver`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"IMAP"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **5** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| IMAP | IMAP |
| POP | POP |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=5, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/messagerie/models.py#L23).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
in_protocol = models.CharField("Protocole", max_length=5, choices=PROTOCOLS, default="IMAP")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
