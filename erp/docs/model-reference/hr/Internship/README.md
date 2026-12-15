# hr.Internship

An intern’s placement, tutor, dates and compensation/payment terms.

[Talencia / human resources](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `hr_internship`.
- Source: [Declaration](../../../../apps/hr/models.py#L643).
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
| [pay_mode](pay_mode.md) | `CharField` | The payout method used for this HR record, such as cash, transfer, cheque or inclusion in salary. |
| [bank](bank.md) | `ForeignKey` | The configured payout bank account when this HR record uses bank/cheque/transfer treatment. |
| [cash](cash.md) | `ForeignKey` | The configured payout cash account when this HR record uses cash payment. |
| [matricule](matricule.md) | `CharField` | The personnel identifier used in HR records and employee-account matching; it differs from the login username. |
| [full_name](full_name.md) | `CharField` | The complete display name for this person/dependent. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [start_date](start_date.md) | `DateField` | The beginning date of this record’s effective/event interval. Related end-date and business-state checks determine when it applies. |
| [end_date](end_date.md) | `DateField` | The ending date of this record’s effective/event interval. Blank/null has the meaning defined by the owning workflow, rather than automatically meaning today. |
| [pay_kind](pay_kind.md) | `CharField` | The remuneration basis (monthly/hourly/daily/weekly/task) determining how the salary amount is interpreted. |
| [amount](amount.md) | `BigIntegerField` | The financial amount attached to this record. Its direction and effect are determined by the owning workflow, not by the field alone. |
| [school](school.md) | `CharField` | The educational institution recorded for education/internship details. |
| [diploma](diploma.md) | `CharField` | The diploma/qualification recorded for education or an internship. |
| [study_field](study_field.md) | `CharField` | The intern’s field of study. |
| [specialty](specialty.md) | `CharField` | The intern’s specialty/discipline recorded for the placement. |
| [level](level.md) | `CharField` | The intern’s educational level recorded with the placement. |
| [topic](topic.md) | `CharField` | The subject/topic of the internship placement. |
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [supervisor](supervisor.md) | `ForeignKey` | Links this hr.Internship record to its associated person (hr.Person). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [comments](comments.md) | `TextField` | Free-text context supporting the decision or entry. It does not replace structured status, amount or date fields. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_hr_intern_mat

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_hr_intern_mat",
  "fields": [
    "company",
    "matricule"
  ],
  "definition": {
    "name": "uniq_hr_intern_mat",
    "fields": [
      "company",
      "matricule"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/hr/models.py#L667).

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
