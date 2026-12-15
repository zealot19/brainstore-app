# transport.OperationType

A classified treasury expense/receipt type with default amount and ledger-account mapping.

[Transvia / transport policy and references](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `transport_operationtype`.
- Source: [Declaration](../../../../apps/transport/models.py#L223).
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
| [kind](kind.md) | `CharField` | The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below. |
| [group](group.md) | `CharField` | A grouping/classification key used to organize this record or its processing category. |
| [code](code.md) | `CharField` | A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [gl_account](gl_account.md) | `CharField` | A general-ledger account number/prefix supplied to accounting integration. It is text, not a database foreign key to accounting.Account. |
| [default_amount](default_amount.md) | `PositiveIntegerField` | The amount proposed when this operation/template is used; an approved transaction can require a different actual amount. |
| [receipt_required](receipt_required.md) | `BooleanField` | Whether this transport operation type requires supporting receipt evidence in its workflow. |
| [is_system](is_system.md) | `BooleanField` | Marks a seeded or application-owned reference that normal management flows may protect from deletion or alteration. |
| [active](active.md) | `BooleanField` | Whether this reference/rule is enabled for normal selection or processing. Existing historical links are not physically deleted by switching it off. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_optype_code

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_optype_code",
  "fields": [
    "company",
    "group",
    "code"
  ],
  "definition": {
    "name": "uniq_optype_code",
    "fields": [
      "company",
      "group",
      "code"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/transport/models.py#L243).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [treasury.Operation.type](../../treasury/Operation/type.md)
- [trips.RoadFeeRule.fee_type](../../trips/RoadFeeRule/fee_type.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
