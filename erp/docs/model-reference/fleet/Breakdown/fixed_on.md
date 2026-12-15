# fleet.Breakdown.fixed_on

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The date a vehicle breakdown was recorded as repaired.

**Model context:** A vehicle breakdown diagnosis and repair/availability status.

## Definition

- Display label: **Dépannage**.
- Django type: `DateField`.
- Model attribute: `fixed_on`; stored value attribute: `fixed_on`.
- Database column: `fixed_on` in `fleet_breakdown`.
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

- [Declaration](../../../../apps/fleet/models.py#L182).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
fixed_on = models.DateField("Dépannage", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
