# transport.Fare.price

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The price charged or offered by this item/rule. Model context determines whether it is a unit price, fixed fare or total fee.

**Model context:** A dated, currency-specific price for a route/station pair, fare class and one-way/return journey.

## Definition

- Display label: **Tarif (TTC)**.
- Django type: `PositiveIntegerField`.
- Model attribute: `price`; stored value attribute: `price`.
- Database column: `price` in `transport_fare`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=1, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L294).
- Model behavior: [__str__()](../../../../apps/transport/models.py#L304).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
price = models.PositiveIntegerField("Tarif (TTC)", validators=[MinValueValidator(1)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
