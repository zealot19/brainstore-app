# ticketing.SeatHold.expires_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The expiration timestamp after which this temporary token, hold, booking job or entitlement must no longer be treated as current.

**Model context:** A short-lived seat lock while a clerk completes a sale; it is not a paid ticket.

## Definition

- Display label: **expires at**.
- Django type: `DateTimeField`.
- Model attribute: `expires_at`; stored value attribute: `expires_at`.
- Database column: `expires_at` in `ticketing_seathold`.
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

- [Declaration](../../../../apps/ticketing/models.py#L134).
- ORM reference: [filter()](../../../../apps/ticketing/services.py#L20).
- ORM reference: [update_or_create()](../../../../apps/ticketing/services.py#L25).
- ORM reference: [filter()](../../../../apps/ticketing/services.py#L119).
- ORM reference: [filter()](../../../../apps/transport/management/commands/booking_tick.py#L30).
- ORM reference: [filter()](../../../../apps/trips/services.py#L32).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
expires_at = models.DateTimeField()
```

---

[How the modules communicate](../../99-intermodule-communication.md)
