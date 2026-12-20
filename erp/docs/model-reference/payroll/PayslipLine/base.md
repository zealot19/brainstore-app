# payroll.PayslipLine.base

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The monetary calculation base shown for this payslip line, separate from its final employee/employer amounts.

**Model context:** An earning, deduction or employer-charge line preserving its source and rule revision.

## Definition

- Display label: **base**.
- Django type: `BigIntegerField`.
- Model attribute: `base`; stored value attribute: `base`.
- Database column: `base` in `payroll_payslipline`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=-9223372036854775808, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L183).
- ORM reference: [__init__()](../../../../apps/payroll/engine.py#L307).
- ORM reference: [__init__()](../../../../apps/payroll/engine.py#L311).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
base = models.BigIntegerField(null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
