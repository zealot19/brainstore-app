# ticketing.Ticket.phone

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A contact telephone number used to identify/contact the person or organization; it may also supply notification recipients.

**Model context:** A passenger journey entitlement/reservation, assigned seat, sale-price snapshot and payment/cancellation state.

## Definition

- Display label: **Téléphone**.
- Django type: `CharField`.
- Model attribute: `phone`; stored value attribute: `phone`.
- Database column: `phone` in `ticketing_ticket`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/ticketing/models.py#L76).
- ORM reference: [filter()](../../../../apps/ticketing/screens.py#L206).
- ORM reference: [__init__()](../../../../apps/ticketing/services.py#L162).
- ORM reference: [create()](../../../../apps/ticketing/services.py#L182).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
phone = models.CharField("Téléphone", max_length=20, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
