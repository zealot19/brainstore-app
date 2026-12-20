# hr.RuleSchedule.active

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether the selected version is enabled during this window; an inactive overlay deliberately disables it.

**Model context:** Effective-date overlay selecting an immutable scripted payroll rule version for the actual payroll period start, with reasoned future cancellation.

## Definition

- Display label: **Réglementation active**.
- Django type: `BooleanField`.
- Model attribute: `active`; stored value attribute: `active`.
- Database column: `active` in `hr_ruleschedule`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `true`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L830).
- ORM reference: [create()](../../../../apps/hr/rule_schedule.py#L50).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
active=models.BooleanField('Réglementation active',default=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
