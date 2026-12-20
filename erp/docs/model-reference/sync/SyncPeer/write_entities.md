# sync.SyncPeer.write_entities

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Explicit allowlist of upstream model labels this peer may propose; it does not override master-owned restrictions.

**Model context:** Revocable company/branch/node replication credential with explicit model read/write grants and a token digest.

## Definition

- Display label: **write entities**.
- Django type: `JSONField`.
- Model attribute: `write_entities`; stored value attribute: `write_entities`.
- Database column: `write_entities` in `sync_syncpeer`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.list` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sync/models.py#L171).
- Model behavior: [clean()](../../../../apps/sync/models.py#L179).
- ORM reference: [__init__()](../../../../apps/sync/management/commands/sync_peer.py#L37).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
write_entities = models.JSONField(default=list, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
