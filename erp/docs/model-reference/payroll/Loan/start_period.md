# payroll.Loan.start_period

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The first YYYY-MM payroll month scheduled to recover this loan.

**Model context:** An employee loan/advance/gift and its repayment terms, disbursement and recovered balance.

## Definition

- Display label: **Mois de début**.
- Django type: `CharField`.
- Model attribute: `start_period`; stored value attribute: `start_period`.
- Database column: `start_period` in `payroll_loan`.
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

- [Declaration](../../../../apps/payroll/models.py#L46).
- ORM reference: [filter()](../../../../apps/payroll/engine.py#L209).
- ORM reference: [__init__()](../../../../apps/payroll/screens.py#L66).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
start_period = models.CharField("Mois de début", max_length=7)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
