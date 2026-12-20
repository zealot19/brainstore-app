# audit.AuditTrigger

A configured rule selecting which module/function actions are traced and how their audit label is rendered.

[Shared audit](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `audit_audittrigger`.
- Source: [Declaration](../../../../apps/audit/models.py#L21).
- Default ordering: `["module_code", "action"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "down", "configured_conflict": "master_wins"}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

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
| [module_code](module_code.md) | `CharField` | The stable application module identifier used for catalogue, access, audit, backup or document routing. Display brands may change without changing this stored code. |
| [action](action.md) | `CharField` | The action/screen-control identifier being selected or recorded by the audit system. |
| [functions](functions.md) | `JSONField` | A list of action-verb codes such as create, edit or valid for which this module/action trigger should emit audit records. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [replication](replication.md) | `CharField` | The configured audit-trigger direction classification: none, send, receive or both. It is not the model synchronization registry itself. |
| [message_template](message_template.md) | `TextField` | The audit-trigger wording template used to build a trace label from available action values. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_trigger

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_trigger",
  "fields": [
    "company",
    "module_code",
    "action"
  ],
  "definition": {
    "name": "uniq_trigger",
    "fields": [
      "company",
      "module_code",
      "action"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/audit/models.py#L40).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [audit.AuditEvent.trigger](../AuditEvent/trigger.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
