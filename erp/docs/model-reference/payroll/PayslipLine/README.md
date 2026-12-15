# payroll.PayslipLine

An earning, deduction or employer-charge line preserving its source and rule revision.

[Talencia / payroll](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `payroll_payslipline`.
- Source: [Declaration](../../../../apps/payroll/models.py#L177).
- Default ordering: `["section", "sort_order"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [payslip](payslip.md) | `ForeignKey` | Links this payroll.PayslipLine record to its associated payslip (payroll.Payslip). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [section](section.md) | `CharField` | Whether a payslip line is an earning, employee deduction or employer charge. |
| [code](code.md) | `CharField` | A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [base](base.md) | `BigIntegerField` | The monetary calculation base shown for this payslip line, separate from its final employee/employer amounts. |
| [rate_label](rate_label.md) | `CharField` | The human-readable rate text frozen on a payslip line; it is presentation, not executable formula code. |
| [employee_amount](employee_amount.md) | `BigIntegerField` | The line amount affecting the employee’s earnings or deductions. |
| [employer_amount](employer_amount.md) | `BigIntegerField` | The line amount representing the employer’s contribution/charge. |
| [source_type](source_type.md) | `CharField` | The originating business-record type used with source_id to trace a generated payroll payment/line; this pair is an application-level reference rather than an enforced foreign key. |
| [source_id](source_id.md) | `UUIDField` | The originating record UUID paired with source_type. The service must resolve and scope it; the database cannot enforce a generic type/UUID pair as one foreign key. |
| [rule_version](rule_version.md) | `PositiveIntegerField` | The formula revision recorded on a payslip line so historical calculations can be traced to their rule version. |
| [sort_order](sort_order.md) | `PositiveSmallIntegerField` | The order in which this reference or calculation line is presented/processed relative to its peers. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
