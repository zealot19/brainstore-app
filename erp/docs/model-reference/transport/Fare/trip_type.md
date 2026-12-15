# transport.Fare.trip_type

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The fare/ticket classification as one-way or return journey.

**Model context:** A dated, currency-specific price for a route/station pair, fare class and one-way/return journey.

## Definition

- Display label: **Type de voyage**.
- Django type: `CharField`.
- Model attribute: `trip_type`; stored value attribute: `trip_type`.
- Database column: `trip_type` in `transport_fare`.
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

- [Declaration](../../../../apps/transport/models.py#L292).
- ORM reference: [filter()](../../../../apps/transport/services.py#L85).
- ORM reference: [filter()](../../../../apps/transport/services.py#L128).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
trip_type = models.CharField("Type de voyage", max_length=8, choices=TRIP_TYPES, default="ONE_WAY")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
