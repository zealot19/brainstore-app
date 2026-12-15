# sync.ChangeLog

The local append-only change outbox used to replicate registered model row changes between instances.

[Shared instance synchronization](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `sync_changelog`.
- Source: [Declaration](../../../../apps/sync/models.py#L10).
- Default ordering: `["created_at", "id"]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `BigAutoField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [entity](entity.md) | `CharField` | The registered Django model label associated with a replicated change/conflict. |
| [object_id](object_id.md) | `UUIDField` | The identifier paired with an object type/screen/entity to find the referenced business record; it is not automatically an enforced cross-model foreign key. |
| [op](op.md) | `CharField` | The replicated row operation code, such as upsert or deletion marker, interpreted by the sync apply service. |
| [payload](payload.md) | `JSONField` | The serialized full-row snapshot for an upsert. It carries fields/relationship identifiers allowed by the sync serializer; the delete operation carries identity/deletion context instead. |
| [version](version.md) | `DateTimeField` | The changed row’s updated_at timestamp used for replication conflict ordering. Despite the name, this is a DateTimeField, not the integer BaseModel.version counter. |
| [origin_node](origin_node.md) | `CharField` | The synchronization-node identifier that originally produced this row change. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
| [synced_at](synced_at.md) | `DateTimeField` | When the local change-log item was marked synchronized/acknowledged by the replication workflow. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

Additional model indexes:

```json
[
  {
    "name": "sync_change_synced__c2c4a7_idx",
    "fields": [
      "synced_at",
      "id"
    ]
  }
]
```

## Declared model methods

- [__str__()](../../../../apps/sync/models.py#L34).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
