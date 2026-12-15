# hr.HrSettings.matricule_size

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured personnel-number digit width, within the declared bounds.

**Model context:** Company HR/payroll calculation policy, numbering, CNPS metadata, overtime/leave rules and approval segregation.

## Definition

- Display label: **Taille du numéro**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `matricule_size`; stored value attribute: `matricule_size`.
- Database column: `matricule_size` in `hr_hrsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `4`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=3, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=8, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L54).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
matricule_size = models.PositiveSmallIntegerField("Taille du numéro", default=4,
                                                      validators=[MinValueValidator(3), MaxValueValidator(8)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
