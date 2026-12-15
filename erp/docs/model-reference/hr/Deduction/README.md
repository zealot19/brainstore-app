# hr.Deduction

An employee withholding and/or employer contribution, calculated from a base, dependent item, scale or formula.

[Talencia / human resources](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `hr_deduction`.
- Source: [Declaration](../../../../apps/hr/models.py#L361).
- Default ordering: `["sort_order", "code"]`.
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
| [attribution](attribution.md) | `CharField` | Whether the earning/deduction is applied automatically by payroll rules or requires manual assignment. |
| [code](code.md) | `CharField` | A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [beneficiary](beneficiary.md) | `ForeignKey` | Links this hr.Deduction record to its associated partner (hr.Partner). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [base](base.md) | `ForeignKey` | Links this hr.Deduction record to its associated salary base (hr.SalaryBase). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [depends_on](depends_on.md) | `CharField` | The code/expression reference for a dependent deduction calculation, distinct from the SalaryBase foreign key. The payroll engine resolves the configured dependency. |
| [scale](scale.md) | `ForeignKey` | Links this hr.Deduction record to its associated scale (hr.Scale). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [rule](rule.md) | `ForeignKey` | Links this hr.Deduction record to its associated rule (hr.Rule). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [rate_employee](rate_employee.md) | `DecimalField` | The employee-side percentage used when the deduction is percentage-based. |
| [rate_employer](rate_employer.md) | `DecimalField` | The employer-side percentage used when the contribution is percentage-based. |
| [params](params.md) | `CharField` | Additional parameters for the deduction’s formula/calculation, interpreted by the restricted payroll engine. |
| [gl_third](gl_third.md) | `CharField` | The third-party/payable ledger mapping used when exporting/importing this payroll item. |
| [gl_charge1](gl_charge1.md) | `CharField` | The first expense-side ledger mapping available to payroll accounting integration. |
| [gl_charge2](gl_charge2.md) | `CharField` | The second expense-side ledger mapping available to payroll accounting integration. |
| [sort_order](sort_order.md) | `PositiveSmallIntegerField` | The order in which this reference or calculation line is presented/processed relative to its peers. |
| [is_system](is_system.md) | `BooleanField` | Marks a seeded or application-owned reference that normal management flows may protect from deletion or alteration. |
| [active](active.md) | `BooleanField` | Whether this reference/rule is enabled for normal selection or processing. Existing historical links are not physically deleted by switching it off. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_hr_ded_code

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_hr_ded_code",
  "fields": [
    "company",
    "code"
  ],
  "definition": {
    "name": "uniq_hr_ded_code",
    "fields": [
      "company",
      "code"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/hr/models.py#L392).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [hr.Contract.extra_deductions](../Contract/extra_deductions.md)
- [hr.Contract_extra_deductions.deduction](../Contract_extra_deductions/deduction.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
