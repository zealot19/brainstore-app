# sync.AgencyPresence.last_seen

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The latest agency heartbeat timestamp recorded by the central instance.

**Model context:** The master’s last heartbeat from an agency node.

## Definition

- Display label: **last seen**.
- Django type: `DateTimeField`.
- Model attribute: `last_seen`; stored value attribute: `last_seen`.
- Database column: `last_seen` in `sync_agencypresence`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- `auto_now=True`: a normal model save refreshes this timestamp. Queryset/bulk paths must be reviewed separately.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sync/models.py#L74).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
last_seen = models.DateTimeField(auto_now=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
