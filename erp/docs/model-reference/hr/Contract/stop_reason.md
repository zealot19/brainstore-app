# hr.Contract.stop_reason

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The recorded reason the employment contract was ended.

**Model context:** An employee’s dated employment contract, organizational assignment, compensation and payment destination.

## Definition

- Display label: **Motif d'arrêt**.
- Django type: `CharField`.
- Model attribute: `stop_reason`; stored value attribute: `stop_reason`.
- Database column: `stop_reason` in `hr_contract`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| RESIGNATION | Démission |
| DISMISSAL | Licenciement |
| END_OF_FIXED_TERM | Fin de CDD |
| RETIREMENT | Retraite |
| DEATH | Décès |
| MUTUAL | Rupture conventionnelle |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L576).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
stop_reason = models.CharField("Motif d'arrêt", max_length=20, choices=STOP_REASONS, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
