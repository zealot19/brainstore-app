# hr.Contract.monthly_hours

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The monthly hours basis used with the selected salary frequency to compute hourly/daily equivalents.

**Model context:** An employee’s dated employment contract, organizational assignment, compensation and payment destination.

## Definition

- Display label: **Taux mensuel (heures)**.
- Django type: `DecimalField`.
- Model attribute: `monthly_hours`; stored value attribute: `monthly_hours`.
- Database column: `monthly_hours` in `hr_contract`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `173.33`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **6** total digits, **2** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L573).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
monthly_hours = models.DecimalField("Taux mensuel (heures)", max_digits=6, decimal_places=2, default=173.33)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
