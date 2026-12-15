# transport.SeatMap.seats_count

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The number of usable numbered seats computed from the stored layout/snapshot.

**Model context:** A reusable physical seating-grid definition with a computed usable-seat count.

## Definition

- Display label: **Sièges**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `seats_count`; stored value attribute: `seats_count`.
- Database column: `seats_count` in `transport_seatmap`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L145).
- Model behavior: [__str__()](../../../../apps/transport/models.py#L153).
- Model behavior: [normalize()](../../../../apps/transport/models.py#L156).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
seats_count = models.PositiveSmallIntegerField("Sièges", default=0)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
