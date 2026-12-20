# Shared treasury (Transvia, Talencia and Mercantis)

[All applications and models](../README.md)

| Model | Field pages | Purpose |
|---|---:|---|
| [treasury.CashSession](CashSession/README.md) | 37 | A transport cashier’s planned/open/closed/settled shift, with collection totals and cash-count reconciliation. |
| [treasury.Denomination](Denomination/README.md) | 13 | A monetary bill/coin denomination used for cash counting. |
| [treasury.ExplanationRequest](ExplanationRequest/README.md) | 20 | A formal request to explain a cash discrepancy, with due time and response state. |
| [treasury.MobileMoneyAccount](MobileMoneyAccount/README.md) | 16 | Company merchant configuration for provider-confirmed treasury collections/refunds, with encrypted credentials and an explicitly selected provider endpoint. |
| [treasury.MobileMoneyIntent](MobileMoneyIntent/README.md) | 26 | Durable provider reference, request identity, verification state and linked treasury effect for one collection or full refund. |
| [treasury.Operation](Operation/README.md) | 31 | The shared validated treasury movement journal for expenses, receipts and transfers, including producer/reversal links. |
| [treasury.Payment](Payment/README.md) | 14 | A transport collection-register row allocated to its ticket/baggage/parcel, cashier session and tender. |
| [treasury.PaymentMethod](PaymentMethod/README.md) | 14 | An enabled transport tender/mode and whether it requires an actual payment. |
| [treasury.RefundPolicy](RefundPolicy/README.md) | 13 | A baggage/parcel refund rule defining percentage/fixed deduction according to its category. |
| [treasury.Treasury](Treasury/README.md) | 40 | The shared cash, bank or Mobile Money account used by transport, payroll and commerce. |
| [treasury.TreasurySettings](TreasurySettings/README.md) | 11 | A branch’s shift length and whether partial parcel withdrawals are allowed. |
| [treasury.Treasury_managers](Treasury_managers/README.md) | 3 | Django-generated membership table connecting the two ends of a many-to-many relationship owned by treasury.Treasury. Each row represents one association, not a separate business transaction. |
| [treasury.ValueType](ValueType/README.md) | 12 | A named non-cash/other-value category offered during counting. |

[Final chapter: intermodule communication](../99-intermodule-communication.md)
