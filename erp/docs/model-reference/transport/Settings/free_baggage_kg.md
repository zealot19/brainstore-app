# transport.Settings.free_baggage_kg

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The baggage-weight allowance covered before configured extra-weight/piece pricing applies.

**Model context:** Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules.

## Definition

- Display label: **Franchise bagage (kg)**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `free_baggage_kg`; stored value attribute: `free_baggage_kg`.
- Database column: `free_baggage_kg` in `transport_settings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `20`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L76).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
free_baggage_kg = models.PositiveSmallIntegerField("Franchise bagage (kg)", default=20)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
