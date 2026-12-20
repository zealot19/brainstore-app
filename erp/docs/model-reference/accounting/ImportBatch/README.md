# accounting.ImportBatch

A batch built from a producer module and date range, with duplicate fingerprint and validation report.

[Equilibra / general ledger](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `accounting_importbatch`.
- Source: [Declaration](../../../../apps/accounting/models.py#L215).
- Default ordering: `["-created_at"]`.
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
| [number](number.md) | `CharField` | The human-readable business/document reference used for lookup and printed evidence. It is separate from the database primary key. |
| [module](module.md) | `CharField` | The producer module identifier selected for accounting integration. Legacy import codes remain stored values even when display brands change. |
| [kind](kind.md) | `CharField` | The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below. |
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [journal](journal.md) | `ForeignKey` | The accounting journal used by this account/entry/import, including its manager, type and account-prefix controls. |
| [period_from](period_from.md) | `DateField` | The beginning of the producer-date interval included in an accounting import batch. |
| [period_to](period_to.md) | `DateField` | The end of the producer-date interval included in an accounting import batch. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [description](description.md) | `TextField` | Additional descriptive information explaining the record beyond its short name or code. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [source_hash](source_hash.md) | `CharField` | The accounting import fingerprint used to detect a repeated producer/module/type/branch/date-range selection; overlap checks provide an additional control. |
| [report](report.md) | `JSONField` | The structured import/validation outcome, including counts and rejected-operation errors. This explains a PARTIAL batch without recollecting source payments. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_acc_batch_hash

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_acc_batch_hash",
  "fields": [
    "company",
    "source_hash"
  ],
  "definition": {
    "name": "uniq_acc_batch_hash",
    "fields": [
      "company",
      "source_hash"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```

### uniq_acc_batch_no

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_acc_batch_no",
  "fields": [
    "company",
    "number"
  ],
  "definition": {
    "name": "uniq_acc_batch_no",
    "fields": [
      "company",
      "number"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/accounting/models.py#L239).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [accounting.Entry.batch](../Entry/batch.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
