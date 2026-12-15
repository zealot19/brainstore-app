# espace.Task

A personal dated calendar task or reusable task template, with completion/reminder state.

[Personal workspace](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `espace_task`.
- Source: [Declaration](../../../../apps/espace/models.py#L19).
- Default ordering: `["due_date", "due_time"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "up", "configured_conflict": "master_wins"}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
| [created_by](created_by.md) | `ForeignKey` | The user recorded as the creator. BaseModel fills it from the current request context when available. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |
| [updated_by](updated_by.md) | `ForeignKey` | The most recently recorded modifying user; BaseModel takes it from the current request context when available. |
| [version](version.md) | `PositiveIntegerField` | The revision counter used to identify successive saved states. For BaseModel it increments on updates; that increment alone is not a compare-and-swap lock. |
| [is_deleted](is_deleted.md) | `BooleanField` | Logical-deletion marker. BaseModel.objects hides marked rows while all_objects retains them for history/synchronization; this is different from physically deleting a row. |
| [deleted_at](deleted_at.md) | `DateTimeField` | When logical deletion was recorded. It allows retained rows to be distinguished from currently usable data. |
| [user](user.md) | `ForeignKey` | The user whose personal calendar owns this task or reusable template. |
| [title](title.md) | `CharField` | A short title used to identify this task/message/training/shift. Person/account civility fields use the model-specific explanation below. |
| [priority](priority.md) | `PositiveSmallIntegerField` | The personal task’s priority code used to order/emphasize planned work; it is not transport-rule selection priority. |
| [due_date](due_date.md) | `DateField` | The date by which this payable/task/cheque is due; the workflow uses it for ordering, aging or collection. |
| [due_time](due_time.md) | `TimeField` | The planned local time of the calendar task, separate from its due date. |
| [description](description.md) | `TextField` | Additional descriptive information explaining the record beyond its short name or code. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [done_at](done_at.md) | `DateTimeField` | When a personal task was marked complete; reopening changes the completion state through its service. |
| [is_template](is_template.md) | `BooleanField` | Marks a personal task as a reusable template rather than a scheduled calendar occurrence. |
| [reminder_sent_at](reminder_sent_at.md) | `DateTimeField` | When a calendar-task reminder was last recorded as sent, used to avoid repeating the same reminder. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [__str__()](../../../../apps/espace/models.py#L38).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
