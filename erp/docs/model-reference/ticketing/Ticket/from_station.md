# ticketing.Ticket.from_station

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this ticketing.Ticket record to its associated station (transport.Station). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A passenger journey entitlement/reservation, assigned seat, sale-price snapshot and payment/cancellation state.

## Definition

- Display label: **from station**.
- Django type: `ForeignKey`.
- Model attribute: `from_station`; stored value attribute: `from_station_id`.
- Database column: `from_station_id` in `ticketing_ticket`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [transport.Station](../../transport/Station/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/ticketing/models.py#L80).
- ORM reference: [__init__()](../../../../apps/ticketing/services.py#L162).
- ORM reference: [create()](../../../../apps/ticketing/services.py#L182).
- ORM reference: [select_related()](../../../../apps/ticketing/views.py#L170).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
from_station = models.ForeignKey("transport.Station", on_delete=models.PROTECT, related_name="+")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
