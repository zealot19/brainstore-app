# hr.HrSettings.night_range

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured night-time interval, written as HHhMM-HHhMM, used by relevant HR/overtime logic.

**Model context:** Company HR/payroll calculation policy, numbering, CNPS metadata, overtime/leave rules and approval segregation.

## Definition

- Display label: **Plage de nuit**.
- Django type: `CharField`.
- Model attribute: `night_range`; stored value attribute: `night_range`.
- Database column: `night_range` in `hr_hrsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"22h00-06h00"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **11** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=11, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L73).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
night_range = models.CharField("Plage de nuit", max_length=11, default="22h00-06h00")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
