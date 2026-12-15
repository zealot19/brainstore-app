# core.Notification.link

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The application URL opened when the user follows a notification.

**Model context:** A notice addressed to one user, with a link to the record or action requiring attention.

## Definition

- Display label: **link**.
- Django type: `CharField`.
- Model attribute: `link`; stored value attribute: `link`.
- Database column: `link` in `core_notification`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **255** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=255, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L214).
- ORM reference: [__init__()](../../../../apps/core/services/notifications.py#L7).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
link = models.CharField(max_length=255, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
