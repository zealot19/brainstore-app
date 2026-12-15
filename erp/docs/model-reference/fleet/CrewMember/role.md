# fleet.CrewMember.role

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The business role/classification of this record, distinct from an application permission grant unless the model is an access-control model.

**Model context:** An operational crew member assigned to planned/actual trips; it is not the HR employee/contract record.

## Definition

- Display label: **Poste**.
- Django type: `CharField`.
- Model attribute: `role`; stored value attribute: `role`.
- Database column: `role` in `fleet_crewmember`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"DRIVER"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| DRIVER | Chauffeur |
| ATTENDANT | Convoyeur |
| COURIER | Moto boy |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/models.py#L200).
- Model behavior: [is_driver()](../../../../apps/fleet/models.py#L211).
- Model behavior: [save()](../../../../apps/fleet/models.py#L219).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
role = models.CharField("Poste", max_length=10, choices=ROLES, default=DRIVER)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
