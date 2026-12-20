# sync.SyncPeer.revoked_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Recorded revocation time; a revoked credential cannot authenticate.

**Model context:** Revocable company/branch/node replication credential with explicit model read/write grants and a token digest.

## Definition

- Display label: **revoked at**.
- Django type: `DateTimeField`.
- Model attribute: `revoked_at`; stored value attribute: `revoked_at`.
- Database column: `revoked_at` in `sync_syncpeer`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sync/models.py#L173).
- ORM reference: [filter()](../../../../apps/sync/management/commands/sync_peer.py#L30).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
revoked_at = models.DateTimeField(null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
