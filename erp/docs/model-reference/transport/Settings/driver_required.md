# transport.Settings.driver_required

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Requires an eligible driver in the trip crew for the relevant departure checks.

**Model context:** Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules.

## Definition

- Display label: **Chauffeur affecté obligatoire au départ**.
- Django type: `BooleanField`.
- Model attribute: `driver_required`; stored value attribute: `driver_required`.
- Database column: `driver_required` in `transport_settings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `true`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L78).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
driver_required = models.BooleanField("Chauffeur affecté obligatoire au départ", default=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
