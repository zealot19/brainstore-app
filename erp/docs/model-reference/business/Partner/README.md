# business.Partner

A commerce customer or supplier with credit, tax, payment, bank and delivery terms.

[Mercantis / commerce and stock](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `business_partner`.
- Source: [Declaration](../../../../apps/business/models.py#L126).
- Default ordering: `["name"]`.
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
| [role](role.md) | `CharField` | The business role/classification of this record, distinct from an application permission grant unless the model is an access-control model. |
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [code](code.md) | `CharField` | A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique. |
| [name](name.md) | `CharField` | The human-readable name used to identify the record in lists and selections. |
| [person_type](person_type.md) | `CharField` | Whether the commercial partner is a natural person or legal organization. |
| [credit_limit](credit_limit.md) | `BigIntegerField` | The customer/supplier’s configured credit ceiling checked by relevant commercial validation. |
| [account_code](account_code.md) | `CharField` | The general-ledger account number/prefix for this partner/category in accounting imports; it is stored as text rather than an Account foreign key. |
| [phone](phone.md) | `CharField` | A contact telephone number used to identify/contact the person or organization; it may also supply notification recipients. |
| [email](email.md) | `EmailField` | A contact email address. Storing it does not prove mail has been sent or delivered. |
| [po_box](po_box.md) | `CharField` | Postal box/address details used in correspondence and printed documents. |
| [niu](niu.md) | `CharField` | The taxpayer identifier included in the organization’s tax/contact/document details; model validation and administrative verification are separate. |
| [rccm](rccm.md) | `CharField` | The commercial-register identifier recorded for company/partner documents. |
| [registered](registered.md) | `BooleanField` | Whether the commercial partner is configured as registered for the applicable withholding/prepayment treatment. |
| [address](address.md) | `TextField` | The recorded postal/street address used for contact, documents or operational location. |
| [sales_rep](sales_rep.md) | `ForeignKey` | Links this business.Partner record to its associated sales rep (business.SalesRep). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [payment_mode](payment_mode.md) | `CharField` | The selected tender/payment method used to interpret the transaction; selecting a mode alone does not collect money. |
| [payment_days](payment_days.md) | `PositiveSmallIntegerField` | The agreed payment delay used to derive commercial due dates. |
| [currency](currency.md) | `CharField` | The currency code in which this configuration/price/account is denominated. It is not itself an exchange-rate history. |
| [bank_name](bank_name.md) | `CharField` | The name of the beneficiary’s banking institution used in payment details. |
| [bank_account](bank_account.md) | `CharField` | The bank account reference supplied for payment instructions; this text is not a link to the shared treasury ledger. |
| [delivery_mode](delivery_mode.md) | `CharField` | The selected delivery arrangement used on commercial documents or proposed from partner defaults. |
| [delivery_days](delivery_days.md) | `PositiveSmallIntegerField` | The partner’s expected delivery delay in days. |
| [delivery_name](delivery_name.md) | `CharField` | The delivery recipient/contact name used on commercial documents. |
| [delivery_address](delivery_address.md) | `CharField` | The delivery-address snapshot/default used for commercial documents. |
| [delivery_phone](delivery_phone.md) | `CharField` | The delivery contact’s telephone number. |
| [counter_customer](counter_customer.md) | `BooleanField` | Marks the generic walk-in customer used by the point-of-sale flow rather than a specifically identified customer account. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [managers](managers.md) | `ManyToManyField` | The explicitly assigned user managers for this resource. The relevant service combines this list with normal module/action privileges; an empty-list policy depends on that resource. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_biz_partner

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_biz_partner",
  "fields": [
    "company",
    "role",
    "code"
  ],
  "definition": {
    "name": "uniq_biz_partner",
    "fields": [
      "company",
      "role",
      "code"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


Additional model indexes:

```json
[
  {
    "name": "business_pa_company_273410_idx",
    "fields": [
      "company",
      "role",
      "name"
    ]
  }
]
```

## Declared model methods

- [__str__()](../../../../apps/business/models.py#L168).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [business.Article.supplier](../Article/supplier.md)
- [business.Document.partner](../Document/partner.md)
- [business.Operation.partner](../Operation/partner.md)
- [business.Partner_managers.partner](../Partner_managers/partner.md)
- [business.Settlement.partner](../Settlement/partner.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
