# payroll.Payslip.gross

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The calculated gross payroll amount, distinct from commercial gross sales and from employee net pay.

**Model context:** One contract’s monthly payroll result and grouping snapshot, with separate approval and settlement states.

## Definition

- Display label: **gross**.
- Django type: `BigIntegerField`.
- Model attribute: `gross`; stored value attribute: `gross`.
- Database column: `gross` in `payroll_payslip`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=-9223372036854775808, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L149).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
gross = models.BigIntegerField(default=0)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
