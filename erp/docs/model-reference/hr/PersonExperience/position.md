# hr.PersonExperience.position

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The sequence/order of this child row within its parent, not an employee job position when stored as a number.

**Model context:** One past-employment entry in an employee dossier.

## Definition

- Display label: **Poste**.
- Django type: `CharField`.
- Model attribute: `position`; stored value attribute: `position`.
- Database column: `position` in `hr_personexperience`.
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

- [Declaration](../../../../apps/hr/models.py#L491).
- ORM reference: [create()](../../../../apps/hr/views.py#L126).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
position = models.CharField("Poste", max_length=80)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
