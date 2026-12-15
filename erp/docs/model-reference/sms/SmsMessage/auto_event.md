# sms.SmsMessage.auto_event

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The business-event identifier used to select/trace an automatic SMS template or message.

**Model context:** One recipient’s SMS payload, queue/provider outcome and originating business reference.

## Definition

- Display label: **auto event**.
- Django type: `CharField`.
- Model attribute: `auto_event`; stored value attribute: `auto_event`.
- Database column: `auto_event` in `sms_smsmessage`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"NONE"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **16** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=16, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sms/models.py#L116).
- Model behavior: [is_auto()](../../../../apps/sms/models.py#L130).
- ORM reference: [create()](../../../../apps/sms/services.py#L67).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
auto_event = models.CharField(max_length=16, default="NONE")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
