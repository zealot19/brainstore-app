# core.NumberSequence.prefix

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The text prepended to numbers allocated by the sequence.

**Model context:** An instance-local sequence used to allocate human-readable business numbers.

## Definition

- Display label: **prefix**.
- Django type: `CharField`.
- Model attribute: `prefix`; stored value attribute: `prefix`.
- Database column: `prefix` in `core_numbersequence`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L191).
- ORM reference: [get_or_create()](../../../../apps/accounting/services.py#L106).
- ORM reference: [get_or_create()](../../../../apps/business/services.py#L76).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
prefix = models.CharField(max_length=20, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
