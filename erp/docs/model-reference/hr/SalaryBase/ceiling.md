# hr.SalaryBase.ceiling

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The maximum amount permitted in this named salary calculation base before applying its downstream deductions.

**Model context:** A named, optionally capped sum of selected earnings used as a deduction/calculation base.

## Definition

- Display label: **Plafond**.
- Django type: `BigIntegerField`.
- Model attribute: `ceiling`; stored value attribute: `ceiling`.
- Database column: `ceiling` in `hr_salarybase`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=-9223372036854775808, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L349).
- ORM reference: [get_or_create()](../../../../apps/hr/seeds.py#L166).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
ceiling = models.BigIntegerField("Plafond", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
