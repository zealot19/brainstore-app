# hr.Person.birth_date

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The person’s date of birth used for identity and age-related context.

**Model context:** The employee’s personal and administrative dossier, separate from employment contracts and login accounts.

## Definition

- Display label: **Date de naissance**.
- Django type: `DateField`.
- Model attribute: `birth_date`; stored value attribute: `birth_date`.
- Database column: `birth_date` in `hr_person`.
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

- [Declaration](../../../../apps/hr/models.py#L436).
- Model behavior: [age()](../../../../apps/hr/models.py#L477).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
birth_date = models.DateField("Date de naissance")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
