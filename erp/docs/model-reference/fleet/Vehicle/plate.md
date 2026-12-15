# fleet.Vehicle.plate

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The vehicle’s registration plate used in operational lookup and trip documents.

**Model context:** A bus/vehicle used by trips, with ownership, seat map, technical classification, availability and revenue rates.

## Definition

- Display label: **Immatriculation**.
- Django type: `CharField`.
- Model attribute: `plate`; stored value attribute: `plate`.
- Database column: `plate` in `fleet_vehicle`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/models.py#L45).
- Model behavior: [__str__()](../../../../apps/fleet/models.py#L89).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
plate = models.CharField("Immatriculation", max_length=20)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
