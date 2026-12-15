# sms.SmsMessage.provider_message_id

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The external SMS gateway’s returned message identifier used for provider tracing.

**Model context:** One recipient’s SMS payload, queue/provider outcome and originating business reference.

## Definition

- Display label: **provider message id**.
- Django type: `CharField`.
- Model attribute: `provider_message_id`; stored value attribute: `provider_message_id`.
- Database column: `provider_message_id` in `sms_smsmessage`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **80** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=80, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sms/models.py#L119).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
provider_message_id = models.CharField(max_length=80, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
