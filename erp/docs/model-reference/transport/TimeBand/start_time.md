# transport.TimeBand.start_time

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The beginning local time of a named transport time band.

**Model context:** A named departure-time interval used to classify planning slots and trips.

## Definition

- Display label: **Début**.
- Django type: `TimeField`.
- Model attribute: `start_time`; stored value attribute: `start_time`.
- Database column: `start_time` in `transport_timeband`.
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

- [Declaration](../../../../apps/transport/models.py#L324).
- Model behavior: [contains()](../../../../apps/transport/models.py#L336).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
start_time = models.TimeField("Début")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
