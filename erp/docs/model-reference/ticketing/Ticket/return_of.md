# ticketing.Ticket.return_of

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The outward ticket for this paired return ticket. A return leg may remain open without an assigned trip.

**Model context:** A passenger journey entitlement/reservation, assigned seat, sale-price snapshot and payment/cancellation state.

## Definition

- Display label: **return of**.
- Django type: `OneToOneField`.
- Model attribute: `return_of`; stored value attribute: `return_of_id`.
- Database column: `return_of_id` in `ticketing_ticket`.
- Primary key: **False**; individually unique: **True**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [ticketing.Ticket](README.md).
- Cardinality: **one to one**.
- Reverse accessor configuration: `"return_leg"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/ticketing/models.py#L86).
- ORM reference: [create()](../../../../apps/ticketing/services.py#L182).
- ORM reference: [filter()](../../../../apps/ticketing/services.py#L225).
- ORM reference: [filter()](../../../../apps/trips/services.py#L346).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
return_of = models.OneToOneField("self", null=True, blank=True, on_delete=models.SET_NULL, related_name="return_leg")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
