# sync.SyncConflict

A recorded disagreement between local/remote row versions and the resolution taken.

[Shared instance synchronization](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `sync_syncconflict`.
- Source: [Declaration](../../../../apps/sync/models.py#L136).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [fingerprint](fingerprint.md) | `CharField` | Stable digest of the quarantined stock attempt identity/content used to avoid duplicate conflict evidence. |
| [resolved_at](resolved_at.md) | `DateTimeField` | Time an authorized reviewer recorded the explicit reconciliation decision. |
| [resolved_by](resolved_by.md) | `ForeignKey` | Links this sync.SyncConflict record to its associated Utilisateur (iam.User). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [resolution_reason](resolution_reason.md) | `CharField` | Reviewer explanation and supporting reconciliation references retained with the decision. |
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [batch](batch.md) | `ForeignKey` | Links this sync.SyncConflict record to its associated sync batch (sync.SyncBatch). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [entity](entity.md) | `CharField` | The registered Django model label associated with a replicated change/conflict. |
| [object_id](object_id.md) | `CharField` | The identifier paired with an object type/screen/entity to find the referenced business record; it is not automatically an enforced cross-model foreign key. |
| [local_version](local_version.md) | `DateTimeField` | The local row’s timestamp used in conflict comparison, not its integer revision counter. |
| [remote_version](remote_version.md) | `DateTimeField` | The incoming row’s timestamp used in conflict comparison. |
| [resolution](resolution.md) | `CharField` | The recorded decision applied to a synchronization conflict. |
| [details](details.md) | `JSONField` | Structured diagnostic context saved for the conflict, such as the relevant change and resolution details; this is evidence, not a second authoritative business row. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_sync_conflict_fingerprint

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_sync_conflict_fingerprint",
  "fields": [
    "fingerprint"
  ],
  "definition": {
    "name": "uniq_sync_conflict_fingerprint",
    "fields": [
      "fingerprint"
    ],
    "condition": "(NOT (AND: ('fingerprint', '')))"
  }
}
```


## Declared model methods

- [entity_label()](../../../../apps/sync/models.py#L155).

## Computed properties (not stored fields)

### entity_label

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/sync/models.py#L155)

```python
def entity_label(self):
        return {'business.stocklot':'Lot de stock','business.stockmove':'Mouvement de stock',
                'business.stockcount':'Inventaire','business.transformation':'Transformation'}.get(self.entity,self.entity)
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [sync.RejectedStockAttempt.conflict](../RejectedStockAttempt/conflict.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
