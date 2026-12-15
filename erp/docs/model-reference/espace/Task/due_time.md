# espace.Task.due_time

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The planned local time of the calendar task, separate from its due date.

**Model context:** A personal dated calendar task or reusable task template, with completion/reminder state.

## Definition

- Display label: **Heure**.
- Django type: `TimeField`.
- Model attribute: `due_time`; stored value attribute: `due_time`.
- Database column: `due_time` in `espace_task`.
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

- [Declaration](../../../../apps/espace/models.py#L28).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
due_time = models.TimeField("Heure", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
