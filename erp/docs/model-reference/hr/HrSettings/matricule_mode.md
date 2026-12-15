# hr.HrSettings.matricule_mode

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Selects automatic or manual assignment of employee matricules.

**Model context:** Company HR/payroll calculation policy, numbering, CNPS metadata, overtime/leave rules and approval segregation.

## Definition

- Display label: **Mode d'attribution**.
- Django type: `CharField`.
- Model attribute: `matricule_mode`; stored value attribute: `matricule_mode`.
- Database column: `matricule_mode` in `hr_hrsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"AUTO"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **6** characters.

**Source comment:** Immatriculation

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| AUTO | Automatique |
| MANUAL | Manuel |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=6, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L50).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
matricule_mode = models.CharField("Mode d'attribution", max_length=6, choices=[("AUTO", "Automatique"), ("MANUAL", "Manuel")],
                                      default="AUTO")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
