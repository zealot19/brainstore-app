# payroll.Payslip.paid_days

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The number of payable days used in this payslip’s salary/proration calculation.

**Model context:** One contract’s monthly payroll result and grouping snapshot, with separate approval and settlement states.

## Definition

- Display label: **paid days**.
- Django type: `DecimalField`.
- Model attribute: `paid_days`; stored value attribute: `paid_days`.
- Database column: `paid_days` in `payroll_payslip`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `30`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **4** total digits, **1** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L145).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
paid_days = models.DecimalField(max_digits=4, decimal_places=1, default=30)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
