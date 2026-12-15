# ticketing.Ticket.trip_type

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The fare/ticket classification as one-way or return journey.

**Model context:** A passenger journey entitlement/reservation, assigned seat, sale-price snapshot and payment/cancellation state.

## Definition

- Display label: **Type**.
- Django type: `CharField`.
- Model attribute: `trip_type`; stored value attribute: `trip_type`.
- Database column: `trip_type` in `ticketing_ticket`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"ONE_WAY"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **8** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| ONE_WAY | Aller simple |
| RETURN | Aller-retour |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=8, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/ticketing/models.py#L83).
- ORM reference: [__init__()](../../../../apps/ticketing/services.py#L162).
- ORM reference: [create()](../../../../apps/ticketing/services.py#L182).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
trip_type = models.CharField("Type", max_length=8, choices=[("ONE_WAY", "Aller simple"), ("RETURN", "Aller-retour")],
                                 default="ONE_WAY")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
