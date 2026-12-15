# sms.SmsMessage.is_deleted

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The SMS-history logical-deletion marker. This model does not inherit BaseModel’s filtered manager, so consumers must apply the appropriate visibility filter.

**Model context:** One recipient’s SMS payload, queue/provider outcome and originating business reference.

## Definition

- Display label: **is deleted**.
- Django type: `BooleanField`.
- Model attribute: `is_deleted`; stored value attribute: `is_deleted`.
- Database column: `is_deleted` in `sms_smsmessage`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sms/models.py#L124).
- ORM reference: [filter()](../../../../apps/sms/screens.py#L37).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_deleted = models.BooleanField(default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
