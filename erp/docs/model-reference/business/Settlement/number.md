# business.Settlement.number

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The human-readable business/document reference used for lookup and printed evidence. It is separate from the database primary key.

**Model context:** A customer/supplier receipt/payment or credit/deposit treatment linked to shared treasury movements.

## Definition

- Display label: **N° reçu / bordereau**.
- Django type: `CharField`.
- Model attribute: `number`; stored value attribute: `number`.
- Database column: `number` in `business_settlement`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **30** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=30, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L587).
- Model behavior: [__str__()](../../../../apps/business/models.py#L618).
- ORM reference: [filter()](../../../../apps/business/payments.py#L174).
- ORM reference: [filter()](../../../../apps/business/payments.py#L177).
- ORM reference: [create()](../../../../apps/business/payments.py#L179).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
number = models.CharField("N° reçu / bordereau", max_length=30, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
