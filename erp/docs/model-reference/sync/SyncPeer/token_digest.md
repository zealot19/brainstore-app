# sync.SyncPeer.token_digest

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

One-way digest of the randomly provisioned peer credential; plaintext tokens are not stored here.

**Model context:** Revocable company/branch/node replication credential with explicit model read/write grants and a token digest.

## Definition

- Display label: **token digest**.
- Django type: `CharField`.
- Model attribute: `token_digest`; stored value attribute: `token_digest`.
- Database column: `token_digest` in `sync_syncpeer`.
- Primary key: **False**; individually unique: **True**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **64** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=64, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sync/models.py#L169).
- ORM reference: [__init__()](../../../../apps/sync/management/commands/sync_peer.py#L37).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
token_digest = models.CharField(max_length=64, unique=True, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
