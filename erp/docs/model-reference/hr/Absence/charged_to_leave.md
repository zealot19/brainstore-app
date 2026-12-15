# hr.Absence.charged_to_leave

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether the absence reduces the employee’s leave entitlement.

**Model context:** An employee absence and its justification, pay and leave-balance treatment.

## Definition

- Display label: **Imputer sur le congé**.
- Django type: `BooleanField`.
- Model attribute: `charged_to_leave`; stored value attribute: `charged_to_leave`.
- Database column: `charged_to_leave` in `hr_absence`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L708).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
charged_to_leave = models.BooleanField("Imputer sur le congé", default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
