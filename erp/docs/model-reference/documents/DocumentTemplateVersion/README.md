# documents.DocumentTemplateVersion

An immutable-style historical copy of one template revision’s source and parameters.

[Shared document rendering](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `documents_documenttemplateversion`.
- Source: [Declaration](../../../../apps/documents/models.py#L51).
- Default ordering: `["-version"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "down", "configured_conflict": "master_wins"}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [template](template.md) | `ForeignKey` | Links this documents.DocumentTemplateVersion record to its associated Modèle de document (documents.DocumentTemplate). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [version](version.md) | `PositiveIntegerField` | The saved revision number of this historical template/formula snapshot; it is not a mutable BaseModel row-version counter. |
| [source](source.md) | `TextField` | The editable/saved HTML template source used to render this document type’s supplied properties. It is document markup, not a payroll formula or executable arbitrary server code. |
| [params](params.md) | `TextField` | Semicolon-separated key=value output options, such as orientation and margins. DocumentTemplate.params_dict parses this text; these are not JSON parameters. |
| [user](user.md) | `ForeignKey` | The user who saved this historical document-template revision. |
| [at](at.md) | `DateTimeField` | When this event, action or snapshot was recorded. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_template_version

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_template_version",
  "fields": [
    "template",
    "version"
  ],
  "definition": {
    "name": "uniq_template_version",
    "fields": [
      "template",
      "version"
    ]
  }
}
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
