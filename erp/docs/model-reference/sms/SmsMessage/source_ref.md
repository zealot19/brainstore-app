# sms.SmsMessage.source_ref

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A producer-supplied business reference used to trace the originating transaction. It is a text reference, not an enforced relationship.

**Model context:** One recipient’s SMS payload, queue/provider outcome and originating business reference.

## Definition

- Display label: **source ref**.
- Django type: `CharField`.
- Model attribute: `source_ref`; stored value attribute: `source_ref`.
- Database column: `source_ref` in `sms_smsmessage`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **60** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=60, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sms/models.py#L117).
- ORM reference: [create()](../../../../apps/sms/services.py#L67).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
source_ref = models.CharField(max_length=60, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
