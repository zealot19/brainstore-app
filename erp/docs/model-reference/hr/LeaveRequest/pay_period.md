# hr.LeaveRequest.pay_period

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The YYYY-MM payroll month to which this HR event’s salary-paid effect is assigned.

**Model context:** A requested/approved employee leave period and any associated allowance payout details.

## Definition

- Display label: **Mois de paie**.
- Django type: `CharField`.
- Model attribute: `pay_period`; stored value attribute: `pay_period`.
- Database column: `pay_period` in `hr_leaverequest`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **7** characters.

**Source help text:** AAAA-MM

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=7, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L674).
- Declared on `hr.PayPeriodField`; included here because the concrete model inherits/clones the field.
- ORM reference: [__init__()](../../../../apps/espace/views.py#L381).
- ORM reference: [filter()](../../../../apps/payroll/services.py#L160).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
pay_period = models.CharField("Mois de paie", max_length=7, blank=True, help_text="AAAA-MM")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
