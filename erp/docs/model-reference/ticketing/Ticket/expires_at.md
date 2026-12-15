# ticketing.Ticket.expires_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The expiration timestamp after which this temporary token, hold, booking job or entitlement must no longer be treated as current.

**Model context:** A passenger journey entitlement/reservation, assigned seat, sale-price snapshot and payment/cancellation state.

## Definition

- Display label: **Valide jusqu'au**.
- Django type: `DateTimeField`.
- Model attribute: `expires_at`; stored value attribute: `expires_at`.
- Database column: `expires_at` in `ticketing_ticket`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/ticketing/models.py#L59).
- ORM reference: [__init__()](../../../../apps/ticketing/services.py#L162).
- ORM reference: [create()](../../../../apps/ticketing/services.py#L182).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
expires_at = models.DateTimeField("Valide jusqu'au", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
