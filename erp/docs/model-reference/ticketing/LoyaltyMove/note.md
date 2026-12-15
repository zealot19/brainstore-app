# ticketing.LoyaltyMove.note

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A short contextual note recorded with this event or action.

**Model context:** A signed points adjustment with its reason and optional originating ticket.

## Definition

- Display label: **note**.
- Django type: `CharField`.
- Model attribute: `note`; stored value attribute: `note`.
- Database column: `note` in `ticketing_loyaltymove`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **200** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=200, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/ticketing/models.py#L45).
- ORM reference: [create()](../../../../apps/ticketing/services.py#L58).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
note = models.CharField(max_length=200, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
