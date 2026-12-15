# hr.LeaveRequest.days

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The requested/calculated leave-day count used for entitlement and allowance handling. The current calendar excludes Sundays and registered non-working days; Saturdays count.

**Model context:** A requested/approved employee leave period and any associated allowance payout details.

## Definition

- Display label: **Nb jours**.
- Django type: `DecimalField`.
- Model attribute: `days`; stored value attribute: `days`.
- Database column: `days` in `hr_leaverequest`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **5** total digits, **1** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L689).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
days = models.DecimalField("Nb jours", max_digits=5, decimal_places=1, default=0)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
