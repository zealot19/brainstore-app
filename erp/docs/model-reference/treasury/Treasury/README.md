# treasury.Treasury

The shared cash, bank or Mobile Money account used by transport, payroll and commerce.

[Shared treasury (Transvia, Talencia and Mercantis)](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `treasury_treasury`.
- Source: [Declaration](../../../../apps/treasury/models.py#L18).
- Default ordering: `["kind", "code"]`.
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
| [nature](nature.md) | `CharField` | The treasury account’s operational role (principal, counter, branch, third party or deposit), distinct from cash/bank/Mobile Money kind. |
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [code](code.md) | `CharField` | A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [gl_account](gl_account.md) | `CharField` | A general-ledger account number/prefix supplied to accounting integration. It is text, not a database foreign key to accounting.Account. |
| [journal](journal.md) | `ForeignKey` | The accounting journal used by this account/entry/import, including its manager, type and account-prefix controls. |
| [allow_negative_balance](allow_negative_balance.md) | `BooleanField` | Whether this treasury account permits validated operations that would leave its balance below zero, subject to service checks. |
| [min_balance](min_balance.md) | `BigIntegerField` | The account’s configured minimum balance used by treasury validation. |
| [partner](partner.md) | `ForeignKey` | Links this treasury.Treasury record to its associated partner (fleet.Partner). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [rib](rib.md) | `CharField` | The complete supplied bank-account identity used in payment details. |
| [merchant_number](merchant_number.md) | `CharField` | The treasury/mobile-payment merchant identity used in collection details. |
| [is_main](is_main.md) | `BooleanField` | Marks a treasury account as the principal account for its relevant selection context. |
| [active](active.md) | `BooleanField` | Whether this reference/rule is enabled for normal selection or processing. Existing historical links are not physically deleted by switching it off. |
| [account_type](account_type.md) | `CharField` | Classifies a bank account as current or savings for commercial account details. |
| [currency](currency.md) | `CharField` | The currency code in which this configuration/price/account is denominated. It is not itself an exchange-rate history. |
| [opening_balance](opening_balance.md) | `BigIntegerField` | The initial balance used before subsequent recorded movements. Do not enter the same opening value again as a duplicate movement. |
| [use_deposit](use_deposit.md) | `BooleanField` | Whether the shared treasury account is offered/allowed for commercial deposit operations. |
| [use_sale](use_sale.md) | `BooleanField` | Whether the shared treasury account is offered/allowed for commercial sales receipts. |
| [use_purchase](use_purchase.md) | `BooleanField` | Whether the shared treasury account is offered/allowed for commercial purchase payments. |
| [use_misc](use_misc.md) | `BooleanField` | Whether the shared treasury account is offered/allowed for commercial miscellaneous operations. |
| [bank_code](bank_code.md) | `CharField` | The bank component of the bank-account identifier. |
| [agency_code](agency_code.md) | `CharField` | The banking-branch component of the bank-account identifier; it is not the ERP branch foreign key. |
| [account_number](account_number.md) | `CharField` | The account-number component of the bank-account identifier. |
| [rib_key](rib_key.md) | `CharField` | The check-key component of the bank-account identifier. |
| [swift](swift.md) | `CharField` | The bank’s SWIFT/BIC identifier for payment instructions. |
| [iban](iban.md) | `CharField` | The supplied international bank-account identifier. |
| [phone](phone.md) | `CharField` | A contact telephone number used to identify/contact the person or organization; it may also supply notification recipients. |
| [email](email.md) | `EmailField` | A contact email address. Storing it does not prove mail has been sent or delivered. |
| [closed](closed.md) | `BooleanField` | The cash-account closure marker maintained by its point-of-sale/treasury workflow; it differs from disabling the reference with active. |
| [managers](managers.md) | `ManyToManyField` | The explicitly assigned user managers for this resource. The relevant service combines this list with normal module/action privileges; an empty-list policy depends on that resource. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_treasury_code

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_treasury_code",
  "fields": [
    "company",
    "code"
  ],
  "definition": {
    "name": "uniq_treasury_code",
    "fields": [
      "company",
      "code"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/treasury/models.py#L64).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [business.BankStatement.treasury](../../business/BankStatement/treasury.md)
- [business.CashCount.treasury](../../business/CashCount/treasury.md)
- [business.Document.advance_treasury](../../business/Document/advance_treasury.md)
- [business.Operation.treasury](../../business/Operation/treasury.md)
- [business.Operation.counter_treasury](../../business/Operation/counter_treasury.md)
- [business.PosCheckout.treasury](../../business/PosCheckout/treasury.md)
- [business.PosSession.treasury](../../business/PosSession/treasury.md)
- [business.Settlement.treasury](../../business/Settlement/treasury.md)
- [courier.Baggage.treasury](../../courier/Baggage/treasury.md)
- [courier.Parcel.treasury](../../courier/Parcel/treasury.md)
- [hr.Contract.bank](../../hr/Contract/bank.md)
- [hr.Contract.cash](../../hr/Contract/cash.md)
- [hr.ExternalStaff.bank](../../hr/ExternalStaff/bank.md)
- [hr.ExternalStaff.cash](../../hr/ExternalStaff/cash.md)
- [hr.Internship.bank](../../hr/Internship/bank.md)
- [hr.Internship.cash](../../hr/Internship/cash.md)
- [hr.LeaveRequest.bank](../../hr/LeaveRequest/bank.md)
- [hr.LeaveRequest.cash](../../hr/LeaveRequest/cash.md)
- [hr.Mission.bank](../../hr/Mission/bank.md)
- [hr.Mission.cash](../../hr/Mission/cash.md)
- [hr.Partner.bank](../../hr/Partner/bank.md)
- [hr.Partner.cash](../../hr/Partner/cash.md)
- [hr.PayTarget.bank](../../hr/PayTarget/bank.md)
- [hr.PayTarget.cash](../../hr/PayTarget/cash.md)
- [hr.Person.bank](../../hr/Person/bank.md)
- [payroll.Loan.bank](../../payroll/Loan/bank.md)
- [payroll.Loan.cash](../../payroll/Loan/cash.md)
- [payroll.Payment.treasury_account](../../payroll/Payment/treasury_account.md)
- [payroll.Payslip.treasury](../../payroll/Payslip/treasury.md)
- [ticketing.Ticket.treasury](../../ticketing/Ticket/treasury.md)
- [treasury.CashSession.treasury](../CashSession/treasury.md)
- [treasury.CashSession.transfer_to](../CashSession/transfer_to.md)
- [treasury.ExplanationRequest.treasury](../ExplanationRequest/treasury.md)
- [treasury.MobileMoneyAccount.treasury](../MobileMoneyAccount/treasury.md)
- [treasury.Operation.treasury](../Operation/treasury.md)
- [treasury.Operation.counter_treasury](../Operation/counter_treasury.md)
- [treasury.Payment.treasury](../Payment/treasury.md)
- [treasury.Treasury_managers.treasury](../Treasury_managers/treasury.md)
- [trips.Trip.road_fee_treasury](../../trips/Trip/road_fee_treasury.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
