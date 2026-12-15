# hr.HrSettings.ot_rate_holiday

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured overtime increment percentage for registered non-working/public-holiday days.

**Model context:** Company HR/payroll calculation policy, numbering, CNPS metadata, overtime/leave rules and approval segregation.

## Definition

- Display label: **Jours non ouvrables (%)**.
- Django type: `DecimalField`.
- Model attribute: `ot_rate_holiday`; stored value attribute: `ot_rate_holiday`.
- Database column: `ot_rate_holiday` in `hr_hrsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `50`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **5** total digits, **2** decimal places.

**Source comment:** Heures supplémentaires

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L70).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
ot_rate_holiday = models.DecimalField("Jours non ouvrables (%)", max_digits=5, decimal_places=2, default=50)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
