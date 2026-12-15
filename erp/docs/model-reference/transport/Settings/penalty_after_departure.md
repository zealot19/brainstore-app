# transport.Settings.penalty_after_departure

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured ticket-cancellation deduction percentage for the after-departure timing band where cancellation is allowed.

**Model context:** Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules.

## Definition

- Display label: **Pénalité après départ / non-partant (%)**.
- Django type: `DecimalField`.
- Model attribute: `penalty_after_departure`; stored value attribute: `penalty_after_departure`.
- Database column: `penalty_after_departure` in `transport_settings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `100`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **6** total digits, **3** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L83).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
penalty_after_departure = models.DecimalField("Pénalité après départ / non-partant (%)", max_digits=6, decimal_places=3, default=100)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
