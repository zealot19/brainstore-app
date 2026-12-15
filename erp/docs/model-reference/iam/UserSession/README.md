# iam.UserSession

An instance-local application session used for inactivity locking, session limits and remote closure.

[Pilotis / identity and access](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `iam_usersession`.
- Source: [Declaration](../../../../apps/iam/models.py#L245).
- Default ordering: `["-last_seen_at"]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [user](user.md) | `ForeignKey` | The user authenticated by this application session. |
| [session_key_hash](session_key_hash.md) | `CharField` | A one-way digest identifying the Django session without storing its raw bearer session key here. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
| [last_seen_at](last_seen_at.md) | `DateTimeField` | The tracked session’s last observed activity, used for locking/expiry decisions. |
| [ip](ip.md) | `GenericIPAddressField` | The client/network address recorded for security/request traceability. It is evidence of the observed connection, not guaranteed physical location. |
| [user_agent](user_agent.md) | `CharField` | The client/browser identifier captured for request/session audit evidence. |
| [city](city.md) | `CharField` | The city associated with this company/person/site; it supplies location and printed address information. |
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [locked_at](locked_at.md) | `DateTimeField` | When the tracked application session was locked pending password re-entry. |
| [ended_at](ended_at.md) | `DateTimeField` | When the tracked application session was ended. |
| [end_reason](end_reason.md) | `CharField` | The reason the tracked application session ended, such as logout, timeout or administrative closure. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [hash_key()](../../../../apps/iam/models.py#L269).
- [device()](../../../../apps/iam/models.py#L273).

## Computed properties (not stored fields)

### device

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/iam/models.py#L273)

```python
def device(self):
        from apps.iam.services.sessions import describe_user_agent
        return describe_user_agent(self.user_agent)
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
