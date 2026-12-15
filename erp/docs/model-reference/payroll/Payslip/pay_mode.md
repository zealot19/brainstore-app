# payroll.Payslip.pay_mode

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The payout method used for this HR record, such as cash, transfer, cheque or inclusion in salary.

**Model context:** One contract’s monthly payroll result and grouping snapshot, with separate approval and settlement states.

## Definition

- Display label: **pay mode**.
- Django type: `CharField`.
- Model attribute: `pay_mode`; stored value attribute: `pay_mode`.
- Database column: `pay_mode` in `payroll_payslip`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| CASH | Paiement espèce |
| TRANSFER | Virement bancaire |
| CHEQUE | Chèque bancaire |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L143).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
pay_mode = models.CharField(max_length=10, choices=PAY_MODES)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
