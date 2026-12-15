# sms.SmsTopup.balance_before

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The application SMS-credit balance captured immediately before the top-up.

**Model context:** An auditable application SMS-credit top-up with before/after balance and payment reference.

## Definition

- Display label: **balance before**.
- Django type: `IntegerField`.
- Model attribute: `balance_before`; stored value attribute: `balance_before`.
- Database column: `balance_before` in `sms_smstopup`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=-9223372036854775808, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sms/models.py#L40).
- ORM reference: [create()](../../../../apps/sms/services.py#L189).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
balance_before = models.IntegerField()
```

---

[How the modules communicate](../../99-intermodule-communication.md)
