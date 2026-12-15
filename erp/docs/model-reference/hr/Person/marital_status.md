# hr.Person.marital_status

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The employee’s recorded civil/marital status used in the dossier and payroll context.

**Model context:** The employee’s personal and administrative dossier, separate from employment contracts and login accounts.

## Definition

- Display label: **Statut civil**.
- Django type: `CharField`.
- Model attribute: `marital_status`; stored value attribute: `marital_status`.
- Database column: `marital_status` in `hr_person`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"SINGLE"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| SINGLE | Célibataire |
| MARRIED | Marié(e) |
| DIVORCED | Divorcé(e) |
| WIDOWED | Veuf(ve) |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L439).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
marital_status = models.CharField("Statut civil", max_length=10, choices=MARITAL, default="SINGLE")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
