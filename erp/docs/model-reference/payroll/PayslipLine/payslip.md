# payroll.PayslipLine.payslip

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this payroll.PayslipLine record to its associated payslip (payroll.Payslip). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** An earning, deduction or employer-charge line preserving its source and rule revision.

## Definition

- Display label: **payslip**.
- Django type: `ForeignKey`.
- Model attribute: `payslip`; stored value attribute: `payslip_id`.
- Database column: `payslip_id` in `payroll_payslipline`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [payroll.Payslip](../Payslip/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"lines"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L179).
- ORM reference: [filter()](../../../../apps/hr/screens.py#L299).
- ORM reference: [__init__()](../../../../apps/payroll/engine.py#L307).
- ORM reference: [__init__()](../../../../apps/payroll/engine.py#L311).
- ORM reference: [filter()](../../../../apps/payroll/reports.py#L96).
- ORM reference: [filter()](../../../../apps/payroll/reports.py#L183).
- ORM reference: [filter()](../../../../apps/payroll/services.py#L145).
- ORM reference: [filter()](../../../../apps/payroll/services.py#L345).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
payslip = models.ForeignKey(Payslip, on_delete=models.CASCADE, related_name="lines")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
