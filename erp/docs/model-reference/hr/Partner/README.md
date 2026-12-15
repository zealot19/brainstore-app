# hr.Partner

An HR organization receiving deductions (tax/social/mutual) or supplying external staff.

[Talencia / human resources](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `hr_partner`.
- Source: [Declaration](../../../../apps/hr/models.py#L202).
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
| [pay_mode](pay_mode.md) | `CharField` | The payout method used for this HR record, such as cash, transfer, cheque or inclusion in salary. |
| [bank](bank.md) | `ForeignKey` | The configured payout bank account when this HR record uses bank/cheque/transfer treatment. |
| [cash](cash.md) | `ForeignKey` | The configured payout cash account when this HR record uses cash payment. |
| [code](code.md) | `CharField` | A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [bank_domiciliation](bank_domiciliation.md) | `CharField` | The bank/domiciliation details for the HR organization receiving payments. |
| [account_number](account_number.md) | `CharField` | The account-number component of the bank-account identifier. |
| [address](address.md) | `TextField` | The recorded postal/street address used for contact, documents or operational location. |
| [gl_account](gl_account.md) | `CharField` | A general-ledger account number/prefix supplied to accounting integration. It is text, not a database foreign key to accounting.Account. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_hr_partner_code

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_hr_partner_code",
  "fields": [
    "company",
    "code"
  ],
  "definition": {
    "name": "uniq_hr_partner_code",
    "fields": [
      "company",
      "code"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/hr/models.py#L215).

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

- [hr.Deduction.beneficiary](../Deduction/beneficiary.md)
- [hr.ExternalStaff.partner](../ExternalStaff/partner.md)
- [payroll.Payment.partner](../../payroll/Payment/partner.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
