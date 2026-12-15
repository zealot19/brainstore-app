# ticketing.Ticket.payment_mode

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The selected tender/payment method used to interpret the transaction; selecting a mode alone does not collect money.

**Model context:** A passenger journey entitlement/reservation, assigned seat, sale-price snapshot and payment/cancellation state.

## Definition

- Display label: **Mode**.
- Django type: `CharField`.
- Model attribute: `payment_mode`; stored value attribute: `payment_mode`.
- Database column: `payment_mode` in `ticketing_ticket`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"CASH"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/ticketing/models.py#L95).
- Model behavior: [get_payment_mode_display()](../../../../apps/ticketing/models.py#L55).
- ORM reference: [__init__()](../../../../apps/ticketing/services.py#L162).
- ORM reference: [create()](../../../../apps/ticketing/services.py#L182).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
payment_mode = models.CharField("Mode", max_length=20, default="CASH")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
