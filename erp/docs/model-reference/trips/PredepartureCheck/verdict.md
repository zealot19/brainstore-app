# trips.PredepartureCheck.verdict

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The predeparture checklist’s overall compliant/non-compliant outcome.

**Model context:** The recorded departure checklist, blocking/warning results and any authorized override.

## Definition

- Display label: **verdict**.
- Django type: `CharField`.
- Model attribute: `verdict`; stored value attribute: `verdict`.
- Database column: `verdict` in `trips_predeparturecheck`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **14** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| COMPLIANT | Conforme |
| NON_COMPLIANT | Non conforme |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=14, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/trips/models.py#L170).
- ORM reference: [create()](../../../../apps/trips/services.py#L583).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
verdict = models.CharField(max_length=14, choices=[(COMPLIANT, "Conforme"), (NON_COMPLIANT, "Non conforme")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
