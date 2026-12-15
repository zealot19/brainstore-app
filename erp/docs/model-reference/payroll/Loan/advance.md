# payroll.Loan.advance

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The amount already repaid before the scheduled loan recovery begins. It is subtracted from the outstanding debt; it is not a new cash disbursement.

**Model context:** An employee loan/advance/gift and its repayment terms, disbursement and recovered balance.

## Definition

- Display label: **Avance**.
- Django type: `BigIntegerField`.
- Model attribute: `advance`; stored value attribute: `advance`.
- Database column: `advance` in `payroll_loan`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

**Source help text:** Déjà remboursé au départ.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=-9223372036854775808, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L42).
- Model behavior: [remaining()](../../../../apps/payroll/models.py#L62).
- Model behavior: [progress()](../../../../apps/payroll/models.py#L66).
- ORM reference: [__init__()](../../../../apps/payroll/screens.py#L66).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
advance = models.BigIntegerField("Avance", default=0, help_text="Déjà remboursé au départ.")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
