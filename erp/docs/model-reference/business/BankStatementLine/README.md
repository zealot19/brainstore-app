# business.BankStatementLine

One signed statement amount optionally matched to an existing treasury operation or collection.

[Mercantis / commerce and stock](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `business_bankstatementline`.
- Source: [Declaration](../../../../apps/business/models.py#L736).
- Default ordering: `["date", "reference"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [statement](statement.md) | `ForeignKey` | Links this business.BankStatementLine record to its associated bank statement (business.BankStatement). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [date](date.md) | `DateField` | The business/accounting date assigned to this operation; it can differ from the technical creation timestamp. |
| [amount](amount.md) | `BigIntegerField` | The financial amount attached to this record. Its direction and effect are determined by the owning workflow, not by the field alone. |
| [reference](reference.md) | `CharField` | The source voucher, receipt or external reference used to reconcile this record with supporting evidence. |
| [operation](operation.md) | `ForeignKey` | An existing shared treasury operation matched to this imported bank-evidence line; matching does not create the operation. |
| [payment](payment.md) | `ForeignKey` | An existing transport collection-register payment matched to this bank-evidence line; this is not a new collection. |
| [matched_by](matched_by.md) | `ForeignKey` | The user who reconciled this bank-evidence line to an existing financial movement. |
| [matched_at](matched_at.md) | `DateTimeField` | When the statement line was matched to an existing financial movement. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### biz_statement_reference

```json
{
  "type": "UniqueConstraint",
  "name": "biz_statement_reference",
  "fields": [
    "statement",
    "reference"
  ],
  "definition": {
    "name": "biz_statement_reference",
    "fields": [
      "statement",
      "reference"
    ]
  }
}
```

### biz_statement_operation

```json
{
  "type": "UniqueConstraint",
  "name": "biz_statement_operation",
  "fields": [
    "operation",
    "statement"
  ],
  "definition": {
    "name": "biz_statement_operation",
    "fields": [
      "operation",
      "statement"
    ],
    "condition": "(AND: ('operation__isnull', False))"
  }
}
```

### biz_statement_one_movement

```json
{
  "type": "CheckConstraint",
  "name": "biz_statement_one_movement",
  "fields": [],
  "definition": {
    "name": "biz_statement_one_movement",
    "condition": "(NOT (AND: ('operation__isnull', False), ('payment__isnull', False)))"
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
