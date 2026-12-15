# sync.AgencyPresence.agency

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this sync.AgencyPresence record to its associated Agence (core.Branch). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** The master’s last heartbeat from an agency node.

## Definition

- Display label: **agency**.
- Django type: `OneToOneField`.
- Model attribute: `agency`; stored value attribute: `agency_id`.
- Database column: `agency_id` in `sync_agencypresence`.
- Primary key: **False**; individually unique: **True**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [core.Branch](../../core/Branch/README.md).
- Cardinality: **one to one**.
- Reverse accessor configuration: `"sync_presence"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sync/models.py#L71).
- ORM reference: [update_or_create()](../../../../apps/sync/presence.py#L11).
- ORM reference: [filter()](../../../../apps/sync/presence.py#L17).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
agency = models.OneToOneField("core.Branch", on_delete=models.CASCADE, related_name="sync_presence")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
