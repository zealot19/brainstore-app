# payroll.Payment.payslips

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The payroll results covered by this HR payment order. These links support settlement-state updates without recalculating salary.

**Model context:** An HR disbursement order linking its beneficiary/source/payslips to the shared treasury movement.

## Definition

- Display label: **payslips**.
- Django type: `ManyToManyField`.
- Model attribute: `payslips`; stored value attribute: `payslips`.
- Storage: association rows in the intermediate table, not a scalar column on the owner.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- SQL nullability on the owner: not applicable to this many-to-many association.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- For a many-to-many field, blank controls selection validation; null/column flags do not represent a nullable column on the owner table.

## Relationship

- Target: [payroll.Payslip](../Payslip/README.md).
- Cardinality: **many to many**.
- Reverse accessor configuration: `"payments"` (`+` suppresses a reverse accessor).
- Intermediate model: [payroll.Payment_payslips](../Payment_payslips/README.md).

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L222).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
payslips = models.ManyToManyField(Payslip, blank=True, related_name="payments")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
