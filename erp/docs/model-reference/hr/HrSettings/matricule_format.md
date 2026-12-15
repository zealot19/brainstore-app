# hr.HrSettings.matricule_format

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The personnel-number pattern. A {0000}-style block is replaced with the allocated number.

**Model context:** Company HR/payroll calculation policy, numbering, CNPS metadata, overtime/leave rules and approval segregation.

## Definition

- Display label: **Format du numéro**.
- Django type: `CharField`.
- Model attribute: `matricule_format`; stored value attribute: `matricule_format`.
- Database column: `matricule_format` in `hr_hrsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"MAT{0000}"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **30** characters.

**Source help text:** Le bloc {0000} est remplacé par le numéro.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=30, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L52).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
matricule_format = models.CharField("Format du numéro", max_length=30, default="MAT{0000}",
                                        help_text="Le bloc {0000} est remplacé par le numéro.")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
