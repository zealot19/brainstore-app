# fleet.Vehicle.baggage_retention_rate

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The vehicle-specific company retention percentage for baggage revenue, when supplied.

**Model context:** A bus/vehicle used by trips, with ownership, seat map, technical classification, availability and revenue rates.

## Definition

- Display label: **Taux retenu bagages**.
- Django type: `DecimalField`.
- Model attribute: `baggage_retention_rate`; stored value attribute: `baggage_retention_rate`.
- Database column: `baggage_retention_rate` in `fleet_vehicle`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **6** total digits, **3** decimal places.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=100, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..
- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/models.py#L82).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
baggage_retention_rate = models.DecimalField('Taux retenu bagages', max_digits=6, decimal_places=3, null=True, blank=True, validators=RATE)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
