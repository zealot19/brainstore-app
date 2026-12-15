# hr.CareerMove.base_salary

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The contractual base remuneration for the selected pay frequency, subject to salary-grid and payroll rules.

**Model context:** A dated promotion/reclassification decision with new compensation/job values and a reversible previous-value snapshot.

## Definition

- Display label: **Nouveau salaire de base**.
- Django type: `BigIntegerField`.
- Model attribute: `base_salary`; stored value attribute: `base_salary`.
- Database column: `base_salary` in `hr_careermove`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=1, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L748).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
base_salary = models.BigIntegerField("Nouveau salaire de base", validators=[MinValueValidator(1)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
