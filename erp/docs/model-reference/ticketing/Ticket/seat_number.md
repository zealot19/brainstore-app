# ticketing.Ticket.seat_number

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The numbered passenger seat assigned or temporarily held on a trip.

**Model context:** A passenger journey entitlement/reservation, assigned seat, sale-price snapshot and payment/cancellation state.

## Definition

- Display label: **Siège**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `seat_number`; stored value attribute: `seat_number`.
- Database column: `seat_number` in `ticketing_ticket`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/ticketing/models.py#L73).
- ORM reference: [__init__()](../../../../apps/ticketing/services.py#L162).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
seat_number = models.PositiveSmallIntegerField("Siège", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
