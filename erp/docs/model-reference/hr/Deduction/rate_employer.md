# hr.Deduction.rate_employer

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The employer-side percentage used when the contribution is percentage-based.

**Model context:** An employee withholding and/or employer contribution, calculated from a base, dependent item, scale or formula.

## Definition

- Display label: **Taux patronal**.
- Django type: `DecimalField`.
- Model attribute: `rate_employer`; stored value attribute: `rate_employer`.
- Database column: `rate_employer` in `hr_deduction`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **7** total digits, **4** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L379).
- ORM reference: [get_or_create()](../../../../apps/hr/seeds.py#L172).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
rate_employer = models.DecimalField("Taux patronal", max_digits=7, decimal_places=4, default=0)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
