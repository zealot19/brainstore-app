# ticketing.Ticket.transit_fee

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The extra transit fee added to the fare/charged price according to the ticket/fare flow.

**Model context:** A passenger journey entitlement/reservation, assigned seat, sale-price snapshot and payment/cancellation state.

## Definition

- Display label: **transit fee**.
- Django type: `PositiveIntegerField`.
- Model attribute: `transit_fee`; stored value attribute: `transit_fee`.
- Database column: `transit_fee` in `ticketing_ticket`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/ticketing/models.py#L89).
- ORM reference: [__init__()](../../../../apps/ticketing/services.py#L162).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
transit_fee = models.PositiveIntegerField(default=0)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
