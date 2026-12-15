# payroll.Loan.months

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured duration in months for the contract category or loan repayment schedule; the owning model distinguishes duration from a calendar-month number.

**Model context:** An employee loan/advance/gift and its repayment terms, disbursement and recovered balance.

## Definition

- Display label: **Nb mois**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `months`; stored value attribute: `months`.
- Database column: `months` in `payroll_loan`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `1`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| 1 | 1 |
| 2 | 2 |
| 3 | 3 |
| 4 | 4 |
| 5 | 5 |
| 6 | 6 |
| 8 | 8 |
| 10 | 10 |
| 12 | 12 |
| 18 | 18 |
| 24 | 24 |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L43).
- ORM reference: [__init__()](../../../../apps/payroll/screens.py#L66).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
months = models.PositiveSmallIntegerField("Nb mois", default=1,
                                              choices=[(n, str(n)) for n in (1, 2, 3, 4, 5, 6, 8, 10, 12, 18, 24)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
