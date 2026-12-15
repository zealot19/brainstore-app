# messagerie.MailServer.out_kind

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured outgoing-mail transport type, such as SMTP.

**Model context:** Incoming and outgoing mail server settings shared by company mail accounts.

## Definition

- Display label: **Type de serveur**.
- Django type: `CharField`.
- Model attribute: `out_kind`; stored value attribute: `out_kind`.
- Database column: `out_kind` in `messagerie_mailserver`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"SMTP"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| SMTP | Serveur SMTP |
| PHP_MAIL | Fonction mail |
| SENDMAIL | Sendmail |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/messagerie/models.py#L27).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
out_kind = models.CharField("Type de serveur", max_length=10, choices=OUT_KINDS, default="SMTP")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
