# messagerie.MailServer.out_port

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The outgoing-mail server port.

**Model context:** Incoming and outgoing mail server settings shared by company mail accounts.

## Definition

- Display label: **Port**.
- Django type: `PositiveIntegerField`.
- Model attribute: `out_port`; stored value attribute: `out_port`.
- Database column: `out_port` in `messagerie_mailserver`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `465`.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=1, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=65535, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/messagerie/models.py#L29).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
out_port = models.PositiveIntegerField("Port", default=465, null=True, blank=True, validators=PORT)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
