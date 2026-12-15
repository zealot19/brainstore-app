# hr.Contract.hired_on

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The employee’s original hiring date used in seniority/employment context; it may precede the current contract start.

**Model context:** An employee’s dated employment contract, organizational assignment, compensation and payment destination.

## Definition

- Display label: **Date d'embauche**.
- Django type: `DateField`.
- Model attribute: `hired_on`; stored value attribute: `hired_on`.
- Database column: `hired_on` in `hr_contract`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L557).
- Model behavior: [seniority()](../../../../apps/hr/models.py#L594).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
hired_on = models.DateField("Date d'embauche")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
