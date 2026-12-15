# hr.HrSettings.employer_cnps_no

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The employer’s social-security registration number used in declaration inputs.

**Model context:** Company HR/payroll calculation policy, numbering, CNPS metadata, overtime/leave rules and approval segregation.

## Definition

- Display label: **N° CNPS employeur**.
- Django type: `CharField`.
- Model attribute: `employer_cnps_no`; stored value attribute: `employer_cnps_no`.
- Database column: `employer_cnps_no` in `hr_hrsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

**Source comment:** Sécurité sociale employeur

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L58).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
employer_cnps_no = models.CharField("N° CNPS employeur", max_length=20, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
