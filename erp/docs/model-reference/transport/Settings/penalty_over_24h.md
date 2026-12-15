# transport.Settings.penalty_over_24h

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured ticket-cancellation deduction percentage for the more-than-24-hours timing band.

**Model context:** Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules.

## Definition

- Display label: **Pénalité d'annulation ≥ 24 h avant départ (%)**.
- Django type: `DecimalField`.
- Model attribute: `penalty_over_24h`; stored value attribute: `penalty_over_24h`.
- Database column: `penalty_over_24h` in `transport_settings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **6** total digits, **3** decimal places.

**Source comment:** Annulation (pénalités) — grille par délai avant départ

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L81).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
penalty_over_24h = models.DecimalField("Pénalité d'annulation ≥ 24 h avant départ (%)", max_digits=6, decimal_places=3, default=0)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
