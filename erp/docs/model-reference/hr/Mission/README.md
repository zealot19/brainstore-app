# hr.Mission

A business trip/mission, destination and expense allowance/payment treatment.

[Talencia / human resources](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `hr_mission`.
- Source: [Declaration](../../../../apps/hr/models.py#L778).
- Default ordering: `["-start_date"]`.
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
| [bank](bank.md) | `ForeignKey` | The configured payout bank account when this HR record uses bank/cheque/transfer treatment. |
| [cash](cash.md) | `ForeignKey` | The configured payout cash account when this HR record uses cash payment. |
| [pay_period](pay_period.md) | `CharField` | The YYYY-MM payroll month to which this HR event’s salary-paid effect is assigned. |
| [contract](contract.md) | `ForeignKey` | The employment/subscription contract governing this record; the relationship target below distinguishes HR contracts from commercial document contracts. |
| [order_no](order_no.md) | `CharField` | The mission order/reference number used to identify the employee’s authorized business trip. |
| [start_date](start_date.md) | `DateField` | The beginning date of this record’s effective/event interval. Related end-date and business-state checks determine when it applies. |
| [end_date](end_date.md) | `DateField` | The ending date of this record’s effective/event interval. Blank/null has the meaning defined by the owning workflow, rather than automatically meaning today. |
| [fees](fees.md) | `BigIntegerField` | The cost/allowance amount recorded for a mission or training, with payment handled separately by the appropriate workflow. |
| [transport_mode](transport_mode.md) | `CharField` | The travel/transport arrangement recorded for an employee mission. |
| [place](place.md) | `CharField` | The mission/training destination or location. |
| [reason](reason.md) | `CharField` | The recorded business reason for this decision, movement or adjustment. |
| [comments](comments.md) | `TextField` | Free-text context supporting the decision or entry. It does not replace structured status, amount or date fields. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [pay_mode](pay_mode.md) | `CharField` | The payout method used for this HR record, such as cash, transfer, cheque or inclusion in salary. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_hr_mission_no

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_hr_mission_no",
  "fields": [
    "company",
    "order_no"
  ],
  "definition": {
    "name": "uniq_hr_mission_no",
    "fields": [
      "company",
      "order_no"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

### treasury

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/hr/models.py#L41)

```python
def treasury(self):
        return self.cash if self.pay_mode == "CASH" else self.bank if self.pay_mode in ("TRANSFER", "CHEQUE") else None
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
