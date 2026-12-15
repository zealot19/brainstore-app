# payroll.Payslip.settlement_status

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The payslip payment state, separate from its simulated/validated/closed payroll approval state.

**Model context:** One contract’s monthly payroll result and grouping snapshot, with separate approval and settlement states.

## Definition

- Display label: **settlement status**.
- Django type: `CharField`.
- Model attribute: `settlement_status`; stored value attribute: `settlement_status`.
- Database column: `settlement_status` in `payroll_payslip`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"UNPAID"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| UNPAID | Non réglé |
| IN_PROGRESS | En cours |
| PAID | Réglé |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L160).
- ORM reference: [filter()](../../../../apps/payroll/services.py#L324).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
settlement_status = models.CharField(max_length=12, default="UNPAID",
                                         choices=[("UNPAID", "Non réglé"), ("IN_PROGRESS", "En cours"), ("PAID", "Réglé")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
