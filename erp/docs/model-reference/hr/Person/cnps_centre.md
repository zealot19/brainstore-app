# hr.Person.cnps_centre

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The social-security registration office recorded in the employee dossier.

**Model context:** The employee’s personal and administrative dossier, separate from employment contracts and login accounts.

## Definition

- Display label: **Centre d'enregistrement**.
- Django type: `CharField`.
- Model attribute: `cnps_centre`; stored value attribute: `cnps_centre`.
- Database column: `cnps_centre` in `hr_person`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **80** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=80, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L451).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
cnps_centre = models.CharField("Centre d'enregistrement", max_length=80, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
