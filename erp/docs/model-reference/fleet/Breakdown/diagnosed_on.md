# fleet.Breakdown.diagnosed_on

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The date a vehicle breakdown was diagnosed.

**Model context:** A vehicle breakdown diagnosis and repair/availability status.

## Definition

- Display label: **Diagnostic**.
- Django type: `DateField`.
- Model attribute: `diagnosed_on`; stored value attribute: `diagnosed_on`.
- Database column: `diagnosed_on` in `fleet_breakdown`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `django.utils.timezone.localdate` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/models.py#L181).
- Model behavior: [__str__()](../../../../apps/fleet/models.py#L189).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
diagnosed_on = models.DateField("Diagnostic", default=timezone.localdate)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
