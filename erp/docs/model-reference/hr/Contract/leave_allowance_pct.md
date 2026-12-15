# hr.Contract.leave_allowance_pct

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The percentage used to value the employee’s leave allowance under the configured calculation method.

**Model context:** An employee’s dated employment contract, organizational assignment, compensation and payment destination.

## Definition

- Display label: **Allocation congé (%)**.
- Django type: `DecimalField`.
- Model attribute: `leave_allowance_pct`; stored value attribute: `leave_allowance_pct`.
- Database column: `leave_allowance_pct` in `hr_contract`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `100`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **5** total digits, **2** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L563).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
leave_allowance_pct = models.DecimalField("Allocation congé (%)", max_digits=5, decimal_places=2, default=100)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
