# hr.HrSettings.period_first_day

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The day of month from which company payroll periods begin; the service derives period dates from it.

**Model context:** Company HR/payroll calculation policy, numbering, CNPS metadata, overtime/leave rules and approval segregation.

## Definition

- Display label: **Premier jour de la période**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `period_first_day`; stored value attribute: `period_first_day`.
- Database column: `period_first_day` in `hr_hrsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `1`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

**Source comment:** Salaire

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=1, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=28, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L62).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
period_first_day = models.PositiveSmallIntegerField("Premier jour de la période", default=1,
                                                        validators=[MinValueValidator(1), MaxValueValidator(28)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
