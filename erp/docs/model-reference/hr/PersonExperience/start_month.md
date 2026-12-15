# hr.PersonExperience.start_month

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The YYYY-MM beginning of a previous employment experience.

**Model context:** One past-employment entry in an employee dossier.

## Definition

- Display label: **Début**.
- Django type: `DateField`.
- Model attribute: `start_month`; stored value attribute: `start_month`.
- Database column: `start_month` in `hr_personexperience`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L492).
- ORM reference: [create()](../../../../apps/hr/views.py#L126).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
start_month = models.DateField("Début")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
