# sms.SmsMessage.to_name

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The addressee’s display name recorded on the individual SMS.

**Model context:** One recipient’s SMS payload, queue/provider outcome and originating business reference.

## Definition

- Display label: **Destinataire**.
- Django type: `CharField`.
- Model attribute: `to_name`; stored value attribute: `to_name`.
- Database column: `to_name` in `sms_smsmessage`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **160** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=160, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sms/models.py#L113).
- ORM reference: [create()](../../../../apps/sms/services.py#L67).
- ORM reference: [create()](../../../../apps/sms/services.py#L130).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
to_name = models.CharField("Destinataire", max_length=160, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
