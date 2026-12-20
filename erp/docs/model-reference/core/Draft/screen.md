# core.Draft.screen

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The screen identifier to which an unfinished user form draft belongs.

**Model context:** A user’s unfinished form data for a screen, separate from a saved business record.

## Definition

- Display label: **screen**.
- Django type: `CharField`.
- Model attribute: `screen`; stored value attribute: `screen`.
- Database column: `screen` in `core_draft`.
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

- [Declaration](../../../../apps/core/models.py#L250).
- ORM reference: [get_or_create()](../../../../apps/business/pos_recovery.py#L26).
- ORM reference: [filter()](../../../../apps/business/pos_recovery.py#L51).
- ORM reference: [filter()](../../../../apps/business/subscriptions.py#L220).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
screen = models.CharField(max_length=60)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
