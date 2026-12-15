# hr.Internship.diploma

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The diploma/qualification recorded for education or an internship.

**Model context:** An intern’s placement, tutor, dates and compensation/payment terms.

## Definition

- Display label: **Diplôme préparé**.
- Django type: `CharField`.
- Model attribute: `diploma`; stored value attribute: `diploma`.
- Database column: `diploma` in `hr_internship`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **60** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=60, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L652).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
diploma = models.CharField("Diplôme préparé", max_length=60, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
