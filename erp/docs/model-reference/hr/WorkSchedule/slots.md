# hr.WorkSchedule.slots

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The weekly daily time-slot mapping, with local intervals such as 08h00-12h00. It supplies the detailed working pattern in addition to weekly_hours.

**Model context:** A weekly work-hour pattern, including daily time slots and night-work classification.

## Definition

- Display label: **Horaires**.
- Django type: `JSONField`.
- Model attribute: `slots`; stored value attribute: `slots`.
- Database column: `slots` in `hr_workschedule`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.dict` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

**Source help text:** {1..7: ['08h00-12h00', …]} — 4 plages par jour au plus

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L160).
- ORM reference: [get_or_create()](../../../../apps/hr/seeds.py#L145).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
slots = models.JSONField("Horaires", default=dict, blank=True,
                             help_text="{1..7: ['08h00-12h00', …]} — 4 plages par jour au plus")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
