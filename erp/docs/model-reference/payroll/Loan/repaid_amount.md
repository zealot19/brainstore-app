# payroll.Loan.repaid_amount

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The loan amount recovered by recorded payroll repayments, excluding the separate initial advance/already-repaid amount.

**Model context:** An employee loan/advance/gift and its repayment terms, disbursement and recovered balance.

## Definition

- Display label: **Remboursé**.
- Django type: `BigIntegerField`.
- Model attribute: `repaid_amount`; stored value attribute: `repaid_amount`.
- Database column: `repaid_amount` in `payroll_loan`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=-9223372036854775808, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L51).
- Model behavior: [remaining()](../../../../apps/payroll/models.py#L62).
- Model behavior: [progress()](../../../../apps/payroll/models.py#L66).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
repaid_amount = models.BigIntegerField("Remboursé", default=0, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
