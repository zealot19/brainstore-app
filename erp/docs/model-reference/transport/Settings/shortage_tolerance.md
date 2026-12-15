# transport.Settings.shortage_tolerance

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The allowed cash shortage before the configured explanation/control policy is triggered.

**Model context:** Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules.

## Definition

- Display label: **Manquant toléré (XAF)**.
- Django type: `PositiveIntegerField`.
- Model attribute: `shortage_tolerance`; stored value attribute: `shortage_tolerance`.
- Database column: `shortage_tolerance` in `transport_settings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `2000`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L61).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
shortage_tolerance = models.PositiveIntegerField("Manquant toléré (XAF)", default=2000)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
