# fleet.Intervention.completed_on

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

When a vehicle intervention was completed; blank means no completion date has been recorded.

**Model context:** A dated vehicle service/contract intervention, its mileage and cost.

## Definition

- Display label: **Fin**.
- Django type: `DateField`.
- Model attribute: `completed_on`; stored value attribute: `completed_on`.
- Database column: `completed_on` in `fleet_intervention`.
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

- [Declaration](../../../../apps/fleet/catalog_models.py#L127).
- Model behavior: [clean()](../../../../apps/fleet/catalog_models.py#L135).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
completed_on = models.DateField('Fin', null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
