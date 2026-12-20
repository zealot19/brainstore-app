# audit.AuditEvent

An append-only application audit event with actor, object, request and optional diagnostic details.

[Shared audit](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `audit_auditevent`.
- Source: [Declaration](../../../../apps/audit/models.py#L44).
- Default ordering: `["-at", "-id"]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `BigAutoField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [at](at.md) | `DateTimeField` | When this event, action or snapshot was recorded. |
| [site_name](site_name.md) | `CharField` | The site/server name frozen on an audit event for traceability across instances. |
| [user](user.md) | `ForeignKey` | The account that performed the audited action, if still available; username also preserves its recorded display identity. |
| [username](username.md) | `CharField` | The account login name or a snapshot of that name in security/audit evidence, according to the owning model. |
| [module_code](module_code.md) | `CharField` | The stable application module identifier used for catalogue, access, audit, backup or document routing. Display brands may change without changing this stored code. |
| [action](action.md) | `CharField` | The action/screen-control identifier being selected or recorded by the audit system. |
| [function](function.md) | `CharField` | The recorded function/verb identifier identifying what happened in the audit event. |
| [trigger](trigger.md) | `ForeignKey` | Links this audit.AuditEvent record to its associated Déclencheur (audit.AuditTrigger). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [object_type](object_type.md) | `CharField` | The application/model discriminator used with object_id to identify the affected/attached record across modules. |
| [object_id](object_id.md) | `CharField` | The identifier paired with an object type/screen/entity to find the referenced business record; it is not automatically an enforced cross-model foreign key. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [replication_out](replication_out.md) | `CharField` | The recorded outbound replication state (NONE, PENDING, SENT or FAILED); this is a status code rather than a boolean flag. |
| [replication_in](replication_in.md) | `CharField` | The recorded inbound replication state (NONE or RECEIVED); this is a status code rather than a boolean flag. |
| [file](file.md) | `FileField` | The storage reference for an uploaded/generated file. The database keeps its path/name; the binary content is held by the configured storage backend. |
| [request_id](request_id.md) | `UUIDField` | A correlation identifier linking the audit event to its request context. |
| [url](url.md) | `CharField` | The request or remote site address retained by this model; model context distinguishes an audit URL from a replication endpoint. |
| [user_agent](user_agent.md) | `CharField` | The client/browser identifier captured for request/session audit evidence. |
| [ip](ip.md) | `GenericIPAddressField` | The client/network address recorded for security/request traceability. It is evidence of the observed connection, not guaranteed physical location. |
| [params](params.md) | `JSONField` | Structured request/action parameters captured for traceability. Sensitive-value redaction is handled by the audit service, not by JSONField itself. |
| [response](response.md) | `JSONField` | Structured response/outcome metadata captured for the audited action. |
| [queries](queries.md) | `TextField` | Optional diagnostic query text retained by the audit workflow; it is not executed from this field. |
| [diff](diff.md) | `JSONField` | A structured before/after change description attached to the event where the emitting workflow supplies one. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

Additional model indexes:

```json
[
  {
    "name": "audit_audit_company_a0ad2c_idx",
    "fields": [
      "company",
      "-at"
    ]
  },
  {
    "name": "audit_audit_company_380910_idx",
    "fields": [
      "company",
      "user",
      "-at"
    ]
  },
  {
    "name": "audit_audit_company_813f83_idx",
    "fields": [
      "company",
      "module_code",
      "action",
      "-at"
    ]
  },
  {
    "name": "audit_audit_object__1462b7_idx",
    "fields": [
      "object_type",
      "object_id",
      "-at"
    ]
  }
]
```

## Declared model methods

- [save()](../../../../apps/audit/models.py#L88).
- [delete()](../../../../apps/audit/models.py#L93).
- [function_label()](../../../../apps/audit/models.py#L97).

## Computed properties (not stored fields)

### function_label

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/audit/models.py#L97)

```python
def function_label(self):
        return dict(FUNCTIONS).get(self.function, self.function)
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
