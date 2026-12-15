# transport.Settings.parcel_long_distance_factor

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The multiplier applied when a parcel route meets the configured long-distance condition.

**Model context:** Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules.

## Definition

- Display label: **Colis : coefficient longue distance**.
- Django type: `DecimalField`.
- Model attribute: `parcel_long_distance_factor`; stored value attribute: `parcel_long_distance_factor`.
- Database column: `parcel_long_distance_factor` in `transport_settings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `1.4`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **5** total digits, **2** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L88).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
parcel_long_distance_factor = models.DecimalField("Colis : coefficient longue distance", max_digits=5, decimal_places=2, default=1.4)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
