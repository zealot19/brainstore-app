# payroll.Loan

An employee loan/advance/gift and its repayment terms, disbursement and recovered balance.

[Talencia / payroll](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `payroll_loan`.
- Source: [Declaration](../../../../apps/payroll/models.py#L35).
- Default ordering: `["-loan_date"]`.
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
| [contract](contract.md) | `ForeignKey` | The employment/subscription contract governing this record; the relationship target below distinguishes HR contracts from commercial document contracts. |
| [reason](reason.md) | `CharField` | The recorded business reason for this decision, movement or adjustment. |
| [to_repay](to_repay.md) | `BooleanField` | Whether the loan/advance is recoverable through deductions; false represents a gift with no repayment withholding. |
| [loan_date](loan_date.md) | `DateField` | The business date of the employee loan/advance. |
| [amount](amount.md) | `BigIntegerField` | The financial amount attached to this record. Its direction and effect are determined by the owning workflow, not by the field alone. |
| [interest_pct](interest_pct.md) | `DecimalField` | The percentage added to loan principal when deriving the total repayable amount. |
| [advance](advance.md) | `BigIntegerField` | The amount already repaid before the scheduled loan recovery begins. It is subtracted from the outstanding debt; it is not a new cash disbursement. |
| [months](months.md) | `PositiveSmallIntegerField` | The configured duration in months for the contract category or loan repayment schedule; the owning model distinguishes duration from a calendar-month number. |
| [installment](installment.md) | `BigIntegerField` | The scheduled monthly repayment amount for the loan, computed/checked with principal, interest, prior repayment and duration. |
| [start_period](start_period.md) | `CharField` | The first YYYY-MM payroll month scheduled to recover this loan. |
| [comments](comments.md) | `TextField` | Free-text context supporting the decision or entry. It does not replace structured status, amount or date fields. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [repaid_amount](repaid_amount.md) | `BigIntegerField` | The loan amount recovered by recorded payroll repayments, excluding the separate initial advance/already-repaid amount. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [total_due()](../../../../apps/payroll/models.py#L57).
- [remaining()](../../../../apps/payroll/models.py#L62).
- [progress()](../../../../apps/payroll/models.py#L66).

## Computed properties (not stored fields)

### total_due

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/payroll/models.py#L57)

```python
def total_due(self):
        from decimal import Decimal, ROUND_HALF_UP
        return int((Decimal(self.amount) * (1 + Decimal(self.interest_pct) / 100)).quantize(Decimal(1), ROUND_HALF_UP))
```

### remaining

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/payroll/models.py#L62)

```python
def remaining(self):
        return max(0, self.total_due - self.advance - self.repaid_amount)
```

### progress

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/payroll/models.py#L66)

```python
def progress(self):
        return round(100 * (self.advance + self.repaid_amount) / self.total_due) if self.total_due else 0
```

### treasury

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/hr/models.py#L41)

```python
def treasury(self):
        return self.cash if self.pay_mode == "CASH" else self.bank if self.pay_mode in ("TRANSFER", "CHEQUE") else None
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [payroll.LoanInstallment.loan](../LoanInstallment/loan.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
