# ticketing.Ticket.is_return_leg

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Identifies the ticket as the return segment of an outward/return pair.

**Model context:** A passenger journey entitlement/reservation, assigned seat, sale-price snapshot and payment/cancellation state.

## Definition

- Display label: **is return leg**.
- Django type: `BooleanField`.
- Model attribute: `is_return_leg`; stored value attribute: `is_return_leg`.
- Database column: `is_return_leg` in `ticketing_ticket`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/ticketing/models.py#L85).
- Model behavior: [is_open_return()](../../../../apps/ticketing/models.py#L124).
- ORM reference: [create()](../../../../apps/ticketing/services.py#L182).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_return_leg = models.BooleanField(default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
