# transport.Fare.to_station

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this transport.Fare record to its associated station (transport.Station). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A dated, currency-specific price for a route/station pair, fare class and one-way/return journey.

## Definition

- Display label: **Destination**.
- Django type: `ForeignKey`.
- Model attribute: `to_station`; stored value attribute: `to_station_id`.
- Database column: `to_station_id` in `transport_fare`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [transport.Station](../Station/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L290).
- Model behavior: [__str__()](../../../../apps/transport/models.py#L304).
- ORM reference: [filter()](../../../../apps/transport/services.py#L85).
- ORM reference: [filter()](../../../../apps/transport/services.py#L128).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
to_station = models.ForeignKey(Station, on_delete=models.PROTECT, related_name="+", verbose_name="Destination")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
