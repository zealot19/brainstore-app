# payroll.Payslip.computed_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

When this payslip calculation result was produced.

**Model context:** One contract’s monthly payroll result and grouping snapshot, with separate approval and settlement states.

## Definition

- Display label: **computed at**.
- Django type: `DateTimeField`.
- Model attribute: `computed_at`; stored value attribute: `computed_at`.
- Database column: `computed_at` in `payroll_payslip`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `django.utils.timezone.now` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L165).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
computed_at = models.DateTimeField(default=timezone.now)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
