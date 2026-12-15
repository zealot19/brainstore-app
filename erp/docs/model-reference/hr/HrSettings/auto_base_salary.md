# hr.HrSettings.auto_base_salary

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Requests use of the configured salary-grid base-salary defaults in the HR/payroll workflow.

**Model context:** Company HR/payroll calculation policy, numbering, CNPS metadata, overtime/leave rules and approval segregation.

## Definition

- Display label: **Salaire de base automatique (grille)**.
- Django type: `BooleanField`.
- Model attribute: `auto_base_salary`; stored value attribute: `auto_base_salary`.
- Database column: `auto_base_salary` in `hr_hrsettings`.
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

- [Declaration](../../../../apps/hr/models.py#L66).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
auto_base_salary = models.BooleanField("Salaire de base automatique (grille)", default=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
