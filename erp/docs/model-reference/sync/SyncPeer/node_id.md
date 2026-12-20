# sync.SyncPeer.node_id

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Explicit branch-node identity tied to this peer, independent of the bearer token.

**Model context:** Revocable company/branch/node replication credential with explicit model read/write grants and a token digest.

## Definition

- Display label: **node id**.
- Django type: `CharField`.
- Model attribute: `node_id`; stored value attribute: `node_id`.
- Database column: `node_id` in `sync_syncpeer`.
- Primary key: **False**; individually unique: **True**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **100** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=100, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sync/models.py#L168).
- ORM reference: [filter()](../../../../apps/sync/management/commands/sync_peer.py#L30).
- ORM reference: [filter()](../../../../apps/sync/management/commands/sync_peer.py#L35).
- ORM reference: [__init__()](../../../../apps/sync/management/commands/sync_peer.py#L37).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
node_id = models.CharField(max_length=100, unique=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
