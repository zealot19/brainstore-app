# payroll.Payment

An HR disbursement order linking its beneficiary/source/payslips to the shared treasury movement.

[Talencia / payroll](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `payroll_payment`.
- Source: [Declaration](../../../../apps/payroll/models.py#L197).
- Default ordering: `["-payment_date", "-created_at"]`.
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
| [expense_type](expense_type.md) | `ForeignKey` | Links this payroll.Payment record to its associated expense type (hr.ExpenseType). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [treasury_account](treasury_account.md) | `ForeignKey` | Links this payroll.Payment record to its associated treasury (treasury.Treasury). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [beneficiary_kind](beneficiary_kind.md) | `CharField` | Selects whether this disbursement is for an individual employee, HR partner, grouped payroll or an explicitly named other beneficiary. |
| [person](person.md) | `ForeignKey` | The HR person/dossier associated with this contract, payslip or payment; it is separate from the login account. |
| [partner](partner.md) | `ForeignKey` | Links this payroll.Payment record to its associated partner (hr.Partner). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [beneficiary_label](beneficiary_label.md) | `CharField` | The descriptive beneficiary identity used when no linked employee/HR partner supplies the displayed name. |
| [reference](reference.md) | `CharField` | The source voucher, receipt or external reference used to reconcile this record with supporting evidence. |
| [payment_date](payment_date.md) | `DateField` | The business date of the HR disbursement order. |
| [amount](amount.md) | `BigIntegerField` | The financial amount attached to this record. Its direction and effect are determined by the owning workflow, not by the field alone. |
| [comments](comments.md) | `TextField` | Free-text context supporting the decision or entry. It does not replace structured status, amount or date fields. |
| [period](period.md) | `CharField` | The payroll or billing period key associated with this record. For payroll it is a YYYY-MM string; model-specific overrides explain other period selectors. |
| [source_type](source_type.md) | `CharField` | The originating business-record type used with source_id to trace a generated payroll payment/line; this pair is an application-level reference rather than an enforced foreign key. |
| [source_id](source_id.md) | `UUIDField` | The originating record UUID paired with source_type. The service must resolve and scope it; the database cannot enforce a generic type/UUID pair as one foreign key. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [treasury_operation](treasury_operation.md) | `ForeignKey` | The shared treasury movement created when this HR payment is validated; invalidation can reverse its financial effect through that movement. |
| [payslips](payslips.md) | `ManyToManyField` | The payroll results covered by this HR payment order. These links support settlement-state updates without recalculating salary. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [__str__()](../../../../apps/payroll/models.py#L227).
- [beneficiary_name()](../../../../apps/payroll/models.py#L231).

## Computed properties (not stored fields)

### beneficiary_name

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/payroll/models.py#L231)

```python
def beneficiary_name(self):
        if self.person_id:
            return self.person.full_name
        if self.partner_id:
            return self.partner.label
        return self.beneficiary_label or "—"
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [payroll.Payment_payslips.payment](../Payment_payslips/payment.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
