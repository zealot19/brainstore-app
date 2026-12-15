# espace.Task.reminder_sent_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

When a calendar-task reminder was last recorded as sent, used to avoid repeating the same reminder.

**Model context:** A personal dated calendar task or reusable task template, with completion/reminder state.

## Definition

- Display label: **reminder sent at**.
- Django type: `DateTimeField`.
- Model attribute: `reminder_sent_at`; stored value attribute: `reminder_sent_at`.
- Database column: `reminder_sent_at` in `espace_task`.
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

- [Declaration](../../../../apps/espace/models.py#L33).
- ORM reference: [filter()](../../../../apps/espace/services.py#L38).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
reminder_sent_at = models.DateTimeField(null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
