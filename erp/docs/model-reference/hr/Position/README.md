# hr.Position

A job position with organizational, schedule and salary-category defaults.

[Talencia / human resources](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `hr_position`.
- Source: [Declaration](../../../../apps/hr/models.py#L171).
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
| [category](category.md) | `ForeignKey` | Links this hr.Position record to its associated salary category (hr.SalaryCategory). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [schedule](schedule.md) | `ForeignKey` | Links this hr.Position record to its associated work schedule (hr.WorkSchedule). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [department](department.md) | `ForeignKey` | Links this hr.Position record to its associated department (hr.Department). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [tasks](tasks.md) | `TextField` | The work/responsibilities expected for this job or external assignment. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_hr_pos_code

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_hr_pos_code",
  "fields": [
    "company",
    "code"
  ],
  "definition": {
    "name": "uniq_hr_pos_code",
    "fields": [
      "company",
      "code"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/hr/models.py#L186).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [hr.CareerMove.position](../CareerMove/position.md)
- [hr.Contract.position](../Contract/position.md)
- [payroll.Payslip.position](../../payroll/Payslip/position.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
