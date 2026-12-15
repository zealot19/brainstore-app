# trips.ScheduleSlot.weekdays

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A list of weekday numbers, Monday=1 through Sunday=7, on which the recurring plan generates trips.

**Model context:** A recurring, dated weekday/time plan from which individual trips can be generated.

## Definition

- Display label: **Jours**.
- Django type: `JSONField`.
- Model attribute: `weekdays`; stored value attribute: `weekdays`.
- Database column: `weekdays` in `trips_scheduleslot`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.list` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/trips/models.py#L75).
- Model behavior: [weekdays_label()](../../../../apps/trips/models.py#L88).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
weekdays = models.JSONField("Jours", default=list)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
