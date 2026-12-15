# plateforme.BackgroundJob

A durable at-least-once work item with deduplication, retries and a worker lease.

[Pilotis / modules and platform](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `plateforme_backgroundjob`.
- Source: [Declaration](../../../../apps/plateforme/models.py#L160).
- Default ordering: `["-created_at"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [task_kind](task_kind.md) | `CharField` | The allow-listed background-job handler identifier; payload alone cannot choose arbitrary executable code. |
| [payload](payload.md) | `JSONField` | The JSON arguments for the allow-listed task_kind handler. The worker dispatch table controls what runs; the payload is not unrestricted executable code. |
| [dedupe_key](dedupe_key.md) | `CharField` | The stable job identity used to avoid enqueuing duplicate background work for the same requested operation. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [attempts](attempts.md) | `PositiveIntegerField` | How many times processing of the background job has been attempted. |
| [max_attempts](max_attempts.md) | `PositiveIntegerField` | The maximum processing-attempt count allowed before a background job is left failed. |
| [next_attempt_at](next_attempt_at.md) | `DateTimeField` | The earliest time the worker should retry the queued background job. |
| [lock_token](lock_token.md) | `UUIDField` | The worker-claim identity used to guard ownership of a background-job lease; it is not a user login token. |
| [lease_expires_at](lease_expires_at.md) | `DateTimeField` | When a worker’s temporary claim on the job expires so abandoned work can be retried. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
| [started_at](started_at.md) | `DateTimeField` | When this processing run or operational journey actually began. |
| [finished_at](finished_at.md) | `DateTimeField` | When the processing attempt finished, whether successfully or unsuccessfully as indicated by status. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |
| [created_by](created_by.md) | `ForeignKey` | The user recorded as the creator. BaseModel fills it from the current request context when available. |
| [result](result.md) | `JSONField` | The handler’s stored structured result, used by the requester to inspect completed work. |
| [last_error](last_error.md) | `CharField` | The most recently recorded service/connection/worker error. |
| [history](history.md) | `JSONField` | The sequence of worker-attempt/transition details retained for retries and supervision. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### unique_active_background_job

```json
{
  "type": "UniqueConstraint",
  "name": "unique_active_background_job",
  "fields": [
    "company",
    "dedupe_key"
  ],
  "definition": {
    "name": "unique_active_background_job",
    "fields": [
      "company",
      "dedupe_key"
    ],
    "condition": "(AND: ('status__in', ['QUEUED', 'RUNNING']))"
  }
}
```

### background_job_positive_attempts

```json
{
  "type": "CheckConstraint",
  "name": "background_job_positive_attempts",
  "fields": [],
  "definition": {
    "name": "background_job_positive_attempts",
    "condition": "(AND: ('max_attempts__gte', 1))"
  }
}
```


Additional model indexes:

```json
[
  {
    "name": "background_job_due",
    "fields": [
      "status",
      "next_attempt_at"
    ]
  }
]
```

## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
