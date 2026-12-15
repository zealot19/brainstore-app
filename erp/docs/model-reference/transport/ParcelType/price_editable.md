# transport.ParcelType.price_editable

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether an authorized clerk can edit the parcel/baggage category’s proposed price in its entry flow.

**Model context:** A parcel/baggage category with size limits, price bounds and usage restrictions.

## Definition

- Display label: **Prix modifiable dans la fourchette**.
- Django type: `BooleanField`.
- Model attribute: `price_editable`; stored value attribute: `price_editable`.
- Database column: `price_editable` in `transport_parceltype`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `true`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L202).
- Model behavior: [clamp()](../../../../apps/transport/models.py#L216).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
price_editable = models.BooleanField("Prix modifiable dans la fourchette", default=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
