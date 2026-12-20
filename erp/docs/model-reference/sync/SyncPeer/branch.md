# sync.SyncPeer.branch

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access.

**Model context:** Revocable company/branch/node replication credential with explicit model read/write grants and a token digest.

## Definition

- Display label: **branch**.
- Django type: `ForeignKey`.
- Model attribute: `branch`; stored value attribute: `branch_id`.
- Database column: `branch_id` in `sync_syncpeer`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [core.Branch](../../core/Branch/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"sync_peers"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sync/models.py#L167).
- Model behavior: [clean()](../../../../apps/sync/models.py#L179).
- ORM reference: [__init__()](../../../../apps/sync/management/commands/sync_peer.py#L37).
- ORM reference: [select_related()](../../../../apps/sync/security.py#L71).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
branch = models.ForeignKey('core.Branch', on_delete=models.PROTECT, related_name='sync_peers')
```

---

[How the modules communicate](../../99-intermodule-communication.md)
