# payroll.PayslipLine.rule_version

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The formula revision recorded on a payslip line so historical calculations can be traced to their rule version.

**Model context:** An earning, deduction or employer-charge line preserving its source and rule revision.

## Definition

- Display label: **rule version**.
- Django type: `PositiveIntegerField`.
- Model attribute: `rule_version`; stored value attribute: `rule_version`.
- Database column: `rule_version` in `payroll_payslipline`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L189).
- ORM reference: [__init__()](../../../../apps/payroll/engine.py#L278).
- ORM reference: [__init__()](../../../../apps/payroll/engine.py#L282).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
rule_version = models.PositiveIntegerField(null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
