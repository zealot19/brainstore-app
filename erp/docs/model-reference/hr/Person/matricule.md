# hr.Person.matricule

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The personnel identifier used in HR records and employee-account matching; it differs from the login username.

**Model context:** The employee’s personal and administrative dossier, separate from employment contracts and login accounts.

## Definition

- Display label: **Matricule**.
- Django type: `CharField`.
- Model attribute: `matricule`; stored value attribute: `matricule`.
- Database column: `matricule` in `hr_person`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

**Source help text:** Généré automatiquement si vide.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L432).
- Model behavior: [__str__()](../../../../apps/hr/models.py#L470).
- ORM reference: [filter()](../../../../apps/hr/services.py#L73).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
matricule = models.CharField("Matricule", max_length=20, blank=True, help_text="Généré automatiquement si vide.")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
