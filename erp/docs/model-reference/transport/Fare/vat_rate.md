# transport.Fare.vat_rate

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The VAT percentage used when calculating this transaction’s tax snapshot; it is configuration, not proof of the legally applicable rate.

**Model context:** A dated, currency-specific price for a route/station pair, fare class and one-way/return journey.

## Definition

- Display label: **TVA (%)**.
- Django type: `DecimalField`.
- Model attribute: `vat_rate`; stored value attribute: `vat_rate`.
- Database column: `vat_rate` in `transport_fare`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **6** total digits, **3** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L295).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
vat_rate = models.DecimalField("TVA (%)", max_digits=6, decimal_places=3, default=0)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
