# hr.PersonExperience.end_month

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The YYYY-MM end of a previous employment experience; it differs from the dossier’s current contract dates.

**Model context:** One past-employment entry in an employee dossier.

## Definition

- Display label: **Fin**.
- Django type: `DateField`.
- Model attribute: `end_month`; stored value attribute: `end_month`.
- Database column: `end_month` in `hr_personexperience`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L493).
- ORM reference: [create()](../../../../apps/hr/views.py#L126).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
end_month = models.DateField("Fin", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
