# hr.RuleSchedule.effective_from

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

First eligible payroll period start date, future-only when scheduling; not the current calculation date.

**Model context:** Effective-date overlay selecting an immutable scripted payroll rule version for the actual payroll period start, with reasoned future cancellation.

## Definition

- Display label: **Date d'effet**.
- Django type: `DateField`.
- Model attribute: `effective_from`; stored value attribute: `effective_from`.
- Database column: `effective_from` in `hr_ruleschedule`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L828).
- ORM reference: [filter()](../../../../apps/hr/rule_schedule.py#L39).
- ORM reference: [create()](../../../../apps/hr/rule_schedule.py#L50).
- ORM reference: [filter()](../../../../apps/hr/rule_schedule.py#L65).
- ORM reference: [filter()](../../../../apps/payroll/engine.py#L50).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
effective_from=models.DateField("Date d'effet")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
