# fleet.Vehicle.fuel

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The vehicle’s legacy free-text fuel description; the fuel_type relationship provides the structured catalogue alternative.

**Model context:** A bus/vehicle used by trips, with ownership, seat map, technical classification, availability and revenue rates.

## Definition

- Display label: **Carburant**.
- Django type: `CharField`.
- Model attribute: `fuel`; stored value attribute: `fuel`.
- Database column: `fuel` in `fleet_vehicle`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"DIESEL"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **8** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| DIESEL | Diesel |
| PETROL | Essence |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=8, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/models.py#L49).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
fuel = models.CharField("Carburant", max_length=8, choices=[("DIESEL", "Diesel"), ("PETROL", "Essence")], default="DIESEL")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
