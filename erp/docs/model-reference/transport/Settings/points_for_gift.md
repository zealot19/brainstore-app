# transport.Settings.points_for_gift

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The point cost/threshold configured for a loyalty reward redemption.

**Model context:** Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules.

## Definition

- Display label: **Points pour un cadeau**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `points_for_gift`; stored value attribute: `points_for_gift`.
- Database column: `points_for_gift` in `transport_settings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `100`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=1, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L40).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
points_for_gift = models.PositiveSmallIntegerField("Points pour un cadeau", default=100, validators=[MinValueValidator(1)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
