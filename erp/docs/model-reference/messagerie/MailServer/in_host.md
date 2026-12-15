# messagerie.MailServer.in_host

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The incoming-mail server hostname.

**Model context:** Incoming and outgoing mail server settings shared by company mail accounts.

## Definition

- Display label: **Serveur**.
- Django type: `CharField`.
- Model attribute: `in_host`; stored value attribute: `in_host`.
- Database column: `in_host` in `messagerie_mailserver`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **120** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=120, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/messagerie/models.py#L24).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
in_host = models.CharField("Serveur", max_length=120)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
