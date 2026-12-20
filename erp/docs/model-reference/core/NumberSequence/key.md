# core.NumberSequence.key

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A named configuration/preference/sequence identifier. The owning model’s unique constraint defines whether it is per user, company or object type.

**Model context:** An instance-local sequence used to allocate human-readable business numbers.

## Definition

- Display label: **key**.
- Django type: `CharField`.
- Model attribute: `key`; stored value attribute: `key`.
- Database column: `key` in `core_numbersequence`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **60** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=60, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L190).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L97).
- ORM reference: [get_or_create()](../../../../apps/accounting/services.py#L106).
- ORM reference: [filter()](../../../../apps/business/services.py#L70).
- ORM reference: [get_or_create()](../../../../apps/business/services.py#L76).
- ORM reference: [filter()](../../../../apps/business/services.py#L85).
- ORM reference: [filter()](../../../../apps/transport/services.py#L64).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
key = models.CharField(max_length=60)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
