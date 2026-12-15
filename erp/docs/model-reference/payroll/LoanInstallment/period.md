# payroll.LoanInstallment.period

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The payroll or billing period key associated with this record. For payroll it is a YYYY-MM string; model-specific overrides explain other period selectors.

**Model context:** One scheduled payroll recovery of a loan and the payslip that retained it.

## Definition

- Display label: **period**.
- Django type: `CharField`.
- Model attribute: `period`; stored value attribute: `period`.
- Database column: `period` in `payroll_loaninstallment`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **7** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=7, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L74).
- ORM reference: [create()](../../../../apps/payroll/services.py#L149).
- ORM reference: [create()](../../../../apps/payroll/services.py#L230).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
period = models.CharField(max_length=7)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
