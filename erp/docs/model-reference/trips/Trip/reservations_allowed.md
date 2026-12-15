# trips.Trip.reservations_allowed

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The maximum number of unpaid reservations permitted on the actual trip, according to its sales controls.

**Model context:** An actual planned/departed/arrived journey with frozen seating, crew, sales controls and execution timestamps.

## Definition

- Display label: **Réservations sans paiement**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `reservations_allowed`; stored value attribute: `reservations_allowed`.
- Database column: `reservations_allowed` in `trips_trip`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `5`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/trips/models.py#L123).
- ORM reference: [__init__()](../../../../apps/trips/services.py#L399).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
reservations_allowed = models.PositiveSmallIntegerField("Réservations sans paiement", default=5)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
