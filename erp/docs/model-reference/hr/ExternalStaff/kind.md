# hr.ExternalStaff.kind

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below.

**Model context:** A non-employee/external worker’s assignment, supplying organization and payment terms.

## Definition

- Display label: **Type**.
- Django type: `CharField`.
- Model attribute: `kind`; stored value attribute: `kind`.
- Database column: `kind` in `hr_externalstaff`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"TEMP_WORKER"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **14** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| TEMP_WORKER | Intérimaire |
| CONSULTANT | Consultant |
| SUBCONTRACTOR | Sous-traitant |
| LENT | Personnel prêté |
| SECONDED | Personnel détaché |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=14, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L621).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
kind = models.CharField("Type", max_length=14, default="TEMP_WORKER",
                            choices=[("TEMP_WORKER", "Intérimaire"), ("CONSULTANT", "Consultant"),
                                     ("SUBCONTRACTOR", "Sous-traitant"), ("LENT", "Personnel prêté"),
                                     ("SECONDED", "Personnel détaché")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
