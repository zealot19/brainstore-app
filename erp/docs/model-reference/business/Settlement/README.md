# business.Settlement

A customer/supplier receipt/payment or credit/deposit treatment linked to shared treasury movements.

[Mercantis / commerce and stock](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `business_settlement`.
- Source: [Declaration](../../../../apps/business/models.py#L585).
- Default ordering: `["-date", "-created_at"]`.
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
| [direction](direction.md) | `CharField` | The purchase/sale, inbound/outbound or synchronization direction selecting the owning workflow. Exact stored choices below define the valid directions. |
| [number](number.md) | `CharField` | The human-readable business/document reference used for lookup and printed evidence. It is separate from the database primary key. |
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [partner](partner.md) | `ForeignKey` | Links this business.Settlement record to its associated partner (business.Partner). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [kind](kind.md) | `CharField` | The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below. |
| [mode](mode.md) | `CharField` | The workflow mode selecting how the owning operation is processed. The exact stored codes and meanings are listed below. |
| [date](date.md) | `DateField` | The business/accounting date assigned to this operation; it can differ from the technical creation timestamp. |
| [treasury](treasury.md) | `ForeignKey` | The shared cash/bank/Mobile Money account used by this operation or payout. Its account kind, branch, managers and allowed uses are checked by the workflow. |
| [amount](amount.md) | `BigIntegerField` | The financial amount attached to this record. Its direction and effect are determined by the owning workflow, not by the field alone. |
| [bank_fee](bank_fee.md) | `BigIntegerField` | The bank/payment charges recorded with a settlement, separate from the principal applied to invoices. |
| [withholding](withholding.md) | `BigIntegerField` | The retained/withheld part recorded with the settlement, separate from the actual bank/cash amount. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [due_date](due_date.md) | `DateField` | The date by which this payable/task/cheque is due; the workflow uses it for ordering, aging or collection. |
| [remit_date](remit_date.md) | `DateField` | The date a cheque was remitted for collection; it is distinct from invoice due date and actual cash settlement. |
| [credit_note](credit_note.md) | `ForeignKey` | Links this business.Settlement record to its associated document (business.Document). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [pos_session](pos_session.md) | `ForeignKey` | Links this business.Settlement record to its associated pos session (business.PosSession). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [request_key](request_key.md) | `CharField` | The client request idempotency key used to recognize a repeated settlement submission. |
| [request_hash](request_hash.md) | `CharField` | A fingerprint of settlement request contents, used to reject reusing an idempotency key for different data. |
| [cancel_reason](cancel_reason.md) | `CharField` | The explanation retained when this commercial record is cancelled. |
| [treasury_operations](treasury_operations.md) | `ManyToManyField` | The shared treasury movements produced by this commercial operation/settlement, retained to trace and reverse its financial effects. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_settlement_request

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_settlement_request",
  "fields": [
    "company",
    "request_key"
  ],
  "definition": {
    "name": "uniq_settlement_request",
    "fields": [
      "company",
      "request_key"
    ],
    "condition": "(NOT (AND: ('request_key', '')))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/business/models.py#L618).
- [allocated()](../../../../apps/business/models.py#L622).

## Computed properties (not stored fields)

### allocated

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/business/models.py#L622)

```python
def allocated(self):
        return sum(a.amount for a in self.allocations.all())
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [business.Allocation.settlement](../Allocation/settlement.md)
- [business.Settlement_treasury_operations.settlement](../Settlement_treasury_operations/settlement.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
