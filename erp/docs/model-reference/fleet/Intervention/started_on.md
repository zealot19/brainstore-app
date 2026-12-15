# fleet.Intervention.started_on

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The business start date of a vehicle intervention.

**Model context:** A dated vehicle service/contract intervention, its mileage and cost.

## Definition

- Display label: **Début**.
- Django type: `DateField`.
- Model attribute: `started_on`; stored value attribute: `started_on`.
- Database column: `started_on` in `fleet_intervention`.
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

- [Declaration](../../../../apps/fleet/catalog_models.py#L126).
- Model behavior: [clean()](../../../../apps/fleet/catalog_models.py#L135).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
started_on = models.DateField('Début')
```

---

[How the modules communicate](../../99-intermodule-communication.md)
