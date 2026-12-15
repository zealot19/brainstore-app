# trips.Trip.seat_layout

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A copy of the seat-map layout frozen for this particular trip so later edits to the reusable map do not silently change sold/blocked seats.

**Model context:** An actual planned/departed/arrived journey with frozen seating, crew, sales controls and execution timestamps.

## Definition

- Display label: **seat layout**.
- Django type: `JSONField`.
- Model attribute: `seat_layout`; stored value attribute: `seat_layout`.
- Database column: `seat_layout` in `trips_trip`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.list` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/trips/models.py#L113).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
seat_layout = models.JSONField(default=list, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
