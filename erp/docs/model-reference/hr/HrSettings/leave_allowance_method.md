# hr.HrSettings.leave_allowance_method

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Chooses current-salary valuation or the average SALCONGE base from closed payslips over the reference history; the implemented average method falls back to current salary when history is absent.

**Model context:** Company HR/payroll calculation policy, numbering, CNPS metadata, overtime/leave rules and approval segregation.

## Definition

- Display label: **Calcul de l'allocation**.
- Django type: `CharField`.
- Model attribute: `leave_allowance_method`; stored value attribute: `leave_allowance_method`.
- Database column: `leave_allowance_method` in `hr_hrsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"AVERAGE_12M"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

**Source help text:** Moyenne de l'assiette SALCONGE des bulletins clôturés ; à défaut d'historique, salaire actuel.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| AVERAGE_12M | Moyenne des 12 derniers mois (légal) |
| CURRENT | Salaire actuel |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L81).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
leave_allowance_method = models.CharField(
        "Calcul de l'allocation", max_length=12, default="AVERAGE_12M",
        choices=[("AVERAGE_12M", "Moyenne des 12 derniers mois (légal)"), ("CURRENT", "Salaire actuel")],
        help_text="Moyenne de l'assiette SALCONGE des bulletins clôturés ; à défaut d'historique, salaire actuel.")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
