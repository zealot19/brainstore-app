# transport.ParcelType.max_volume_m3

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The parcel/baggage category’s maximum permitted volume in cubic metres.

**Model context:** A parcel/baggage category with size limits, price bounds and usage restrictions.

## Definition

- Display label: **Volume maximal (m³)**.
- Django type: `DecimalField`.
- Model attribute: `max_volume_m3`; stored value attribute: `max_volume_m3`.
- Database column: `max_volume_m3` in `transport_parceltype`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **12** total digits, **3** decimal places.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0.001, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L197).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
max_volume_m3 = models.DecimalField("Volume maximal (m³)", max_digits=12, decimal_places=3, null=True, blank=True, validators=[MinValueValidator(0.001)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
