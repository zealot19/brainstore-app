# ticketing.SeatHold.trip

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this ticketing.SeatHold record to its associated trip (trips.Trip). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A short-lived seat lock while a clerk completes a sale; it is not a paid ticket.

## Definition

- Display label: **trip**.
- Django type: `ForeignKey`.
- Model attribute: `trip`; stored value attribute: `trip_id`.
- Database column: `trip_id` in `ticketing_seathold`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [trips.Trip](../../trips/Trip/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"holds"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/ticketing/models.py#L131).
- ORM reference: [update_or_create()](../../../../apps/ticketing/services.py#L25).
- ORM reference: [filter()](../../../../apps/ticketing/services.py#L31).
- ORM reference: [filter()](../../../../apps/ticketing/services.py#L119).
- ORM reference: [filter()](../../../../apps/ticketing/services.py#L176).
- ORM reference: [filter()](../../../../apps/trips/services.py#L32).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
trip = models.ForeignKey("trips.Trip", on_delete=models.CASCADE, related_name="holds")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
