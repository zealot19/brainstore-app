# hr.Contract.leave_days_per_month

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured/accruing leave entitlement in days per month for the company/contract.

**Model context:** An employee’s dated employment contract, organizational assignment, compensation and payment destination.

## Definition

- Display label: **Droit congé (j/mois)**.
- Django type: `DecimalField`.
- Model attribute: `leave_days_per_month`; stored value attribute: `leave_days_per_month`.
- Database column: `leave_days_per_month` in `hr_contract`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `1.5`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **4** total digits, **2** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L562).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
leave_days_per_month = models.DecimalField("Droit congé (j/mois)", max_digits=4, decimal_places=2, default=1.5)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
