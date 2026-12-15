# documents.DocumentTemplate

A company/branch document layout, its editable HTML and versioned parameters; selection can be limited to users.

[Shared document rendering](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `documents_documenttemplate`.
- Source: [Declaration](../../../../apps/documents/models.py#L12).
- Default ordering: `["module_code", "doc_type", "label"]`.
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
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [module_code](module_code.md) | `CharField` | The stable application module identifier used for catalogue, access, audit, backup or document routing. Display brands may change without changing this stored code. |
| [doc_type](doc_type.md) | `CharField` | The document-rendering type key used to match this layout to tickets, payslips, receipts or reports and their available property context. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [copied_from](copied_from.md) | `ForeignKey` | Links this documents.DocumentTemplate record to its associated Modèle de document (documents.DocumentTemplate). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [header_template](header_template.md) | `ForeignKey` | Links this documents.DocumentTemplate record to its associated Modèle de document (documents.DocumentTemplate). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [footer_template](footer_template.md) | `ForeignKey` | Links this documents.DocumentTemplate record to its associated Modèle de document (documents.DocumentTemplate). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [params](params.md) | `TextField` | Semicolon-separated key=value output options, such as orientation and margins. DocumentTemplate.params_dict parses this text; these are not JSON parameters. |
| [width_px](width_px.md) | `PositiveIntegerField` | The legacy template canvas width in pixels. Paper-specific output sizes are also configurable in PrintSettings in millimetres. |
| [height_px](height_px.md) | `PositiveIntegerField` | The legacy template canvas height in pixels. It is not a millimetre paper dimension. |
| [source](source.md) | `TextField` | The editable/saved HTML template source used to render this document type’s supplied properties. It is document markup, not a payroll formula or executable arbitrary server code. |
| [current_version](current_version.md) | `PositiveIntegerField` | The currently active saved revision of this formula/template; its historical revisions are separate rows. |
| [is_active](is_active.md) | `BooleanField` | Whether this account/reference is enabled. Disabling it is different from deleting historical records. |
| [users](users.md) | `ManyToManyField` | Users explicitly permitted to use this document template. The template selector interprets an empty list as all otherwise-authorized users. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [__str__()](../../../../apps/documents/models.py#L38).
- [params_dict()](../../../../apps/documents/models.py#L42).

## Computed properties (not stored fields)

### params_dict

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/documents/models.py#L42)

```python
def params_dict(self):
        out = {}
        for part in (self.params or "").split(";"):
            if "=" in part:
                k, v = part.split("=", 1)
                out[k.strip()] = v.strip()
        return out
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [documents.DocumentTemplate.copied_from](copied_from.md)
- [documents.DocumentTemplate.header_template](header_template.md)
- [documents.DocumentTemplate.footer_template](footer_template.md)
- [documents.DocumentTemplateVersion.template](../DocumentTemplateVersion/template.md)
- [documents.DocumentTemplate_users.documenttemplate](../DocumentTemplate_users/documenttemplate.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
