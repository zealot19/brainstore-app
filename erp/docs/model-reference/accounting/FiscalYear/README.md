# accounting.FiscalYear

An accounting exercise with dates, open/closed state and stored closing result/snapshot.

[Equilibra / general ledger](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `accounting_fiscalyear`.
- Source: [Declaration](../../../../apps/accounting/models.py#L68).
- Default ordering: `["-year"]`.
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
| [year](year.md) | `PositiveSmallIntegerField` | The reference year used to select/group this exercise, period, numbering sequence or qualification. |
| [start_date](start_date.md) | `DateField` | The beginning date of this record’s effective/event interval. Related end-date and business-state checks determine when it applies. |
| [end_date](end_date.md) | `DateField` | The ending date of this record’s effective/event interval. Blank/null has the meaning defined by the owning workflow, rather than automatically meaning today. |
| [tax_regime](tax_regime.md) | `CharField` | The configured tax-regime category attached to the accounting exercise. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [closed_at](closed_at.md) | `DateTimeField` | When this period/session was closed by its workflow. |
| [closed_by](closed_by.md) | `ForeignKey` | The user recorded as closing this period/session. |
| [result_amount](result_amount.md) | `BigIntegerField` | The result amount captured by the exercise closing workflow, rather than a live recalculation property. |
| [snapshot](snapshot.md) | `JSONField` | The closing workflow’s stored account/result summary for the exercise, used to preserve closure evidence alongside generated opening/closing entries. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_acc_year

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_acc_year",
  "fields": [
    "company",
    "year"
  ],
  "definition": {
    "name": "uniq_acc_year",
    "fields": [
      "company",
      "year"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/accounting/models.py#L87).
- [contains()](../../../../apps/accounting/models.py#L90).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [accounting.AccountingSettings.current_year](../AccountingSettings/current_year.md)
- [accounting.Entry.fiscal_year](../Entry/fiscal_year.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
