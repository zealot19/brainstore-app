# accounting.Entry

A balanced accounting entry header, manual/import/system/reversal origin and validation stamps.

[Equilibra / general ledger](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `accounting_entry`.
- Source: [Declaration](../../../../apps/accounting/models.py#L243).
- Default ordering: `["-date", "-number"]`.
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
| [journal_number](journal_number.md) | `CharField` | The journal/year voucher number assigned through validation, distinct from the global accounting entry number. |
| [fiscal_year](fiscal_year.md) | `ForeignKey` | Links this accounting.Entry record to its associated fiscal year (accounting.FiscalYear). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [date](date.md) | `DateField` | The business/accounting date assigned to this operation; it can differ from the technical creation timestamp. |
| [journal](journal.md) | `ForeignKey` | The accounting journal used by this account/entry/import, including its manager, type and account-prefix controls. |
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [template](template.md) | `ForeignKey` | Links this accounting.Entry record to its associated entry template (accounting.EntryTemplate). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [batch](batch.md) | `ForeignKey` | Links this accounting.Entry record to its associated import batch (accounting.ImportBatch). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [source_ref](source_ref.md) | `CharField` | A producer-supplied business reference used to trace the originating transaction. It is a text reference, not an enforced relationship. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [detail](detail.md) | `TextField` | The longer transaction narrative accompanying its short accounting/treasury label. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [system_kind](system_kind.md) | `CharField` | Marks an accounting entry as a generated opening or closing entry, protected by special edit/closing rules. |
| [reversal_of](reversal_of.md) | `OneToOneField` | The original entry/movement corrected by this inverse operation. Reversal preserves the original history instead of silently rewriting it. |
| [correction_of](correction_of.md) | `ForeignKey` | Links this accounting.Entry record to its associated entry (accounting.Entry). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [correction_reason](correction_reason.md) | `CharField` | Required explanation retained on the inverse/replacement pair correcting a posted original; it does not authorize editing the original. |
| [total_debit](total_debit.md) | `BigIntegerField` | The stored sum of debit lines on the accounting entry, recomputed from its children. |
| [total_credit](total_credit.md) | `BigIntegerField` | The stored sum of credit lines on the accounting entry, recomputed from its children. |
| [validated_at](validated_at.md) | `DateTimeField` | When this record was approved/validated by its business workflow. |
| [validated_by](validated_by.md) | `ForeignKey` | The user recorded as approving/validating the transaction. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_acc_entry_no

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_acc_entry_no",
  "fields": [
    "company",
    "number"
  ],
  "definition": {
    "name": "uniq_acc_entry_no",
    "fields": [
      "company",
      "number"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```

### uniq_live_entry_correction

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_live_entry_correction",
  "fields": [
    "company",
    "correction_of"
  ],
  "definition": {
    "name": "uniq_live_entry_correction",
    "fields": [
      "company",
      "correction_of"
    ],
    "condition": "(AND: ('correction_of__isnull', False), ('is_deleted', False))"
  }
}
```

### entry_correction_or_reversal

```json
{
  "type": "CheckConstraint",
  "name": "entry_correction_or_reversal",
  "fields": [],
  "definition": {
    "name": "entry_correction_or_reversal",
    "condition": "(OR: ('reversal_of__isnull', True), ('correction_of__isnull', True))"
  }
}
```


Additional model indexes:

```json
[
  {
    "name": "accounting__company_d1c7ca_idx",
    "fields": [
      "company",
      "fiscal_year",
      "date"
    ]
  },
  {
    "name": "accounting__journal_03ede6_idx",
    "fields": [
      "journal",
      "date"
    ]
  },
  {
    "name": "accounting__status_38520d_idx",
    "fields": [
      "status"
    ]
  }
]
```

## Declared model methods

- [__str__()](../../../../apps/accounting/models.py#L284).
- [gap()](../../../../apps/accounting/models.py#L288).
- [recompute_totals()](../../../../apps/accounting/models.py#L291).
- [save()](../../../../apps/accounting/models.py#L295).
- [delete()](../../../../apps/accounting/models.py#L316).

## Computed properties (not stored fields)

### gap

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/accounting/models.py#L288)

```python
def gap(self):
        return self.total_debit - self.total_credit
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [accounting.Entry.reversal_of](reversal_of.md)
- [accounting.Entry.correction_of](correction_of.md)
- [accounting.EntryLine.entry](../EntryLine/entry.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
