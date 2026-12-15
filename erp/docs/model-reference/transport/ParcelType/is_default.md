# transport.ParcelType.is_default

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether this reference is proposed as the default choice in its applicable selection flow.

**Model context:** A parcel/baggage category with size limits, price bounds and usage restrictions.

## Definition

- Display label: **Par défaut**.
- Django type: `BooleanField`.
- Model attribute: `is_default`; stored value attribute: `is_default`.
- Database column: `is_default` in `transport_parceltype`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L201).
- ORM reference: [filter()](../../../../apps/courier/screens.py#L184).
- ORM reference: [filter()](../../../../apps/courier/screens.py#L314).
- ORM reference: [filter()](../../../../apps/transport/screens.py#L177).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_default = models.BooleanField("Par défaut", default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
