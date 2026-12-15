# payroll.LoanInstallment.loan

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this payroll.LoanInstallment record to its associated loan (payroll.Loan). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** One scheduled payroll recovery of a loan and the payslip that retained it.

## Definition

- Display label: **loan**.
- Django type: `ForeignKey`.
- Model attribute: `loan`; stored value attribute: `loan_id`.
- Database column: `loan_id` in `payroll_loaninstallment`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [payroll.Loan](../Loan/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"installments"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L72).
- ORM reference: [create()](../../../../apps/payroll/services.py#L149).
- ORM reference: [create()](../../../../apps/payroll/services.py#L230).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
loan = models.ForeignKey(Loan, on_delete=models.CASCADE, related_name="installments")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
