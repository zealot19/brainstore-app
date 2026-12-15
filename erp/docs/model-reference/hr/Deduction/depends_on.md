# hr.Deduction.depends_on

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The code/expression reference for a dependent deduction calculation, distinct from the SalaryBase foreign key. The payroll engine resolves the configured dependency.

**Model context:** An employee withholding and/or employer contribution, calculated from a base, dependent item, scale or formula.

## Definition

- Display label: **Calculée sur la retenue**.
- Django type: `CharField`.
- Model attribute: `depends_on`; stored value attribute: `depends_on`.
- Database column: `depends_on` in `hr_deduction`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

**Source help text:** Ex. CAC = 10 % de l'IRPP : base = montant de la retenue IRPP.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L372).
- ORM reference: [get_or_create()](../../../../apps/hr/seeds.py#L172).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
depends_on = models.CharField("Calculée sur la retenue", max_length=12, blank=True,
                                  help_text="Ex. CAC = 10 % de l'IRPP : base = montant de la retenue IRPP.")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
