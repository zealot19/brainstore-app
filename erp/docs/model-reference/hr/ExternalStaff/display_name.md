# hr.ExternalStaff.display_name

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The display identity used where a full personal dossier is not required.

**Model context:** A non-employee/external worker’s assignment, supplying organization and payment terms.

## Definition

- Display label: **Personne / équipe**.
- Django type: `CharField`.
- Model attribute: `display_name`; stored value attribute: `display_name`.
- Database column: `display_name` in `hr_externalstaff`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **120** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=120, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L615).
- Model behavior: [__str__()](../../../../apps/hr/models.py#L639).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
display_name = models.CharField("Personne / équipe", max_length=120)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
