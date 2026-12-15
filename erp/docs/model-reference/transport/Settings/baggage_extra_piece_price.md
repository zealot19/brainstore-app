# transport.Settings.baggage_extra_piece_price

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured extra-piece charge used by baggage pricing.

**Model context:** Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules.

## Definition

- Display label: **Bagage : prix par pièce supplémentaire (XAF)**.
- Django type: `PositiveIntegerField`.
- Model attribute: `baggage_extra_piece_price`; stored value attribute: `baggage_extra_piece_price`.
- Database column: `baggage_extra_piece_price` in `transport_settings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `1000`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L89).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
baggage_extra_piece_price = models.PositiveIntegerField("Bagage : prix par pièce supplémentaire (XAF)", default=1000)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
