# payroll.Loan.interest_pct

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The percentage added to loan principal when deriving the total repayable amount.

**Model context:** An employee loan/advance/gift and its repayment terms, disbursement and recovered balance.

## Definition

- Display label: **Intérêt (%)**.
- Django type: `DecimalField`.
- Model attribute: `interest_pct`; stored value attribute: `interest_pct`.
- Database column: `interest_pct` in `payroll_loan`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **5** total digits, **2** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L41).
- Model behavior: [total_due()](../../../../apps/payroll/models.py#L57).
- ORM reference: [__init__()](../../../../apps/payroll/screens.py#L66).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
interest_pct = models.DecimalField("Intérêt (%)", max_digits=5, decimal_places=2, default=0)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
