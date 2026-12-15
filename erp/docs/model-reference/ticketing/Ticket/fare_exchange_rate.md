# ticketing.Ticket.fare_exchange_rate

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The exchange-rate factor captured at ticket sale so later currency-rate changes do not silently reprice that ticket.

**Model context:** A passenger journey entitlement/reservation, assigned seat, sale-price snapshot and payment/cancellation state.

## Definition

- Display label: **Taux appliqué**.
- Django type: `DecimalField`.
- Model attribute: `fare_exchange_rate`; stored value attribute: `fare_exchange_rate`.
- Database column: `fare_exchange_rate` in `ticketing_ticket`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `1`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **18** total digits, **6** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/ticketing/models.py#L61).
- ORM reference: [__init__()](../../../../apps/ticketing/services.py#L162).
- ORM reference: [create()](../../../../apps/ticketing/services.py#L182).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
fare_exchange_rate = models.DecimalField("Taux appliqué", max_digits=18, decimal_places=6, default=1)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
