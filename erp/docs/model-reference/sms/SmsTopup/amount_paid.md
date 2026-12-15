# sms.SmsTopup.amount_paid

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The payment amount recorded as evidence for this application SMS-credit top-up; this field alone does not execute a provider purchase.

**Model context:** An auditable application SMS-credit top-up with before/after balance and payment reference.

## Definition

- Display label: **amount paid**.
- Django type: `PositiveIntegerField`.
- Model attribute: `amount_paid`; stored value attribute: `amount_paid`.
- Database column: `amount_paid` in `sms_smstopup`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sms/models.py#L43).
- ORM reference: [create()](../../../../apps/sms/services.py#L189).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
amount_paid = models.PositiveIntegerField(default=0)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
