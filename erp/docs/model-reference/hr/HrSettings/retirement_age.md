# hr.HrSettings.retirement_age

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured age threshold used by retirement-related HR alerts/context; it is a business setting, not a certification of law.

**Model context:** Company HR/payroll calculation policy, numbering, CNPS metadata, overtime/leave rules and approval segregation.

## Definition

- Display label: **Âge de la retraite (ans)**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `retirement_age`; stored value attribute: `retirement_age`.
- Database column: `retirement_age` in `hr_hrsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `60`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L100).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
retirement_age = models.PositiveSmallIntegerField("Âge de la retraite (ans)", default=60)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
