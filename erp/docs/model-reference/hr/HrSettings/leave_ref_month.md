# hr.HrSettings.leave_ref_month

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The reference month used by the company annual-leave policy.

**Model context:** Company HR/payroll calculation policy, numbering, CNPS metadata, overtime/leave rules and approval segregation.

## Definition

- Display label: **Mois de référence**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `leave_ref_month`; stored value attribute: `leave_ref_month`.
- Database column: `leave_ref_month` in `hr_hrsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `1`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

**Source comment:** Congé annuel

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| 1 | Janvier |
| 2 | Février |
| 3 | Mars |
| 4 | Avril |
| 5 | Mai |
| 6 | Juin |
| 7 | Juillet |
| 8 | Août |
| 9 | Septembre |
| 10 | Octobre |
| 11 | Novembre |
| 12 | Décembre |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L75).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
leave_ref_month = models.PositiveSmallIntegerField("Mois de référence", default=1,
                                                       choices=[(i + 1, m) for i, m in enumerate(MONTHS)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
