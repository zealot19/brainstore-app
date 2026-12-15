# transport.Settings.archiving_enabled

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Enables the configured transport archiving policy; the per-record age thresholds are separate settings.

**Model context:** Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules.

## Definition

- Display label: **Archivage automatique**.
- Django type: `BooleanField`.
- Model attribute: `archiving_enabled`; stored value attribute: `archiving_enabled`.
- Database column: `archiving_enabled` in `transport_settings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `true`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

**Source comment:** Archivage

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L43).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
archiving_enabled = models.BooleanField("Archivage automatique", default=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
