# courier.Parcel.volume_m3

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The recorded volume in cubic metres used for category limits and freight/baggage handling.

**Model context:** A freight shipment from origin to destination, with dispatch, receipt, damage/loss and handover quantities.

## Definition

- Display label: **Volume (m³)**.
- Django type: `DecimalField`.
- Model attribute: `volume_m3`; stored value attribute: `volume_m3`.
- Database column: `volume_m3` in `courier_parcel`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **12** total digits, **3** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/courier/models.py#L70).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
volume_m3 = models.DecimalField('Volume (m³)', max_digits=12, decimal_places=3, null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
