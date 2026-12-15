# sms.SmsMessage.to_phone

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The recipient telephone number submitted to the SMS gateway.

**Model context:** One recipient’s SMS payload, queue/provider outcome and originating business reference.

## Definition

- Display label: **Téléphone**.
- Django type: `CharField`.
- Model attribute: `to_phone`; stored value attribute: `to_phone`.
- Database column: `to_phone` in `sms_smsmessage`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sms/models.py#L112).
- ORM reference: [create()](../../../../apps/sms/services.py#L67).
- ORM reference: [create()](../../../../apps/sms/services.py#L130).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
to_phone = models.CharField("Téléphone", max_length=20)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
