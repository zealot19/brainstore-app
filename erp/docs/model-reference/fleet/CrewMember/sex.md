# fleet.CrewMember.sex

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The stored sex category used in the personal dossier and applicable reports/calculation context.

**Model context:** An operational crew member assigned to planned/actual trips; it is not the HR employee/contract record.

## Definition

- Display label: **Sexe**.
- Django type: `CharField`.
- Model attribute: `sex`; stored value attribute: `sex`.
- Database column: `sex` in `fleet_crewmember`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"M"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **1** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| M | Masculin |
| F | Féminin |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=1, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/models.py#L199).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
sex = models.CharField("Sexe", max_length=1, choices=[("M", "Masculin"), ("F", "Féminin")], default="M")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
