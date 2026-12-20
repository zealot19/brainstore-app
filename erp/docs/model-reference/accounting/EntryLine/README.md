# accounting.EntryLine

One debit or credit posting to a ledger account inside an entry.

[Equilibra / general ledger](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `accounting_entryline`.
- Source: [Declaration](../../../../apps/accounting/models.py#L323).
- Default ordering: `["position"]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `BigAutoField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [entry](entry.md) | `ForeignKey` | Links this accounting.EntryLine record to its associated entry (accounting.Entry). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [position](position.md) | `PositiveSmallIntegerField` | The sequence/order of this child row within its parent, not an employee job position when stored as a number. |
| [account](account.md) | `ForeignKey` | The actual ledger Account posted by this entry line, subject to posting eligibility and journal/template restrictions. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [debit](debit.md) | `BigIntegerField` | The debit-side amount posted by this entry line. Database constraints require a positive amount on exactly one side of a posting line. |
| [credit](credit.md) | `BigIntegerField` | The credit-side amount posted by this entry line. Database constraints require a positive amount on exactly one side of a posting line. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### acc_line_one_side

```json
{
  "type": "CheckConstraint",
  "name": "acc_line_one_side",
  "fields": [],
  "definition": {
    "name": "acc_line_one_side",
    "condition": "(AND: ('credit__gte', 0), ('debit__gte', 0), (OR: (AND: ('debit', 0), ('credit__gt', 0)), (AND: ('credit', 0), ('debit__gt', 0))))"
  }
}
```


Additional model indexes:

```json
[
  {
    "name": "accounting__account_4fc38d_idx",
    "fields": [
      "account",
      "entry"
    ]
  }
]
```

## Declared model methods

- [_guard()](../../../../apps/accounting/models.py#L340): Immutabilité (§8.3) : pas d'écriture sur les lignes d'une écriture validée ou d'un exercice clôturé..
- [save()](../../../../apps/accounting/models.py#L350).
- [delete()](../../../../apps/accounting/models.py#L354).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
