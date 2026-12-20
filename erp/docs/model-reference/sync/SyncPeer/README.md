# sync.SyncPeer

Revocable company/branch/node replication credential with explicit model read/write grants and a token digest.

[Shared instance synchronization](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `sync_syncpeer`.
- Source: [Declaration](../../../../apps/sync/models.py#L163).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [node_id](node_id.md) | `CharField` | Explicit branch-node identity tied to this peer, independent of the bearer token. |
| [token_digest](token_digest.md) | `CharField` | One-way digest of the randomly provisioned peer credential; plaintext tokens are not stored here. |
| [read_entities](read_entities.md) | `JSONField` | Explicit allowlist of model labels this peer may receive, still subject to company/branch/FK/direction checks. |
| [write_entities](write_entities.md) | `JSONField` | Explicit allowlist of upstream model labels this peer may propose; it does not override master-owned restrictions. |
| [expires_at](expires_at.md) | `DateTimeField` | Time after which the server refuses the peer credential. |
| [revoked_at](revoked_at.md) | `DateTimeField` | Recorded revocation time; a revoked credential cannot authenticate. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_live_peer_branch

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_live_peer_branch",
  "fields": [
    "branch"
  ],
  "definition": {
    "name": "uniq_live_peer_branch",
    "fields": [
      "branch"
    ],
    "condition": "(AND: ('revoked_at__isnull', True))"
  }
}
```


## Declared model methods

- [clean()](../../../../apps/sync/models.py#L179).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
