# payroll.PayPeriod.start_date

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The beginning date of this record’s effective/event interval. Related end-date and business-state checks determine when it applies.

**Model context:** A company payroll month and its open/closed lifecycle.

## Definition

- Display label: **start date**.
- Django type: `DateField`.
- Model attribute: `start_date`; stored value attribute: `start_date`.
- Database column: `start_date` in `payroll_payperiod`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L92).
- ORM reference: [get_or_create()](../../../../apps/payroll/services.py#L26).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
start_date = models.DateField()
```

---

[How the modules communicate](../../99-intermodule-communication.md)
