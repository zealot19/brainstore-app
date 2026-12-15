# sms.SmsMessage.segments

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The SMS segment count used for credit accounting; one displayed message can consume multiple segments.

**Model context:** One recipient’s SMS payload, queue/provider outcome and originating business reference.

## Definition

- Display label: **SMS**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `segments`; stored value attribute: `segments`.
- Database column: `segments` in `sms_smsmessage`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `1`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sms/models.py#L115).
- ORM reference: [create()](../../../../apps/sms/services.py#L67).
- ORM reference: [create()](../../../../apps/sms/services.py#L130).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
segments = models.PositiveSmallIntegerField("SMS", default=1)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
