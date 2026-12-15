# payroll.Loan.reason

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The recorded business reason for this decision, movement or adjustment.

**Model context:** An employee loan/advance/gift and its repayment terms, disbursement and recovered balance.

## Definition

- Display label: **Motif**.
- Django type: `CharField`.
- Model attribute: `reason`; stored value attribute: `reason`.
- Database column: `reason` in `payroll_loan`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"ACPTE"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **8** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| ACPTE | Acompte sur salaire |
| CREDIT | Remboursement crédit |
| RATION | Retenue ration |
| LOYER | Retenue loyer |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=8, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L37).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
reason = models.CharField("Motif", max_length=8, choices=LOAN_REASONS, default="ACPTE")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
