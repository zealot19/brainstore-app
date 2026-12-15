# hr.Person.birth_country

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The country recorded in the employee’s birth identity.

**Model context:** The employee’s personal and administrative dossier, separate from employment contracts and login accounts.

## Definition

- Display label: **Pays de naissance**.
- Django type: `CharField`.
- Model attribute: `birth_country`; stored value attribute: `birth_country`.
- Database column: `birth_country` in `hr_person`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"CM"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **2** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| CM | Cameroun |
| TD | Tchad |
| CF | RCA |
| NG | Nigeria |
| GA | Gabon |
| CG | Congo |
| GQ | Guinée équatoriale |
| FR | France |
| XX | Autre |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=2, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L435).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
birth_country = models.CharField("Pays de naissance", max_length=2, choices=COUNTRIES, default="CM")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
