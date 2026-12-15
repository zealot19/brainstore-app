# payroll.PayPeriod.month

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The numeric calendar month used with the year to identify a payroll period.

**Model context:** A company payroll month and its open/closed lifecycle.

## Definition

- Display label: **month**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `month`; stored value attribute: `month`.
- Database column: `month` in `payroll_payperiod`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L91).
- Model behavior: [__str__()](../../../../apps/payroll/models.py#L103).
- ORM reference: [get_or_create()](../../../../apps/payroll/services.py#L26).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
month = models.PositiveSmallIntegerField()
```

---

[How the modules communicate](../../99-intermodule-communication.md)
