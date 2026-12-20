# payroll.PayRun.period

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The payroll period whose lifecycle controls this run/payslip/declaration.

**Model context:** One payroll simulation run, including filters, frozen settings/configuration and warnings/errors.

## Definition

- Display label: **period**.
- Django type: `ForeignKey`.
- Model attribute: `period`; stored value attribute: `period_id`.
- Database column: `period_id` in `payroll_payrun`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [payroll.PayPeriod](../PayPeriod/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"runs"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L110).
- ORM reference: [filter()](../../../../apps/hr/rule_schedule.py#L67).
- ORM reference: [filter()](../../../../apps/payroll/services.py#L55).
- ORM reference: [create()](../../../../apps/payroll/services.py#L59).
- ORM reference: [filter()](../../../../apps/payroll/views.py#L129).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
period = models.ForeignKey(PayPeriod, on_delete=models.CASCADE, related_name="runs")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
