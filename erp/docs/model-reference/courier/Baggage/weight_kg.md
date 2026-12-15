# courier.Baggage.weight_kg

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The mass normalized to kilograms for limits/pricing, distinct from any originally entered unit.

**Model context:** Baggage accompanying a trip/passenger, its collected price and withdrawal evidence.

## Definition

- Display label: **Poids (kg)**.
- Django type: `DecimalField`.
- Model attribute: `weight_kg`; stored value attribute: `weight_kg`.
- Database column: `weight_kg` in `courier_baggage`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **9** total digits, **3** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/courier/models.py#L27).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
weight_kg = models.DecimalField("Poids (kg)", max_digits=9, decimal_places=3, null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
