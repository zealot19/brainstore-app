# ticketing.LoyaltyMove.points

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The signed loyalty-point change for this event; positive and negative adjustments affect the customer’s balance in opposite directions.

**Model context:** A signed points adjustment with its reason and optional originating ticket.

## Definition

- Display label: **points**.
- Django type: `IntegerField`.
- Model attribute: `points`; stored value attribute: `points`.
- Database column: `points` in `ticketing_loyaltymove`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=-9223372036854775808, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/ticketing/models.py#L43).
- ORM reference: [create()](../../../../apps/ticketing/services.py#L58).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
points = models.IntegerField()
```

---

[How the modules communicate](../../99-intermodule-communication.md)
