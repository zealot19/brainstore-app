# ticketing.SeatHold.seat_number

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The numbered passenger seat assigned or temporarily held on a trip.

**Model context:** A short-lived seat lock while a clerk completes a sale; it is not a paid ticket.

## Definition

- Display label: **seat number**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `seat_number`; stored value attribute: `seat_number`.
- Database column: `seat_number` in `ticketing_seathold`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/ticketing/models.py#L132).
- ORM reference: [update_or_create()](../../../../apps/ticketing/services.py#L25).
- ORM reference: [filter()](../../../../apps/ticketing/services.py#L31).
- ORM reference: [filter()](../../../../apps/ticketing/services.py#L119).
- ORM reference: [filter()](../../../../apps/ticketing/services.py#L176).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
seat_number = models.PositiveSmallIntegerField()
```

---

[How the modules communicate](../../99-intermodule-communication.md)
