# fleet.Vehicle.registration_date

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The date the vehicle was registered.

**Model context:** A bus/vehicle used by trips, with ownership, seat map, technical classification, availability and revenue rates.

## Definition

- Display label: **Date d'immatriculation**.
- Django type: `DateField`.
- Model attribute: `registration_date`; stored value attribute: `registration_date`.
- Database column: `registration_date` in `fleet_vehicle`.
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

- [Declaration](../../../../apps/fleet/models.py#L64).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
registration_date = models.DateField("Date d'immatriculation", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
