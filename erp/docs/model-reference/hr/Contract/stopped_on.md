# hr.Contract.stopped_on

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The effective date on which the employment contract was stopped.

**Model context:** An employee’s dated employment contract, organizational assignment, compensation and payment destination.

## Definition

- Display label: **Date d'arrêt**.
- Django type: `DateField`.
- Model attribute: `stopped_on`; stored value attribute: `stopped_on`.
- Database column: `stopped_on` in `hr_contract`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L577).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
stopped_on = models.DateField("Date d'arrêt", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
