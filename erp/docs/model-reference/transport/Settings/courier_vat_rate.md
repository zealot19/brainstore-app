# transport.Settings.courier_vat_rate

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The VAT percentage configured for parcel/baggage accounting calculations.

**Model context:** Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules.

## Definition

- Display label: **Taux de TVA messagerie (%)**.
- Django type: `DecimalField`.
- Model attribute: `courier_vat_rate`; stored value attribute: `courier_vat_rate`.
- Database column: `courier_vat_rate` in `transport_settings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `19.25`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **6** total digits, **3** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L79).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
courier_vat_rate = models.DecimalField("Taux de TVA messagerie (%)", max_digits=6, decimal_places=3, default=19.25)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
