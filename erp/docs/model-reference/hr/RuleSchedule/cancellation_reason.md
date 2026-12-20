# hr.RuleSchedule.cancellation_reason

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Required explanation retained when an eligible future schedule is cancelled.

**Model context:** Effective-date overlay selecting an immutable scripted payroll rule version for the actual payroll period start, with reasoned future cancellation.

## Definition

- Display label: **cancellation reason**.
- Django type: `CharField`.
- Model attribute: `cancellation_reason`; stored value attribute: `cancellation_reason`.
- Database column: `cancellation_reason` in `hr_ruleschedule`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **500** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=500, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L837).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
cancellation_reason=models.CharField(max_length=500,blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
