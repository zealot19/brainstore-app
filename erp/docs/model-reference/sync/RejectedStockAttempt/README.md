# sync.RejectedStockAttempt

Preserved fingerprint of a specific stock attempt explicitly rejected after authorized reconciliation, allowing safe retry of the rest of its batch.

[Shared instance synchronization](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `sync_rejectedstockattempt`.
- Source: [Declaration](../../../../apps/sync/models.py#L191).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [fingerprint](fingerprint.md) | `CharField` | Digest identity of the exact rejected stock attempt; its presence skips only that attempt on retry, not unrelated batch records. |
| [conflict](conflict.md) | `ForeignKey` | Links this sync.RejectedStockAttempt record to its associated sync conflict (sync.SyncConflict). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
