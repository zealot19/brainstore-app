# accounting.EntryTemplate

A reusable accounting-entry scheme, its editable/controlled behavior and required evidence.

[Equilibra / general ledger](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `accounting_entrytemplate`.
- Source: [Declaration](../../../../apps/accounting/models.py#L172).
- Default ordering: `["group", "code"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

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
| [code](code.md) | `CharField` | A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [group](group.md) | `CharField` | A grouping/classification key used to organize this record or its processing category. |
| [edit_mode](edit_mode.md) | `CharField` | Whether a template allows free line editing or controls its lines according to its configured flows. |
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [default_journal](default_journal.md) | `ForeignKey` | Links this accounting.EntryTemplate record to its associated journal (accounting.Journal). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [required_documents](required_documents.md) | `TextField` | The expected supporting-document descriptions, one per line, used when checking entry evidence. |
| [description](description.md) | `TextField` | Additional descriptive information explaining the record beyond its short name or code. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [managers](managers.md) | `ManyToManyField` | The explicitly assigned user managers for this resource. The relevant service combines this list with normal module/action privileges; an empty-list policy depends on that resource. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_acc_template

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_acc_template",
  "fields": [
    "company",
    "code"
  ],
  "definition": {
    "name": "uniq_acc_template",
    "fields": [
      "company",
      "code"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/accounting/models.py#L193).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [accounting.Entry.template](../Entry/template.md)
- [accounting.EntryTemplateLine.template](../EntryTemplateLine/template.md)
- [accounting.EntryTemplate_managers.entrytemplate](../EntryTemplate_managers/entrytemplate.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
