# sync.SyncBatch

A summary of one push/pull synchronization run and its operation/error counts.

[Shared instance synchronization](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `sync_syncbatch`.
- Source: [Declaration](../../../../apps/sync/models.py#L106).
- Default ordering: `["-started_at"]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [direction](direction.md) | `CharField` | The purchase/sale, inbound/outbound or synchronization direction selecting the owning workflow. Exact stored choices below define the valid directions. |
| [started_at](started_at.md) | `DateTimeField` | When this processing run or operational journey actually began. |
| [finished_at](finished_at.md) | `DateTimeField` | When the processing attempt finished, whether successfully or unsuccessfully as indicated by status. |
| [ops_count](ops_count.md) | `PositiveIntegerField` | The number of operations considered in this synchronization batch. |
| [ops_ok](ops_ok.md) | `PositiveIntegerField` | The number of synchronization operations recorded as successful in this batch. |
| [ops_error](ops_error.md) | `PositiveIntegerField` | The number of synchronization operations recorded as failed in this batch. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [error](error.md) | `TextField` | The error text recorded by the last failed processing attempt; it is diagnostic state, not a successful business result. |
| [user](user.md) | `ForeignKey` | The user associated with the supervised synchronization request, if one was recorded. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [status_text()](../../../../apps/sync/models.py#L130).

## Computed properties (not stored fields)

### status_text

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/sync/models.py#L130)

```python
def status_text(self):
        if self.status == self.PARTIAL:
            return f"Partiel · {self.ops_error} erreur(s)"
        return self.get_status_display()
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [sync.SyncConflict.batch](../SyncConflict/batch.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
