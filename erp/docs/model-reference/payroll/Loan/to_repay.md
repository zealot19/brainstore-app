# payroll.Loan.to_repay

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether the loan/advance is recoverable through deductions; false represents a gift with no repayment withholding.

**Model context:** An employee loan/advance/gift and its repayment terms, disbursement and recovered balance.

## Definition

- Display label: **À reverser**.
- Django type: `BooleanField`.
- Model attribute: `to_repay`; stored value attribute: `to_repay`.
- Database column: `to_repay` in `payroll_loan`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `true`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

**Source help text:** Non = don (aucune retenue).

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L38).
- ORM reference: [filter()](../../../../apps/hr/services.py#L351).
- ORM reference: [filter()](../../../../apps/payroll/engine.py#L209).
- ORM reference: [__init__()](../../../../apps/payroll/screens.py#L66).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
to_repay = models.BooleanField("À reverser", default=True, help_text="Non = don (aucune retenue).")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
