# transport.ParcelType.min_price

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The lower permitted selling-price bound for the article or parcel/baggage category.

**Model context:** A parcel/baggage category with size limits, price bounds and usage restrictions.

## Definition

- Display label: **Prix minimum**.
- Django type: `PositiveIntegerField`.
- Model attribute: `min_price`; stored value attribute: `min_price`.
- Database column: `min_price` in `transport_parceltype`.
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

- [Declaration](../../../../apps/transport/models.py#L199).
- Model behavior: [clamp()](../../../../apps/transport/models.py#L216).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
min_price = models.PositiveIntegerField("Prix minimum", default=0)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
