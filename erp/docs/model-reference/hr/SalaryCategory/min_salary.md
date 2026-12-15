# hr.SalaryCategory.min_salary

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The minimum base remuneration configured for this salary-grid category.

**Model context:** A pay-grid category and its approved minimum salary.

## Definition

- Display label: **Salaire minimum**.
- Django type: `BigIntegerField`.
- Model attribute: `min_salary`; stored value attribute: `min_salary`.
- Database column: `min_salary` in `hr_salarycategory`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=-9223372036854775808, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L142).
- Model behavior: [__str__()](../../../../apps/hr/models.py#L150).
- ORM reference: [get_or_create()](../../../../apps/hr/seeds.py#L132).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
min_salary = models.BigIntegerField("Salaire minimum")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
