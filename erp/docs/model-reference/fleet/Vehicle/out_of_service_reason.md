# fleet.Vehicle.out_of_service_reason

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The recorded reason a vehicle is unavailable for operational use.

**Model context:** A bus/vehicle used by trips, with ownership, seat map, technical classification, availability and revenue rates.

## Definition

- Display label: **out of service reason**.
- Django type: `TextField`.
- Model attribute: `out_of_service_reason`; stored value attribute: `out_of_service_reason`.
- Database column: `out_of_service_reason` in `fleet_vehicle`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/models.py#L57).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
out_of_service_reason = models.TextField(blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
