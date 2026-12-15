# courier.Parcel.weight_kg

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The mass normalized to kilograms for limits/pricing, distinct from any originally entered unit.

**Model context:** A freight shipment from origin to destination, with dispatch, receipt, damage/loss and handover quantities.

## Definition

- Display label: **weight kg**.
- Django type: `DecimalField`.
- Model attribute: `weight_kg`; stored value attribute: `weight_kg`.
- Database column: `weight_kg` in `courier_parcel`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `1`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Numeric precision: **9** total digits, **3** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/courier/models.py#L75).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
weight_kg = models.DecimalField(max_digits=9, decimal_places=3, default=1, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
