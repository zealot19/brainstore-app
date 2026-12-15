# hr.ContractType

A contract category with duration, renewal and maximum-term limits.

[Talencia / human resources](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `hr_contracttype`.
- Source: [Declaration](../../../../apps/hr/models.py#L219).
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
| [kind](kind.md) | `CharField` | The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below. |
| [months](months.md) | `PositiveSmallIntegerField` | The configured duration in months for the contract category or loan repayment schedule; the owning model distinguishes duration from a calendar-month number. |
| [renewals](renewals.md) | `CharField` | The configured maximum renewal count for this contract type. |
| [max_total_months](max_total_months.md) | `PositiveSmallIntegerField` | The maximum combined duration of a contract and its renewals under the configured contract type. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_hr_ctype_code

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_hr_ctype_code",
  "fields": [
    "company",
    "code"
  ],
  "definition": {
    "name": "uniq_hr_ctype_code",
    "fields": [
      "company",
      "code"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/hr/models.py#L233).
- [max_renewals()](../../../../apps/hr/models.py#L237).

## Computed properties (not stored fields)

### max_renewals

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/hr/models.py#L237)

```python
def max_renewals(self):
        return {"NONE": 0, "ONCE": 1, "TWICE": 2}.get(self.renewals)
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [hr.Contract.contract_type](../Contract/contract_type.md)
- [payroll.Payslip.contract_type](../../payroll/Payslip/contract_type.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
