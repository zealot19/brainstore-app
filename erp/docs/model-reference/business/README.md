# Mercantis / commerce and stock

[All applications and models](../README.md)

| Model | Field pages | Purpose |
|---|---:|---|
| [business.Allocation](Allocation/README.md) | 4 | The part of one settlement applied to one commercial document. |
| [business.Article](Article/README.md) | 40 | A product/service in the commerce catalogue, with pricing, stock, recurring billing and account mappings. |
| [business.BankStatement](BankStatement/README.md) | 7 | Imported bank evidence for reconciliation; importing does not itself create financial movements. |
| [business.BankStatementLine](BankStatementLine/README.md) | 9 | One signed statement amount optionally matched to an existing treasury operation or collection. |
| [business.BizSettings](BizSettings/README.md) | 24 | Company commercial tax, credit, stock, default-payment and archiving policy. |
| [business.BizSettingsVersion](BizSettingsVersion/README.md) | 5 | A historical saved commercial-settings snapshot. |
| [business.CashCount](CashCount/README.md) | 10 | A recorded denomination count, expected balance and discrepancy for a treasury account. |
| [business.ContractEvent](ContractEvent/README.md) | 7 | A dated lifecycle event (for example suspension/restart/termination) for a recurring commercial contract. |
| [business.Document](Document/README.md) | 67 | A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain. |
| [business.DocumentLine](DocumentLine/README.md) | 14 | An article/packaging quantity and price in a commercial document, with source/fulfilled/returned tracking. |
| [business.Family](Family/README.md) | 11 | An article/packaging catalogue family. |
| [business.Numbering](Numbering/README.md) | 6 | A per-document-object manual/automatic/semi-automatic numbering format. |
| [business.Operation](Operation/README.md) | 26 | A commercial expense, receipt, transfer or partner-account operation with linked shared treasury movements. |
| [business.OperationNature](OperationNature/README.md) | 15 | A category/account/default for commercial miscellaneous operations. |
| [business.Operation_treasury_operations](Operation_treasury_operations/README.md) | 3 | Django-generated membership table connecting the two ends of a many-to-many relationship owned by business.Operation. Each row represents one association, not a separate business transaction. |
| [business.Packaging](Packaging/README.md) | 19 | A stocked/depositable packaging reference distinct from the goods it accompanies. |
| [business.Partner](Partner/README.md) | 37 | A commerce customer or supplier with credit, tax, payment, bank and delivery terms. |
| [business.Partner_managers](Partner_managers/README.md) | 3 | Django-generated membership table connecting the two ends of a many-to-many relationship owned by business.Partner. Each row represents one association, not a separate business transaction. |
| [business.PosCheckout](PosCheckout/README.md) | 9 | Instance-local durable checkout identity linking an unchanged cashier request to its original document/change without replaying sale effects. Excluded from replication and module restore. |
| [business.PosSession](PosSession/README.md) | 11 | A point-of-sale cash-desk day/shift and its sales/cash/credit totals. |
| [business.PriceRange](PriceRange/README.md) | 7 | One quantity bracket offering a discount or fixed sales price for an article. |
| [business.Promotion](Promotion/README.md) | 14 | A dated discount/promotion rule assigned to articles/lines. |
| [business.SalesRep](SalesRep/README.md) | 18 | A sales representative, optionally linked to an application account. |
| [business.Settlement](Settlement/README.md) | 29 | A customer/supplier receipt/payment or credit/deposit treatment linked to shared treasury movements. |
| [business.Settlement_treasury_operations](Settlement_treasury_operations/README.md) | 3 | Django-generated membership table connecting the two ends of a many-to-many relationship owned by business.Settlement. Each row represents one association, not a separate business transaction. |
| [business.StockCount](StockCount/README.md) | 8 | A physical count snapshot used to reconcile theoretical and counted stock. |
| [business.StockLot](StockLot/README.md) | 12 | The on-hand quantity and cost of an article/packaging lot at a warehouse/location, optionally with expiry. |
| [business.StockMove](StockMove/README.md) | 18 | An append-only stock movement with before/after quantities, costing and reversal lineage. |
| [business.Transformation](Transformation/README.md) | 11 | A stock conversion consuming one article quantity and producing another. |
| [business.Unit](Unit/README.md) | 11 | A named stock/sales unit of measure. |
| [business.Warehouse](Warehouse/README.md) | 16 | A stock location attached to a branch with keeper and manager access. |
| [business.Warehouse_managers](Warehouse_managers/README.md) | 3 | Django-generated membership table connecting the two ends of a many-to-many relationship owned by business.Warehouse. Each row represents one association, not a separate business transaction. |

[Final chapter: intermodule communication](../99-intermodule-communication.md)
