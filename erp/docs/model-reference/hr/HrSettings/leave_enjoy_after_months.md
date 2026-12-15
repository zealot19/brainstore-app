# hr.HrSettings.leave_enjoy_after_months

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured employment duration in months before annual-leave enjoyment is eligible.

**Model context:** Company HR/payroll calculation policy, numbering, CNPS metadata, overtime/leave rules and approval segregation.

## Definition

- Display label: **Début de jouissance (mois)**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `leave_enjoy_after_months`; stored value attribute: `leave_enjoy_after_months`.
- Database column: `leave_enjoy_after_months` in `hr_hrsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `12`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L78).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
leave_enjoy_after_months = models.PositiveSmallIntegerField("Début de jouissance (mois)", default=12)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
