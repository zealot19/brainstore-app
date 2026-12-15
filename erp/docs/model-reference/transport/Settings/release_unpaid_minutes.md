# transport.Settings.release_unpaid_minutes

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The unpaid-reservation release delay in minutes. Blank/null can fall back to the configured tolerated-lateness rule where implemented.

**Model context:** Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules.

## Definition

- Display label: **Libération des sièges non payés (min avant départ)**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `release_unpaid_minutes`; stored value attribute: `release_unpaid_minutes`.
- Database column: `release_unpaid_minutes` in `transport_settings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `30`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L73).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
release_unpaid_minutes = models.PositiveSmallIntegerField("Libération des sièges non payés (min avant départ)", default=30)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
