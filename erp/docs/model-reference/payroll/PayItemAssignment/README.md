# payroll.PayItemAssignment

A manual earning assigned permanently or for a selected month to one contract.

[Talencia / payroll](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `payroll_payitemassignment`.
- Source: [Declaration](../../../../apps/payroll/models.py#L18).
- Default ordering: `[]`.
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
| [contract](contract.md) | `ForeignKey` | The employment/subscription contract governing this record; the relationship target below distinguishes HR contracts from commercial document contracts. |
| [allowance](allowance.md) | `ForeignKey` | Links this payroll.PayItemAssignment record to its associated allowance (hr.Allowance). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [amount](amount.md) | `BigIntegerField` | The financial amount attached to this record. Its direction and effect are determined by the owning workflow, not by the field alone. |
| [kind](kind.md) | `CharField` | The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below. |
| [period](period.md) | `CharField` | The payroll or billing period key associated with this record. For payroll it is a YYYY-MM string; model-specific overrides explain other period selectors. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_pay_item

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_pay_item",
  "fields": [
    "contract",
    "allowance",
    "kind",
    "period"
  ],
  "definition": {
    "name": "uniq_pay_item",
    "fields": [
      "contract",
      "allowance",
      "kind",
      "period"
    ],
    "condition": "(AND: ('is_deleted', False))"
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
