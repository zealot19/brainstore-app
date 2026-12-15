# transport.Settings.parcel_value_rate

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The declared-value percentage/component used in configured parcel pricing.

**Model context:** Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules.

## Definition

- Display label: **Colis : part de la valeur déclarée (%)**.
- Django type: `DecimalField`.
- Model attribute: `parcel_value_rate`; stored value attribute: `parcel_value_rate`.
- Database column: `parcel_value_rate` in `transport_settings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `1`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **6** total digits, **3** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L86).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
parcel_value_rate = models.DecimalField("Colis : part de la valeur déclarée (%)", max_digits=6, decimal_places=3, default=1)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
