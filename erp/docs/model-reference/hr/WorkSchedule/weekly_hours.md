# hr.WorkSchedule.weekly_hours

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The schedule’s reference weekly work-hour quantity used in HR/work-pattern context.

**Model context:** A weekly work-hour pattern, including daily time slots and night-work classification.

## Definition

- Display label: **Heures normales / semaine**.
- Django type: `DecimalField`.
- Model attribute: `weekly_hours`; stored value attribute: `weekly_hours`.
- Database column: `weekly_hours` in `hr_workschedule`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `40`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **5** total digits, **2** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L157).
- ORM reference: [get_or_create()](../../../../apps/hr/seeds.py#L145).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
weekly_hours = models.DecimalField("Heures normales / semaine", max_digits=5, decimal_places=2, default=40)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
