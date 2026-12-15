# hr.HrSettings.loan_max_ratio

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured fraction of base salary used to limit loan/payroll recovery. This is a ratio, for example 0.3333, rather than a percentage input of 33.33.

**Model context:** Company HR/payroll calculation policy, numbering, CNPS metadata, overtime/leave rules and approval segregation.

## Definition

- Display label: **Quotité cessible (part du salaire de base)**.
- Django type: `DecimalField`.
- Model attribute: `loan_max_ratio`; stored value attribute: `loan_max_ratio`.
- Database column: `loan_max_ratio` in `hr_hrsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0.3333`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **5** total digits, **4** decimal places.

**Source comment:** Garde-fous

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L102).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
loan_max_ratio = models.DecimalField("Quotité cessible (part du salaire de base)", max_digits=5, decimal_places=4,
                                         default=0.3333)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
