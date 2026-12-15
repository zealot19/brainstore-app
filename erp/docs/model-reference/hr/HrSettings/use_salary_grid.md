# hr.HrSettings.use_salary_grid

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Enables salary-category minimum checks; below-minimum contracts/changes are blocked by the relevant HR checks.

**Model context:** Company HR/payroll calculation policy, numbering, CNPS metadata, overtime/leave rules and approval segregation.

## Definition

- Display label: **Utiliser la grille salariale**.
- Django type: `BooleanField`.
- Model attribute: `use_salary_grid`; stored value attribute: `use_salary_grid`.
- Database column: `use_salary_grid` in `hr_hrsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `true`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

**Source help text:** Un salaire inférieur au minimum catégoriel est bloquant.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L67).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
use_salary_grid = models.BooleanField("Utiliser la grille salariale", default=True,
                                          help_text="Un salaire inférieur au minimum catégoriel est bloquant.")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
