# hr.HrSettings.report_absences

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Controls whether absences appear in the configured attendance report.

**Model context:** Company HR/payroll calculation policy, numbering, CNPS metadata, overtime/leave rules and approval segregation.

## Definition

- Display label: **Absences**.
- Django type: `BooleanField`.
- Model attribute: `report_absences`; stored value attribute: `report_absences`.
- Database column: `report_absences` in `hr_hrsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `true`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

**Source comment:** Fiche de présence

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L86).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
report_absences = models.BooleanField("Absences", default=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
