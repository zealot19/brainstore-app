# courier.Baggage.ticket

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this courier.Baggage record to its associated ticket (ticketing.Ticket). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** Baggage accompanying a trip/passenger, its collected price and withdrawal evidence.

## Definition

- Display label: **Billet du voyageur**.
- Django type: `ForeignKey`.
- Model attribute: `ticket`; stored value attribute: `ticket_id`.
- Database column: `ticket_id` in `courier_baggage`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [ticketing.Ticket](../../ticketing/Ticket/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"baggage"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/courier/models.py#L20).
- ORM reference: [filter()](../../../../apps/ticketing/services.py#L274).
- ORM reference: [filter()](../../../../apps/trips/services.py#L472).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
ticket = models.ForeignKey("ticketing.Ticket", null=True, blank=True, on_delete=models.SET_NULL, related_name="baggage",
                               verbose_name="Billet du voyageur")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
