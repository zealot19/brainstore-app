# sync.Site

A configured central or agency replication endpoint and its observed health.

[Shared instance synchronization](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `sync_site`.
- Source: [Declaration](../../../../apps/sync/models.py#L50).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [code](code.md) | `CharField` | A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique. |
| [name](name.md) | `CharField` | The human-readable name used to identify the record in lists and selections. |
| [number](number.md) | `PositiveSmallIntegerField` | The human-readable business/document reference used for lookup and printed evidence. It is separate from the database primary key. |
| [url](url.md) | `CharField` | The request or remote site address retained by this model; model context distinguishes an audit URL from a replication endpoint. |
| [is_central](is_central.md) | `BooleanField` | Marks this configured replication site as the central/master site. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [last_sync_at](last_sync_at.md) | `DateTimeField` | When the mailbox/site last recorded successful synchronization; model context identifies which synchronization service. |
| [last_latency_ms](last_latency_ms.md) | `PositiveIntegerField` | The last observed round-trip latency to a replication site in milliseconds. |
| [last_error](last_error.md) | `TextField` | The most recently recorded service/connection/worker error. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [__str__()](../../../../apps/sync/models.py#L67).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [core.Branch.site](../../core/Branch/site.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
