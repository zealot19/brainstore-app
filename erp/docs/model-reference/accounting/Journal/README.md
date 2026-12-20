# accounting.Journal

An accounting journal with posting mode, permitted account prefixes, voucher numbering and authorized managers.

[Equilibra / general ledger](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `accounting_journal`.
- Source: [Declaration](../../../../apps/accounting/models.py#L130).
- Default ordering: `["code"]`.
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
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [posting_mode](posting_mode.md) | `CharField` | Whether the journal is intended for manual entries or producer-driven automatic posting. |
| [allowed_accounts](allowed_accounts.md) | `CharField` | Comma-separated ledger account numbers/prefixes accepted by this journal/template flow. This text restricts account selection; it is not a list of Account foreign keys. |
| [number_format](number_format.md) | `CharField` | The journal voucher-number pattern; when absent, the numbering service applies its journal/default fallback. |
| [number_size](number_size.md) | `PositiveSmallIntegerField` | The zero-padded numeric digit width for journal voucher numbers. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [kind](kind.md) | `CharField` | The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below. |
| [managers](managers.md) | `ManyToManyField` | The explicitly assigned user managers for this resource. The relevant service combines this list with normal module/action privileges; an empty-list policy depends on that resource. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_acc_journal

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_acc_journal",
  "fields": [
    "company",
    "code"
  ],
  "definition": {
    "name": "uniq_acc_journal",
    "fields": [
      "company",
      "code"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/accounting/models.py#L151).
- [prefixes()](../../../../apps/accounting/models.py#L155).

## Computed properties (not stored fields)

### prefixes

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/accounting/models.py#L155)

```python
def prefixes(self):
        return [p.strip() for p in self.allowed_accounts.split(",") if p.strip()]
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [accounting.AccountingSettings.opening_journal](../AccountingSettings/opening_journal.md)
- [accounting.AccountingSettings.closing_journal](../AccountingSettings/closing_journal.md)
- [accounting.Entry.journal](../Entry/journal.md)
- [accounting.EntryTemplate.default_journal](../EntryTemplate/default_journal.md)
- [accounting.ImportBatch.journal](../ImportBatch/journal.md)
- [accounting.JournalSequence.journal](../JournalSequence/journal.md)
- [accounting.Journal_managers.journal](../Journal_managers/journal.md)
- [treasury.Treasury.journal](../../treasury/Treasury/journal.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
