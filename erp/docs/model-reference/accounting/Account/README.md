# accounting.Account

A general-ledger account in the number-prefix hierarchy, with opening balance and posting eligibility.

[Equilibra / general ledger](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `accounting_account`.
- Source: [Declaration](../../../../apps/accounting/models.py#L95).
- Default ordering: `["number"]`.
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
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [class_digit](class_digit.md) | `CharField` | The first digit derived from the ledger account number, used to group accounts by class. |
| [parent](parent.md) | `ForeignKey` | The longest existing account-number prefix chosen as the parent by chart-tree rebuilding; the account hierarchy is not an arbitrary manual grouping. |
| [is_leaf](is_leaf.md) | `BooleanField` | Whether this ledger account has no child account and is a final posting account under the configured posting policy. |
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [opening_balance](opening_balance.md) | `BigIntegerField` | The initial balance used before subsequent recorded movements. Do not enter the same opening value again as a duplicate movement. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [description](description.md) | `TextField` | Additional descriptive information explaining the record beyond its short name or code. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_acc_account

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_acc_account",
  "fields": [
    "company",
    "number"
  ],
  "definition": {
    "name": "uniq_acc_account",
    "fields": [
      "company",
      "number"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


Additional model indexes:

```json
[
  {
    "name": "accounting__company_323df3_idx",
    "fields": [
      "company",
      "number"
    ]
  }
]
```

## Declared model methods

- [__str__()](../../../../apps/accounting/models.py#L116).
- [save()](../../../../apps/accounting/models.py#L119).
- [level_label()](../../../../apps/accounting/models.py#L124).

## Computed properties (not stored fields)

### level_label

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/accounting/models.py#L124)

```python
def level_label(self):
        if self.is_leaf:
            return "Compte final"
        return {1: "Classe", 2: "Compte principal", 3: "Compte divisionnaire"}.get(len(self.number), "Sous-compte")
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [accounting.Account.parent](parent.md)
- [accounting.EntryLine.account](../EntryLine/account.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
