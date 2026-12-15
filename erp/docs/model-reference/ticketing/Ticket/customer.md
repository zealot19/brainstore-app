# ticketing.Ticket.customer

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The optional loyalty customer matched to this passenger sale; the ticket also preserves its own passenger identity snapshot.

**Model context:** A passenger journey entitlement/reservation, assigned seat, sale-price snapshot and payment/cancellation state.

## Definition

- Display label: **customer**.
- Django type: `ForeignKey`.
- Model attribute: `customer`; stored value attribute: `customer_id`.
- Database column: `customer_id` in `ticketing_ticket`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [ticketing.Customer](../Customer/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"tickets"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/ticketing/models.py#L74).
- ORM reference: [__init__()](../../../../apps/ticketing/services.py#L162).
- ORM reference: [create()](../../../../apps/ticketing/services.py#L182).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
customer = models.ForeignKey(Customer, null=True, blank=True, on_delete=models.SET_NULL, related_name="tickets")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
