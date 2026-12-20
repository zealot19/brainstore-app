# business.Document

A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain.

[Mercantis / commerce and stock](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `business_document`.
- Source: [Declaration](../../../../apps/business/models.py#L443).
- Default ordering: `["-date", "-created_at"]`.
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
| [direction](direction.md) | `CharField` | The purchase/sale, inbound/outbound or synchronization direction selecting the owning workflow. Exact stored choices below define the valid directions. |
| [kind](kind.md) | `CharField` | The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below. |
| [number](number.md) | `CharField` | The human-readable business/document reference used for lookup and printed evidence. It is separate from the database primary key. |
| [external_number](external_number.md) | `CharField` | The number supplied by the customer/supplier on the external document, distinct from the ERP’s internal document number. |
| [date](date.md) | `DateField` | The business/accounting date assigned to this operation; it can differ from the technical creation timestamp. |
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [partner](partner.md) | `ForeignKey` | Links this business.Document record to its associated partner (business.Partner). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [source](source.md) | `ForeignKey` | The preceding commercial document from which this one was converted, preserving lineage and remaining-quantity controls. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [discount_type](discount_type.md) | `CharField` | Whether the commercial document’s primary discount is interpreted as a percentage or fixed amount. |
| [discount](discount.md) | `DecimalField` | The primary document-discount input, interpreted according to discount_type. |
| [rebate_rate](rebate_rate.md) | `DecimalField` | The additional commercial rebate percentage applied by the document total calculation. |
| [cash_discount_rate](cash_discount_rate.md) | `DecimalField` | The cash/early-payment discount percentage applied by the document total calculation. |
| [vat_rate](vat_rate.md) | `DecimalField` | The VAT percentage used when calculating this transaction’s tax snapshot; it is configuration, not proof of the legally applicable rate. |
| [precompte_rate](precompte_rate.md) | `DecimalField` | The prepayment/withholding percentage snapshotted on the commercial document for its total calculation. |
| [excise_rate](excise_rate.md) | `DecimalField` | The configured/snapshotted excise-duty percentage used by commercial total calculation. |
| [abatement_rate](abatement_rate.md) | `DecimalField` | The commercial abatement percentage applied by the document calculation where supported. |
| [transport_fee](transport_fee.md) | `BigIntegerField` | The commercial document’s additional transport charge included by its total calculation. |
| [currency](currency.md) | `CharField` | The currency code in which this configuration/price/account is denominated. It is not itself an exchange-rate history. |
| [validity_days](validity_days.md) | `PositiveSmallIntegerField` | The commercial quotation/offer validity duration in days. |
| [delivery_mode](delivery_mode.md) | `CharField` | The selected delivery arrangement used on commercial documents or proposed from partner defaults. |
| [delivery_name](delivery_name.md) | `CharField` | The delivery recipient/contact name used on commercial documents. |
| [delivery_address](delivery_address.md) | `CharField` | The delivery-address snapshot/default used for commercial documents. |
| [delivery_phone](delivery_phone.md) | `CharField` | The delivery contact’s telephone number. |
| [packaging_mode](packaging_mode.md) | `CharField` | The commercial document’s packaging arrangement, such as sale/deposit treatment where supported. |
| [deposit_days](deposit_days.md) | `PositiveSmallIntegerField` | The agreed duration for returnable/deposit packaging in a commercial document. |
| [warehouse](warehouse.md) | `ForeignKey` | Links this business.Document record to its associated warehouse (business.Warehouse). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [payment_mode](payment_mode.md) | `CharField` | The selected tender/payment method used to interpret the transaction; selecting a mode alone does not collect money. |
| [payment_days](payment_days.md) | `PositiveSmallIntegerField` | The agreed payment delay used to derive commercial due dates. |
| [advance](advance.md) | `BigIntegerField` | The advance payment entered while preparing the commercial document; linked advance_treasury/advance_operation trace the actual financial effect. |
| [advance_treasury](advance_treasury.md) | `ForeignKey` | Links this business.Document record to its associated treasury (treasury.Treasury). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [advance_operation](advance_operation.md) | `ForeignKey` | The shared treasury movement produced for the document’s advance, used to prevent losing/duplicating its financial effect. |
| [reason](reason.md) | `CharField` | The recorded business reason for this decision, movement or adjustment. |
| [comment](comment.md) | `TextField` | A free-text explanation accompanying this operation or configuration. |
| [cancel_reason](cancel_reason.md) | `CharField` | The explanation retained when this commercial record is cancelled. |
| [locked](locked.md) | `BooleanField` | Whether normal editing of this commercial document is locked by the workflow. |
| [stock_moved](stock_moved.md) | `BooleanField` | The workflow marker indicating that this delivery/return already produced its stock effect; used to prevent applying the same effect twice. |
| [pos_session](pos_session.md) | `ForeignKey` | Links this business.Document record to its associated pos session (business.PosSession). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [contract](contract.md) | `ForeignKey` | The employment/subscription contract governing this record; the relationship target below distinguishes HR contracts from commercial document contracts. |
| [period_start](period_start.md) | `DateField` | The first date of the subscription period represented by this generated commercial invoice. |
| [period_end](period_end.md) | `DateField` | The final date of the subscription period represented by this generated commercial invoice. |
| [contract_type](contract_type.md) | `CharField` | For a subscription document, the prepaid/postpaid billing basis; this scalar is distinct from the HR ContractType relationship. |
| [periodicity](periodicity.md) | `CharField` | The recurrence unit used by the subscription contract to generate billing periods. |
| [period_count](period_count.md) | `PositiveSmallIntegerField` | The number of period units making up a recurring billing interval. |
| [reference_date](reference_date.md) | `DateField` | The subscription’s anchor date used to align generated billing periods. |
| [invoice_offset_days](invoice_offset_days.md) | `SmallIntegerField` | The configured day offset used when dating/generating subscription invoices relative to their billing period. |
| [exported_at](exported_at.md) | `DateTimeField` | The recorded accounting-export/integration marker on the commercial document. Creating a document alone does not guarantee a validated ledger entry. |
| [archived](archived.md) | `BooleanField` | Whether this commercial document has been moved out of the normal active-document view. |
| [gross](gross.md) | `BigIntegerField` | The calculated gross commercial line amount before document-level discounts, rebates and taxes. |
| [discount_amount](discount_amount.md) | `BigIntegerField` | The monetary result of the primary document discount calculation. |
| [rebate_amount](rebate_amount.md) | `BigIntegerField` | The monetary result of the document rebate calculation. |
| [cash_discount_amount](cash_discount_amount.md) | `BigIntegerField` | The monetary result of the cash-discount calculation. |
| [net_ht](net_ht.md) | `BigIntegerField` | The commercial document’s calculated net amount excluding tax after its applicable discounts/rebates. |
| [excise_amount](excise_amount.md) | `BigIntegerField` | The calculated commercial excise-duty amount. |
| [vat_amount](vat_amount.md) | `BigIntegerField` | The calculated VAT amount on the commercial document. |
| [precompte_amount](precompte_amount.md) | `BigIntegerField` | The calculated commercial prepayment/withholding amount. |
| [total_ttc](total_ttc.md) | `BigIntegerField` | The calculated commercial document total including applicable taxes/charges, before considering payments already allocated. |
| [paid_amount](paid_amount.md) | `BigIntegerField` | The amount already settled against this entitlement/document. The unpaid balance is derived from its total and applicable settlement rules. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

Additional model indexes:

```json
[
  {
    "name": "business_do_company_725fd8_idx",
    "fields": [
      "company",
      "direction",
      "kind",
      "status",
      "date"
    ]
  },
  {
    "name": "business_do_partner_cfd793_idx",
    "fields": [
      "partner",
      "kind",
      "status"
    ]
  }
]
```

## Declared model methods

- [__str__()](../../../../apps/business/models.py#L522).
- [rest()](../../../../apps/business/models.py#L526).
- [due_date()](../../../../apps/business/models.py#L530).
- [is_first_status()](../../../../apps/business/models.py#L535).
- [status_label()](../../../../apps/business/models.py#L538).

## Computed properties (not stored fields)

### rest

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/business/models.py#L526)

```python
def rest(self):
        return max(0, self.total_ttc - self.paid_amount) if self.kind in ("INVOICE", "CREDIT_NOTE") else 0
```

### due_date

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/business/models.py#L530)

```python
def due_date(self):
        from datetime import timedelta
        return self.date + timedelta(days=self.payment_days or 0)
```

### is_first_status

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/business/models.py#L535)

```python
def is_first_status(self):
        return self.status == STATUSES[self.kind][0][0]
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [business.Allocation.document](../Allocation/document.md)
- [business.ContractEvent.contract](../ContractEvent/contract.md)
- [business.Document.source](source.md)
- [business.Document.contract](contract.md)
- [business.DocumentLine.document](../DocumentLine/document.md)
- [business.PosCheckout.document](../PosCheckout/document.md)
- [business.Settlement.credit_note](../Settlement/credit_note.md)
- [business.StockMove.document](../StockMove/document.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
