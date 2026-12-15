# hr.PersonEducation.diploma

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The diploma/qualification recorded for education or an internship.

**Model context:** One education/diploma entry in an employee dossier.

## Definition

- Display label: **Diplôme**.
- Django type: `CharField`.
- Model attribute: `diploma`; stored value attribute: `diploma`.
- Database column: `diploma` in `hr_personeducation`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **80** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=80, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L503).
- ORM reference: [create()](../../../../apps/hr/views.py#L132).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
diploma = models.CharField("Diplôme", max_length=80)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
