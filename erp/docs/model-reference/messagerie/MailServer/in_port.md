# messagerie.MailServer.in_port

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The incoming-mail server port, interpreted with the configured protocol and TLS mode.

**Model context:** Incoming and outgoing mail server settings shared by company mail accounts.

## Definition

- Display label: **Port**.
- Django type: `PositiveIntegerField`.
- Model attribute: `in_port`; stored value attribute: `in_port`.
- Database column: `in_port` in `messagerie_mailserver`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `993`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=1, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=65535, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/messagerie/models.py#L25).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
in_port = models.PositiveIntegerField("Port", default=993, validators=PORT)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
