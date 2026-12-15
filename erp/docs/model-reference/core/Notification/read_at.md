# core.Notification.read_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

When the notification/internal-recipient entry was marked read.

**Model context:** A notice addressed to one user, with a link to the record or action requiring attention.

## Definition

- Display label: **read at**.
- Django type: `DateTimeField`.
- Model attribute: `read_at`; stored value attribute: `read_at`.
- Database column: `read_at` in `core_notification`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L216).
- ORM reference: [filter()](../../../../apps/ui/context_processors.py#L64).
- ORM reference: [filter()](../../../../apps/ui/views.py#L60).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
read_at = models.DateTimeField(null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
