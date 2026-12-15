# core.Notification.title

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A short title used to identify this task/message/training/shift. Person/account civility fields use the model-specific explanation below.

**Model context:** A notice addressed to one user, with a link to the record or action requiring attention.

## Definition

- Display label: **title**.
- Django type: `CharField`.
- Model attribute: `title`; stored value attribute: `title`.
- Database column: `title` in `core_notification`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **160** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=160, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L212).
- ORM reference: [__init__()](../../../../apps/core/services/notifications.py#L7).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
title = models.CharField(max_length=160)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
