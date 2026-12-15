# hr.Person.passport_expires_on

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The employee passport’s expiration date.

**Model context:** The employee’s personal and administrative dossier, separate from employment contracts and login accounts.

## Definition

- Display label: **Passeport : expire le**.
- Django type: `DateField`.
- Model attribute: `passport_expires_on`; stored value attribute: `passport_expires_on`.
- Database column: `passport_expires_on` in `hr_person`.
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

- [Declaration](../../../../apps/hr/models.py#L446).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
passport_expires_on = models.DateField("Passeport : expire le", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
