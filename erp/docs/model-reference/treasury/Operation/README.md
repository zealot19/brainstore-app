# treasury.Operation

The shared validated treasury movement journal for expenses, receipts and transfers, including producer/reversal links.

[Shared treasury (Transvia, Talencia and Mercantis)](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `treasury_operation`.
- Source: [Declaration](../../../../apps/treasury/models.py#L138).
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
| [number](number.md) | `CharField` | The human-readable business/document reference used for lookup and printed evidence. It is separate from the database primary key. |
| [kind](kind.md) | `CharField` | The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below. |
| [group](group.md) | `CharField` | A grouping/classification key used to organize this record or its processing category. |
| [type](type.md) | `ForeignKey` | Links this treasury.Operation record to its associated operation type (transport.OperationType). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [treasury](treasury.md) | `ForeignKey` | The shared cash/bank/Mobile Money account used by this operation or payout. Its account kind, branch, managers and allowed uses are checked by the workflow. |
| [counter_treasury](counter_treasury.md) | `ForeignKey` | The opposite account for a transfer, paired with treasury; its debit/credit effect is applied by the transfer service. |
| [vehicle](vehicle.md) | `ForeignKey` | Links this treasury.Operation record to its associated vehicle (fleet.Vehicle). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [trip](trip.md) | `ForeignKey` | Links this treasury.Operation record to its associated trip (trips.Trip). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [partner](partner.md) | `ForeignKey` | Links this treasury.Operation record to its associated partner (fleet.Partner). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [session](session.md) | `ForeignKey` | Links this treasury.Operation record to its associated cash session (treasury.CashSession). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [date](date.md) | `DateField` | The business/accounting date assigned to this operation; it can differ from the technical creation timestamp. |
| [amount](amount.md) | `BigIntegerField` | The financial amount attached to this record. Its direction and effect are determined by the owning workflow, not by the field alone. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [detail](detail.md) | `TextField` | The longer transaction narrative accompanying its short accounting/treasury label. |
| [source](source.md) | `CharField` | The producing workflow category (manual, road fee, refund, cash gap, session transfer, payroll, commerce or reversal), used to trace and classify shared cash movements. |
| [source_ref](source_ref.md) | `CharField` | A producer-supplied business reference used to trace the originating transaction. It is a text reference, not an enforced relationship. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [validated_at](validated_at.md) | `DateTimeField` | When this record was approved/validated by its business workflow. |
| [validated_by](validated_by.md) | `ForeignKey` | The user recorded as approving/validating the transaction. |
| [invalidated_at](invalidated_at.md) | `DateTimeField` | When validation of the treasury operation was undone. |
| [invalidation_reason](invalidation_reason.md) | `TextField` | The explanation retained when a treasury movement is invalidated/reversed. |
| [reversal_of](reversal_of.md) | `OneToOneField` | The original entry/movement corrected by this inverse operation. Reversal preserves the original history instead of silently rewriting it. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_momo_operation_reference

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_momo_operation_reference",
  "fields": [
    "company",
    "source_ref"
  ],
  "definition": {
    "name": "uniq_momo_operation_reference",
    "fields": [
      "company",
      "source_ref"
    ],
    "condition": "(AND: ('source', 'MOBILE_MONEY'))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/treasury/models.py#L181).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [business.BankStatementLine.operation](../../business/BankStatementLine/operation.md)
- [business.Document.advance_operation](../../business/Document/advance_operation.md)
- [business.Operation.treasury_operations](../../business/Operation/treasury_operations.md)
- [business.Operation_treasury_operations.to_operation](../../business/Operation_treasury_operations/to_operation.md)
- [business.Settlement.treasury_operations](../../business/Settlement/treasury_operations.md)
- [business.Settlement_treasury_operations.operation](../../business/Settlement_treasury_operations/operation.md)
- [payroll.Payment.treasury_operation](../../payroll/Payment/treasury_operation.md)
- [treasury.MobileMoneyIntent.operation](../MobileMoneyIntent/operation.md)
- [treasury.Operation.reversal_of](reversal_of.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
