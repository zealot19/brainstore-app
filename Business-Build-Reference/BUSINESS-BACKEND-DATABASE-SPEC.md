# Brainstore G-Business — Backend & Database Specification

**Module:** G-Business — commercial management: partners, treasury, catalogue, stock, purchases, sales, subscriptions, point of sale, miscellaneous operations, settlements, statistics (BrainStore Post Modern ERP, legacy V 2.0.5)
**Front-end it serves:** `Business-Build-Reference/index.html` (50 screens, 13 menus)
**Target stack:** Django 5 (server-rendered templates or a Next.js front) · Django REST Framework · PostgreSQL 16 · Celery + Redis · S3-compatible storage · django-fsm · WeasyPrint · openpyxl
**Version:** 1.0 — 28 Nov 2026
**Companion documents:** `ADMIN-BACKEND-DATABASE-SPEC.md` (authoritative for `core_` / `iam_` / `audit_` tables: company, branches, users, privileges, number sequences, attachments, audit), `ACCOUNTING-BACKEND-DATABASE-SPEC.md` (consumes the export in §15.3), `TRANSPORT-BACKEND-DATABASE-SPEC.md` (G-Booking, whose ticket, baggage and parcel revenue is invoiced here through the RESART / BAGART / COLART articles), `BACKEND-DATABASE-SPEC.md` (G-HR & Payroll).
**Status:** Proposal, to be validated with the sales manager, the store keeper, the chief accountant and the tax adviser (see §17.5)

---

## Table of contents

1. [Scope and principles](#1-scope-and-principles)
2. [Architecture](#2-architecture)
3. [Global conventions](#3-global-conventions)
4. [Data model overview](#4-data-model-overview)
5. [Tables — Settings and numbering](#5-tables--settings-and-numbering)
6. [Tables — Partners](#6-tables--partners)
7. [Tables — Treasury](#7-tables--treasury)
8. [Tables — Catalogue](#8-tables--catalogue)
9. [Tables — Stock](#9-tables--stock)
10. [Tables — Commercial documents](#10-tables--commercial-documents)
11. [Tables — Settlements and miscellaneous operations](#11-tables--settlements-and-miscellaneous-operations)
12. [State machines](#12-state-machines)
13. [Business rules and algorithms](#13-business-rules-and-algorithms)
14. [Reports and dashboard](#14-reports-and-dashboard)
15. [REST API and integrations](#15-rest-api-and-integrations)
16. [Authorisation and audit](#16-authorisation-and-audit)
17. [Jobs, non-functional requirements, seed, migration, tests, open points](#17-jobs-non-functional-requirements-seed-migration-tests-open-points)
18. [Appendix A — Screen → API → Tables matrix](#appendix-a--screen--api--tables-matrix)
19. [Appendix B — Validation and error messages](#appendix-b--validation-and-error-messages)
20. [Appendix C — Tax computation reference](#appendix-c--tax-computation-reference)
21. [Appendix D — Legacy features not carried over](#appendix-d--legacy-features-not-carried-over)

---

## 1. Scope and principles

### 1.1 What the backend must support

Every behaviour visible in the prototype must exist server-side:

- **Settings:** default tax rates (VAT 19.25 %, précompte 1 % for registered / 5 % for non-registered partners, excise duty 25 %, abatement 10 / 15 %), default payment term, default customer credit limit, "allow sale beyond the limit", "allow negative stock", stock alerts, default storage location, numbering per object (23 keys: mode Manual / Automatic / Semi-automatic, format, size, last number), archiving dates per document type.
- **Partners:** customers, suppliers (three-step form: identity, payment, delivery), sales representatives; credit limit, registered/non-registered status (drives précompte), payment and delivery defaults, managers (users allowed to see/handle the partner), statement, live balance.
- **Treasury:** banks and Mobile Money wallets (RIB fields, usage flags deposit / sale / purchase / miscellaneous, minimum balance), cash desks (open / closed, denomination count "billetage" with gap), statements.
- **Catalogue:** families, units, promotions and sales (dated percentage), articles (goods, raw material, finished product, service; prices min / max; price ranges by quantity; recurring flag for subscriptions; expiry; accounting accounts), packaging (returnable / non-returnable, deposit price).
- **Stock:** warehouses and locations, stock **lots** (quantity, unit cost, deposit date, expiry), manual entry / exit, transformation (consume A, produce B), physical count with automatic adjustment, movements journal with initial stock, final stock, unit cost and margin; FEFO consumption; reservations from customer orders; packaging on deposit.
- **Purchase and sales chains (symmetric):** price request → quote → order → delivery → return → invoice (DOIT) → credit note (AVOIR). Each document can be converted into the next with its lines; partial deliveries; line discounts, global discount (percentage or constant), rebate, cash discount, VAT, précompte, excise duty with abatement, transport fees; delivery and packaging information; advance on invoice; lock; attachments; print.
- **Subscriptions:** contracts (prepaid / postpaid, periodicity, start / end / reference date, invoice offset) with suspend / resume / terminate; generation of temporary invoices per period; validation into final invoices.
- **Point of sale:** counter sale on an open cash desk — cash, partial or credit; delivery and transport; one validation creates the invoice, the settlement, the stock exit and the receipt ticket; day summary; keyboard shortcuts.
- **Miscellaneous operations:** expenses and income by configured nature, transfers between treasuries, direct operations on customer / supplier accounts; draft → validated → invalidated.
- **Settlements:** customer receipts and supplier payments, invoice-by-invoice allocation (automatic oldest-first or manual), deposit on account, bank fees, withholding, cheques and bills of exchange in portfolio → remitted → cashed, cancellation, receipt printing.
- **Statistics:** partner statements and balances, sales-rep statement, treasury statements, article / price / packaging lists, valued inventory, movement history, purchase and sales states (by partner, invoice list, analysis by article with margin), settlement states, miscellaneous operations by nature; exports CSV / XLSX / PDF.
- **Dashboard:** revenue (year vs previous), balances (banks, cash desks, customers, suppliers), ageing (0–30 / 31–60 / 61–90 / 91+ / overdue) for customers and suppliers, taxes collected and deductible, discounts granted, stock value and alerts, overdue invoices.
- **Accounting export** consumed by G-Accounting (§15.3).

### 1.2 Principles

1. **One commercial document table, many kinds.** Price requests, quotes, orders, deliveries, returns, invoices, credit notes, contracts and temporary invoices share `biz_document` + `biz_document_line`, discriminated by `direction` (SALE / PURCHASE) and `kind`. The chain is a self-reference (`source_id`).
2. **Every amount is recomputed server-side** from lines and header rates (§13.4, Appendix C). Totals sent by the client are ignored; stored totals are a cache refreshed in the same transaction.
3. **Stock is a ledger.** Quantities change only by inserting `biz_stock_move` rows; `biz_stock_lot.qty_on_hand` is maintained by trigger and never edited directly. A move is never updated or deleted — it is reversed by an opposite move.
4. **Balances are computed, not stored.** Partner balances, treasury balances, invoice "paid" and "rest" come from documents, settlement allocations and operations (§13.6–13.8), with materialized views for the dashboard.
5. **Immutability of fiscal documents.** A final invoice or credit note with a payment, a lock, or an export to accounting cannot be edited or deleted: corrections go through a credit note. Numbering is gap-free per key and year when the format contains `%Y`.
6. **Integer amounts in XAF** (`numeric(18,0)`); foreign-currency documents store `currency` + `exchange_rate` and the XAF amounts.
7. **No parallel books.** There is a single set of commercial records; nothing is hidden from or duplicated for statements (Appendix D).

---

## 2. Architecture

### 2.1 Django apps

| App | Responsibility | Tables |
|---|---|---|
| `biz_conf` | Settings, numbering, archiving | `biz_settings`, `biz_settings_history`, `biz_numbering` |
| `biz_partner` | Customers, suppliers, sales reps, managers | `biz_partner`, `biz_partner_manager`, `biz_sales_rep` |
| `biz_treasury` | Banks, Mobile Money, cash desks, cash counts | `biz_treasury`, `biz_treasury_manager`, `biz_cash_count` |
| `biz_catalog` | Families, units, promotions, articles, price ranges, packaging | `biz_family`, `biz_unit`, `biz_promotion`, `biz_article`, `biz_price_range`, `biz_packaging` |
| `biz_stock` | Warehouses, lots, moves, counts, transformations | `biz_warehouse`, `biz_warehouse_manager`, `biz_stock_lot`, `biz_stock_move`, `biz_stock_count`, `biz_stock_count_line` |
| `biz_doc` | Commercial documents, lines, attachments, contracts | `biz_document`, `biz_document_line`, `biz_document_attachment`, `biz_contract_event` |
| `biz_pay` | Settlements and allocations, miscellaneous operations and natures | `biz_settlement`, `biz_allocation`, `biz_operation`, `biz_operation_nature` |
| `biz_pos` | POS sessions (day) | `biz_pos_session` |
| `biz_reports` | Dashboard, statistics, exports, accounting export | views `biz_v_partner_ledger`, `biz_v_treasury_ledger`, `biz_mv_sales_month`, `biz_mv_stock_value` |

### 2.2 Runtime

- Django views (templates + HTMX) or a Next.js front consuming DRF; JWT / session auth from Administration.
- Celery: subscription invoice generation (scheduled daily + on demand), expiry and stock-alert notifications, exports, accounting export batches, materialized view refresh (every 5 min and on commit of large batches).
- PostgreSQL: `SERIALIZABLE` (or `SELECT … FOR UPDATE` on lots and sequences) for stock exits, numbering and settlement allocation; advisory lock per company + article for FEFO exits.
- Storage: attachments on S3 (`biz/{company}/{kind}/{year}/{document}/…`), 10 MB, PDF / JPG / PNG, ClamAV scan before availability.
- Printing: WeasyPrint templates per document kind (A4) and an 80 mm receipt template for the POS.

### 2.3 Units and conventions of the business

- Currency of account: XAF. Optional document currency USD / EUR / GBP with exchange rate.
- Tax regime: Cameroon (rates are settings, never constants in code).
- Branches (`core_branch`): SIEGE, DLA, YDE, BTA in the demo. Every partner, treasury, warehouse, document, settlement and operation belongs to a branch; users see the branches granted by Administration.

---

## 3. Global conventions

### 3.1 Common columns

`id bigint identity`, `company_id` FK `core_company`, `branch_id` FK `core_branch` (where meaningful), `created_at`, `updated_at`, `created_by_id`, `updated_by_id`, `version integer` (optimistic lock, 409 on mismatch), `archived boolean default false` (documents only, §13.14).

### 3.2 Types

| Concept | SQL type | Notes |
|---|---|---|
| Amount | `numeric(18,0)` | XAF |
| Unit price | `numeric(18,2)` | allows 0.5 XAF prices for bulk items; line totals rounded to 0 decimals |
| Quantity | `numeric(14,3)` | litres, kilograms, kilometres |
| Rate | `numeric(5,2)` | percent (19.25) |
| Codes | `varchar(20)` | upper-case for references; unique per company |
| Dates | `date`; timestamps `timestamptz` (UTC) shown in `Africa/Douala` | |
| Enums | `varchar(24)` + CHECK | values listed per table |

### 3.3 Deletion policy

| Entity | Rule |
|---|---|
| Partner | Soft-delete to "Corbeille" (`deleted_at`) if referenced; hard delete only if no document, settlement or operation. Restore from the bin. |
| Sales rep | Delete if no partner references them; else deactivate. |
| Treasury | Delete if no movement; else close (`active=false`). |
| Family / unit | Delete if unused. |
| Promotion | Delete if never applied to a line; else end it (`end_date = today`). |
| Article / packaging | Delete if no line, lot or move; else deactivate (`active=false`, hidden from pickers). |
| Warehouse | Delete if no lot ever; else deactivate. |
| Stock lot / move | Never deleted. |
| Document | Delete only in its first status (§12.1) and when nothing was derived from it (no child document, no allocation, no stock move, not locked). Otherwise cancel. |
| Settlement | Never deleted: cancel (status `CANCELLED`) with reason. |
| Operation | Delete in DRAFT; else invalidate. |

---

## 4. Data model overview

```mermaid
erDiagram
  biz_partner ||--o{ biz_document : "customer / supplier"
  biz_sales_rep ||--o{ biz_partner : portfolio
  biz_document ||--o{ biz_document_line : lines
  biz_document ||--o{ biz_document : "source (chain)"
  biz_document ||--o{ biz_document_attachment : pieces
  biz_document ||--o{ biz_contract_event : "contract history"
  biz_article ||--o{ biz_document_line : sold
  biz_article ||--o{ biz_price_range : ranges
  biz_promotion ||--o{ biz_article : applies
  biz_family ||--o{ biz_article : groups
  biz_article ||--o{ biz_stock_lot : lots
  biz_packaging ||--o{ biz_stock_lot : lots
  biz_warehouse ||--o{ biz_stock_lot : stores
  biz_stock_lot ||--o{ biz_stock_move : moves
  biz_document ||--o{ biz_stock_move : "caused by"
  biz_partner ||--o{ biz_settlement : pays
  biz_settlement ||--o{ biz_allocation : allocates
  biz_document ||--o{ biz_allocation : "paid by"
  biz_treasury ||--o{ biz_settlement : "cash in / out"
  biz_treasury ||--o{ biz_operation : "cash in / out"
  biz_operation_nature ||--o{ biz_operation : nature
  biz_treasury ||--o{ biz_cash_count : counts
  biz_pos_session ||--o{ biz_document : "counter sales"
```

Volumes (legacy production): ~127 000 customers (mostly individual travellers created by G-Booking), ~30 500 sales invoices, a few hundred purchase documents per year, ~200 articles. Indexes in §10.5; partition `biz_document_line` and `biz_stock_move` by year above 5 M rows.

---

## 5. Tables — Settings and numbering

### 5.1 `biz_settings` (1 row per company; every change copied to `biz_settings_history` with user and timestamp)

| Column | Type | Default | Rule |
|---|---|---|---|
| `vat_rate` | rate | 19.25 | 0–100 |
| `precompte_registered` | rate | 1 | applied when the partner is registered (`registered=true`) |
| `precompte_unregistered` | rate | 5 | applied otherwise |
| `excise_rate` | rate | 25 | proposed when an excise-liable article is on the document |
| `default_payment_days` | smallint | 30 | 0–365 |
| `default_credit_limit` | amount | 5 000 000 | applied to new customers |
| `allow_over_limit` | boolean | false | §13.9 |
| `allow_negative_stock` | boolean | false | §13.10 |
| `stock_alerts` | boolean | true | notification job §17.1 |
| `default_location` | varchar(20) | `A1` | proposed location for stock entries |
| `archive_before_{request,quote,order,delivery,return,invoice,credit_note}` | date | null | §13.14 |
| `currency` | char(3) | `XAF` | |

### 5.2 `biz_numbering` (one row per key, the legacy "Config Génération")

| Column | Type | Rule |
|---|---|---|
| `key` | enum | `client, fsseur, commercial, banque, caisse, article, emballage, magasin, demande, devis, commande, livraison, retour, facture, avoir, contrat, depense, recette, transfert, regclt, regfss, recu, virement` |
| `direction` | enum `SALE, PURCHASE, ANY` | documents can have separate sequences per direction (sales `INV-%n`, purchases keep the supplier's number in `external_number` + an internal sequence) |
| `mode` | enum `MANUAL, AUTO, SEMI` | MANUAL: number typed, uniqueness checked; AUTO: assigned at creation, read-only; SEMI: proposed, editable, uniqueness checked |
| `format` | varchar(40) | tokens `%n` number, `%Y` / `%y` year, `%m` month, `%d` day, `%a` branch code; e.g. `INV-%n`, `DV%n/%Y`, `%n/%Y` |
| `size` | smallint | zero-padding of `%n` (1–10) |
| `last_number` | integer | last used; reset to 0 on 1 January when the format contains `%Y` / `%y` (row per year in `biz_numbering_year(key, year, last_number)`) |
| `branch_id` | FK null | null = company-wide; a row per branch when the format contains `%a` and branches number independently |

Defaults (demo and legacy): customers `CLT-%n`, suppliers `SUP-%n`, quotes `DV%n/%Y`, orders `BC%n/%Y`, deliveries `BL%n/%Y`, returns `RET-%n`, invoices `INV-%n`, credit notes `NOTE-%n`, contracts `CT%n/%Y`, expenses `EXP-%n` (last 2090), income `INC-%n` (last 43), transfers `TRF-%n` (last 541), receipts `%n/%Y` size 5. Banks default to MANUAL, cash desks to SEMI.

Numbering is obtained with `SELECT … FOR UPDATE` on the sequence row inside the creating transaction; a rolled-back creation does not consume a number. Temporary subscription invoices use `TMP-{contract}-{MM}` and receive a real invoice number only when validated (§13.12).

---

## 6. Tables — Partners

### 6.1 `biz_partner` (customers and suppliers in one table)

| Column | Type | Rule |
|---|---|---|
| `role` | enum `CUSTOMER, SUPPLIER` | a company that is both gets two rows (separate balances, as legacy) linked by `twin_id` |
| `code` | varchar(20) | unique per company + role; numbering key `client` / `fsseur` |
| `name` | varchar(160) | required ("Désignation") |
| `person_type` | enum `LEGAL, NATURAL` | "Morale / Physique" |
| `credit_limit` | amount | customers: "Seuil d'endettement"; 0 = no limit |
| `account_code` | varchar(12) | ledger sub-account (4111xx / 4011xx); proposed from the accounting plan |
| `currency` | char(3) | XAF, USD, EUR, GBP |
| `phone`, `email`, `po_box`, `address` | | |
| `niu` | varchar(20) | tax identifier; required for LEGAL persons when `registered=true` |
| `rccm` | varchar(40) | trade register |
| `registered` | boolean | "inscrit" — drives the précompte rate |
| `payment_mode` | enum `CASH, CHEQUE, TRANSFER, DEPOSIT, MOBILE_MONEY, BILL` | default on documents |
| `payment_days` | smallint | default term |
| `bank_name`, `bank_account` | | partner's bank for transfers |
| `delivery_mode`, `delivery_days`, `delivery_name`, `delivery_address`, `delivery_po_box`, `delivery_phone`, `delivery_email` | | defaults copied into documents |
| `sales_rep_id` | FK `biz_sales_rep` null | customers only |
| `source_module` | enum `MANUAL, BOOKING, IMPORT` | customers created by G-Booking ticketing carry `BOOKING` |
| `counter_customer` | boolean | exactly one per company ("CLIENT COMPTOIR", code `CPT`): no credit, no précompte on POS tickets, cannot be deleted |
| `deleted_at` | timestamptz null | the bin ("Corbeille") |

`biz_partner_manager(partner_id, user_id)` — "Gestionnaires": when a partner has managers, only they (and users with the privilege *Tous les partenaires*) see and transact with it.

### 6.2 `biz_sales_rep`

`code` (numbering `commercial`), `last_name`, `first_name`, `phone`, `email`, `address`, `user_id` FK null (if the rep logs in), `active`. Computed in lists: number of customers, revenue excl. VAT of their customers' invoices in the period, outstanding.

---

## 7. Tables — Treasury

### 7.1 `biz_treasury` (banks, Mobile Money wallets and cash desks)

| Column | Type | Rule |
|---|---|---|
| `kind` | enum `BANK, MOBILE_MONEY, CASH` | |
| `code` | varchar(20) | unique; numbering `banque` (MANUAL) / `caisse` (SEMI) |
| `name` | varchar(120) | required |
| `account_type` | enum `CURRENT, SAVINGS` | banks |
| `account_code` | varchar(12) | 52x / 57x sub-account |
| `currency` | char(3) | |
| `opening_balance` | amount | at go-live |
| `min_balance` | amount | an outflow that would go below is refused (§13.8) |
| `use_deposit`, `use_sale`, `use_purchase`, `use_misc` | boolean | where the treasury may be chosen ("dépôt / vente / achat / régul.") |
| `bank_code`, `branch_code`, `account_number`, `rib_key`, `swift`, `iban`, `phone`, `email` | | RIB; `rib_key` checked by the standard CEMAC RIB modulo-97 rule |
| `status` | enum `OPEN, CLOSED` | cash desks; a CLOSED desk accepts no movement |
| `active` | boolean | |

`biz_treasury_manager(treasury_id, user_id)` — cashiers allowed to post on a desk.

### 7.2 `biz_cash_count` — Billetage

`treasury_id`, `counted_at`, `user_id`, `b10000, b5000, b2000, b1000, b500, p500, p100, p50, p25` (integers ≥ 0), `counted_total` (computed), `book_balance` (balance at `counted_at`, §13.8), `gap = counted_total − book_balance`, `comment`. A gap ≠ 0 can be regularised by an operation (expense "Manquant de caisse" or income "Excédent de caisse") created from the count.

---

## 8. Tables — Catalogue

### 8.1 `biz_family`, `biz_unit`

`code` unique, `name`. Units in the demo: p (pièce), l, kg, j (jour), mois, pl (place), fut, km.

### 8.2 `biz_promotion`

`kind` enum `PROMOTION, SALE` ("Promotion / Solde"), `code` unique, `rate` (0 < rate ≤ 90), `start_date`, `end_date` (≥ start). Status computed: `UPCOMING` (today < start), `ACTIVE`, `ENDED`.

### 8.3 `biz_article`

| Column | Type | Rule |
|---|---|---|
| `kind` | enum `GOODS, RAW_MATERIAL, PRODUCT, SERVICE` | SERVICE has no stock |
| `family_id`, `unit_id` | FK | |
| `ref` | varchar(30) | unique; numbering `article` |
| `replacement_ref` | varchar(30) | alternative article proposed when out of stock |
| `symbol`, `name` (required), `dimensions`, `weight`, `manufacturer`, `supplier_ref` | | |
| `warranty_months` | smallint | |
| `purchase_price` | price | default on purchase lines; updated (optional setting) to the last purchase price |
| `sale_price` | price | required for sellable articles |
| `min_price`, `max_price` | price | min ≤ sale ≤ max when set; a sales line below `min_price` is refused (except credit notes) and outside the range is flagged |
| `promotion_id` | FK null | |
| `alert_qty` | quantity | stock alert threshold |
| `expires` | boolean | lots get an expiry date |
| `shelf_life_months` | smallint | proposed expiry = deposit date + shelf life |
| `recurring` | boolean | usable on subscription contracts |
| `period` | enum `DAY, WEEK, MONTH, YEAR` | billing period when recurring |
| `period_count` | smallint | default contract length |
| `prorata` | boolean | first / last period invoiced pro rata temporis |
| `excise_liable` | boolean | proposes the excise duty on documents |
| `account_stock`, `account_variation`, `account_sale`, `account_purchase` | varchar(12) | used by the accounting export |
| `active` | boolean | |

System articles (seeded, not deletable): `RESART` (ticket revenue), `BAGART` (baggage), `COLART` (parcels) — services used by the G-Booking import (§15.4).

### 8.4 `biz_price_range` — Gamme de prix

`article_id`, `min_qty`, `max_qty` (min ≤ max, ranges of one article must not overlap — EXCLUDE constraint on `numrange(min_qty, max_qty, '[]')`), `kind` enum `PERCENT, FIXED_PRICE`, `rate` (PERCENT), `price` (FIXED_PRICE).

### 8.5 `biz_packaging` — Emballages

`kind` enum `RETURNABLE, NON_RETURNABLE`, `ref`, `name`, `family_id`, `unit_id`, `deposit_price`, `alert_qty`, `manufacturer`, `account_stock`, `active`. Stock of packaging uses the same lots and moves as articles (`item_type = PACKAGING`). Three quantities are shown: real stock, on deposit at customers (`consigned`), returned.

---

## 9. Tables — Stock

### 9.1 `biz_warehouse`

`code` (numbering `magasin`), `name`, `branch_id`, `keeper_user_id`, `address`, `active`; `biz_warehouse_manager(warehouse_id, user_id)`.

### 9.2 `biz_stock_lot`

| Column | Type | Rule |
|---|---|---|
| `item_type` | enum `ARTICLE, PACKAGING` | |
| `article_id` / `packaging_id` | FK | exactly one, CHECK |
| `warehouse_id` | FK | |
| `location` | varchar(20) | shelf ("emplacement"), default `biz_settings.default_location` |
| `qty_on_hand` | quantity | maintained by trigger from moves; ≥ 0 unless `allow_negative_stock` |
| `qty_reserved` | quantity | from open customer orders (§13.10) |
| `unit_cost` | price | cost of the entry that created the lot |
| `deposit_date` | date | |
| `expiry_date` | date null | required when the article `expires` |
| `status` | computed | `AVAILABLE`, `EXPIRED` (expiry < today), `EMPTY` (qty 0) |

Entry option "si existe" from legacy: when an entry targets an existing location with the same cost and expiry, the user chooses *same lot* (quantity added) or *new lot*; default: new lot when cost or expiry differ, same lot otherwise.

### 9.3 `biz_stock_move` (append-only)

| Column | Type | Rule |
|---|---|---|
| `lot_id` | FK | |
| `date` | date | |
| `direction` | enum `IN, OUT` | |
| `qty` | quantity > 0 | |
| `unit_cost` | price | cost of the lot for OUT; entry cost for IN |
| `unit_price` | price null | net selling price for sales exits |
| `margin` | amount | `(unit_price − unit_cost) × qty` for sales exits, else 0 |
| `origin` | enum `OPENING, DELIVERY, RETURN, DIRECT_INVOICE, POS, MANUAL_IN, MANUAL_OUT, TRANSFORMATION, COUNT, DEPOSIT, REVERSAL` | |
| `document_id` | FK null | causing document |
| `reference` | varchar(30) | e.g. `INV-INIT-2026`, `SOR-ATEL-1126`, `ENT-…`, `TRF-…` |
| `stock_before`, `stock_after` | quantity | article total (all warehouses) before / after — shown in the history |
| `reason` | varchar(200) | "motif" / "détail" |
| `reversal_of_id` | FK null | |

Trigger `biz_stock_move_ai`: updates `qty_on_hand` of the lot, rejects the insert if it would go negative and the company forbids negative stock (error `STOCK_NEGATIVE`), fills `stock_before / stock_after`.

### 9.4 `biz_stock_count` + `biz_stock_count_line` — Inventaire physique

Header: `number` (`INV-YYYYMMDD`), `date`, `warehouse_id` null (all), `status` `DRAFT, POSTED`, `user_id`. Lines: `lot_id`, `book_qty` (snapshot), `counted_qty`, `gap`. Posting inserts one `COUNT` move per non-zero gap (IN or OUT at lot cost) and freezes the count.

### 9.5 Transformation

Stored as two moves sharing a `reference` (`TRF-…`): OUT of the consumed article (FEFO, cost C) and IN of the produced article with `unit_cost = C / produced_qty`. Header table `biz_transformation(reference, date, warehouse_id, from_article, from_qty, to_article, to_qty, user_id)`.

---

## 10. Tables — Commercial documents

### 10.1 `biz_document`

| Column | Type | Rule |
|---|---|---|
| `direction` | enum `SALE, PURCHASE` | |
| `kind` | enum `REQUEST, QUOTE, ORDER, DELIVERY, RETURN, INVOICE, CREDIT_NOTE, CONTRACT, TEMP_INVOICE` | |
| `number` | varchar(30) | from `biz_numbering`; unique per company + direction + kind |
| `external_number` | varchar(40) | supplier's own number on purchase documents |
| `date` | date | required |
| `branch_id`, `partner_id` | FK | required; counter customer only on SALE INVOICE |
| `source_id` | FK self null | document it was created from (chain) |
| `status` | enum per kind (§12.1) | |
| `discount_type` | enum `PERCENT, AMOUNT` | "Pourcentage / Constant" |
| `discount` | numeric(18,2) | global discount |
| `rebate_rate` | rate | rabais |
| `cash_discount_rate` | rate | escompte |
| `vat_rate` | rate | 0 or settings value |
| `precompte_rate` | rate | 0, 1 or 5 |
| `excise_rate` | rate | 0 or 25 |
| `abatement_rate` | rate | 10 or 15 |
| `transport_fee` | amount | |
| `currency`, `exchange_rate` | | |
| `validity_days` | smallint | quotes |
| `delivery_mode`, `delivery_name`, `delivery_address`, `delivery_phone` | | |
| `packaging_mode` | enum `NONE, DEPOSIT, SOLD` | "Aucun / Emballages consignés / Emballages vendus" |
| `deposit_days` | smallint | consignment period |
| `warehouse_id` | FK null | deliveries / returns |
| `payment_mode`, `payment_days` | | invoices, contracts |
| `advance` | amount | invoices; requires `advance_treasury_id` |
| `advance_treasury_id` | FK null | |
| `reason` | enum `RETURNED_GOODS, PACKAGING, OFF_INVOICE_DISCOUNT` | credit notes |
| `comment` | text | "Observation" |
| `locked` | boolean | invoices ("Verrouiller") |
| `stock_moved` | boolean | true when the document itself moved stock (direct invoice, POS) |
| `pos_session_id` | FK null | counter sales |
| `contract_id` | FK self null | invoices generated from a contract |
| `period_start`, `period_end` | date | contracts and their invoices |
| `contract_type` | enum `PREPAID, POSTPAID` | contracts |
| `periodicity` | enum `DAY, WEEK, MONTH, YEAR` | contracts |
| `period_count` | smallint | contracts |
| `reference_date` | date | contracts: anchor of periods |
| `invoice_offset_days` | smallint | contracts: invoice date = period start (prepaid) or end (postpaid) + offset |
| `exported_at` | timestamptz null | accounting export (§15.3); once set, amounts are frozen |
| Cached totals | amount | `gross, discount_amount, rebate_amount, cash_discount_amount, net_ht, excise_amount, vat_amount, precompte_amount, total_ttc` — recomputed in the same transaction as any line change |
| `archived` | boolean | §13.14 |

### 10.2 `biz_document_line`

`document_id`, `position`, `item_type` (ARTICLE / PACKAGING / TEXT), `article_id` / `packaging_id` null, `label` (copied from the article, editable), `qty` (> 0), `unit_price` (≥ 0; 0 allowed on price requests), `line_discount_rate` (0–100; from price range or promotion, editable), `line_total` (computed `round(qty × unit_price × (1 − rate/100))`), `qty_delivered` (orders: cumulative from deliveries), `qty_returned` (deliveries: cumulative from returns), `source_line_id` (line it was copied from), `promotion_id` (the promotion that set the discount, for statistics), `warehouse_id` null.

### 10.3 `biz_document_attachment`

`document_id`, `file_id` FK `core_file` (Administration), `name`, `uploaded_by`, `uploaded_at`. "Utiliser une pièce jointe" (legacy) = link an existing `core_file` instead of uploading.

### 10.4 `biz_contract_event`

`contract_id`, `event` enum `CREATED, SUSPENDED, RESUMED, TERMINATED, INVOICES_GENERATED`, `date`, `reason`, `user_id`. Suspension periods are excluded from invoicing (§13.12).

### 10.5 Indexes and constraints

- `biz_document (company_id, direction, kind, status, date desc)`; `(partner_id, kind, status)`; `(source_id)`; `(contract_id, period_start)` unique where `status <> 'CANCELLED'` (one invoice per contract period).
- `biz_document_line (document_id, position)`; `(article_id)`.
- `biz_allocation (document_id)`, `(settlement_id)`.
- `biz_stock_lot (article_id, warehouse_id, expiry_date, deposit_date)` for FEFO.
- `biz_stock_move (lot_id, date)`, `(document_id)`.
- CHECK: invoice `advance ≤ total_ttc`; `advance > 0 ⇒ advance_treasury_id not null`; credit note requires `reason`; contract `period_end > period_start`.
- Trigger: refuses UPDATE of amounts or lines when `locked`, when `exported_at` is set, or when a non-cancelled allocation exists (except status sync).

---

## 11. Tables — Settlements and miscellaneous operations

### 11.1 `biz_settlement` — Règlements

| Column | Type | Rule |
|---|---|---|
| `direction` | enum `SALE, PURCHASE` | customer receipt / supplier payment |
| `number` | varchar(30) | numbering `recu`; or the cheque / transfer number typed by the user (unique per treasury) |
| `partner_id` | FK | required (not the counter customer, except POS receipts) |
| `kind` | enum `INVOICES, ACCOUNT_DEPOSIT` | "Règlement de factures / Dépôt sur compte tiers" (legacy also: single invoice / multiple invoices — both are `INVOICES` with one or several allocations) |
| `mode` | enum `CASH, CHEQUE, TRANSFER, DEPOSIT, MOBILE_MONEY, BILL` | |
| `date` | date | |
| `treasury_id` | FK | must allow sales (receipts) or purchases (payments), be active and, for a cash desk, OPEN |
| `amount` | amount > 0 | |
| `bank_fee` | amount | charged on the treasury; `bank_fee_vat` (amount) optional |
| `withholding` | amount | "retenue à la source" — reduces the partner balance like a payment, does not touch the treasury |
| `status` | enum `PORTFOLIO, REMITTED, CASHED, CANCELLED` | §12.4 |
| `issue_date`, `remit_date`, `due_date` | date | cheques and bills |
| `bill_type` | enum `ACCEPTED, PROMISSORY` null | effets de commerce |
| `discount_rate`, `interest` | | remise à l'escompte of bills |
| `cancel_reason` | text | |

### 11.2 `biz_allocation`

`settlement_id`, `document_id` (INVOICE or CREDIT_NOTE of the same partner and direction), `amount > 0`. Constraint: Σ allocations of a settlement ≤ settlement amount; Σ allocations on a document (non-cancelled settlements) + advance ≤ document TTC — enforced by a deferred trigger. The unallocated remainder is a **deposit on account**, usable later by allocating it (`POST /settlements/{id}/allocate/`).

### 11.3 `biz_operation_nature` — Configuration des opérations

`kind` enum `EXPENSE, INCOME`, `group` (e.g. DEPENSE, RECETTE, BUSOPE…), `label`, `account_code`, `default_amount`, `active`. Seeded with 15 natures (electricity, cleaning supplies, office supplies, studies, works and equipment, subcontracting, building rental, bonuses on packaging returns, bus operation groups…).

### 11.4 `biz_operation` — Opérations diverses

| Column | Type | Rule |
|---|---|---|
| `kind` | enum `EXPENSE, INCOME, TRANSFER, CUSTOMER, SUPPLIER` | |
| `number` | varchar(30) | numbering `depense` / `recette` / `transfert` / `regclt` / `regfss` |
| `date`, `branch_id` | | |
| `treasury_id` | FK | EXPENSE, INCOME, TRANSFER (source) |
| `counter_treasury_id` | FK null | TRANSFER (destination, ≠ source); CUSTOMER / SUPPLIER optional cash counterpart |
| `nature_id` | FK null | EXPENSE / INCOME |
| `partner_id` | FK null | CUSTOMER / SUPPLIER |
| `side` | enum `INCREASE, DECREASE` | CUSTOMER: debit increases the receivable / credit decreases it; SUPPLIER: credit increases the debt / debit decreases it |
| `label` | varchar(200) | required |
| `amount` | amount > 0 | |
| `vat_rate` | rate | 0 or 19.25 (amount entered TTC; VAT shown separately) |
| `currency`, `exchange_rate` | | |
| `detail` | text | |
| `status` | enum `DRAFT, VALIDATED, INVALIDATED` | only VALIDATED operations count in balances |
| `invalidate_reason` | text | |

### 11.5 `biz_pos_session`

`treasury_id` (cash desk), `date`, `opened_by`, `closed_by`, `closed_at`, `sales_count`, `sales_total`, `cash_total`, `credit_total`, `cash_count_id` FK null. One session per desk and day; created at the first sale; "Fermer la journée" closes it (no further sale on that desk and date).

---

## 12. State machines

### 12.1 Documents (same for SALE and PURCHASE)

| Kind | Statuses (first = initial) | Transitions | Side effects |
|---|---|---|---|
| REQUEST | `OPEN` (Non traitée) → `PROCESSED` (Traitée), `CANCELLED` (Annulée, reason) ; reopen from PROCESSED / CANCELLED | creating a quote from it sets PROCESSED | — |
| QUOTE | `DRAFT` (Non validé) → `VALIDATED` (Validé) ↔ invalidate; → `CANCELLED` | creating an order or invoice from it sets VALIDATED | refused when expired (`date + validity_days < today`) |
| ORDER | `NOT_DELIVERED` → `PARTIALLY_DELIVERED` → `DELIVERED`; `NOT_DELIVERED` → `CANCELLED` | driven by deliveries (`qty_delivered`) | sales: reserves stock while not fully delivered; cancel releases the reservation |
| DELIVERY | `NOT_DELIVERED` → `DELIVERED` (Valider la livraison) ↔ undo (reason); `NOT_DELIVERED` → `CANCELLED` | | DELIVERED: stock IN (purchase) / OUT FEFO (sale), packaging deposit moves, source order quantities; undo inserts reversal moves |
| RETURN | `NOT_RETURNED` → `RETURNED`; → `CANCELLED` | | RETURNED: sale = stock IN at article cost in location `R1`; purchase = stock OUT |
| INVOICE | `UNPAID` → `PARTIALLY_PAID` → `PAID` (computed from allocations + advance); `UNPAID` (no payment) → `CANCELLED` | status is never set by hand except cancel | direct invoice (no delivery in the chain) moves stock at creation; cancel reverses it |
| CREDIT_NOTE | `UNPAID` (Non réglé) → `PAID` (Réglé, refunded or offset); → `CANCELLED` | | decreases the partner balance from creation |
| CONTRACT | `ACTIVE` (En cours) ↔ `SUSPENDED` (reason, date); → `TERMINATED` (reason) | | events in `biz_contract_event` |
| TEMP_INVOICE | `TO_VALIDATE` (À valider) → `FINAL` (becomes an INVOICE with a real number) | | §13.12 |

Guards (all return 409 with the Appendix B message): lock, existing payments, stock availability, credit limit, quantities beyond the source document, quote expiry, already invoiced.

### 12.2 Partner, article, treasury

Partner: `ACTIVE` ↔ `DELETED` (bin). Article / packaging / warehouse / treasury: `active` flag. Cash desk: `OPEN` ↔ `CLOSED`. Promotion: computed from dates.

### 12.3 Operation

`DRAFT` → `VALIDATED` (guard: treasury balance stays ≥ `min_balance` for expenses and transfers; amount > 0) → `INVALIDATED` (reason). An invalidated operation can be duplicated into a new draft.

### 12.4 Settlement

`PORTFOLIO` (cheques and bills not yet remitted) → `REMITTED` (remise à l'encaissement / à l'escompte, `remit_date`) → `CASHED`; any → `CANCELLED` (reason). Cash, transfers, deposits and Mobile Money are created `CASHED`. Only CASHED settlements move the treasury balance; every non-cancelled settlement reduces the partner balance and counts in invoice "paid" (a cheque in portfolio pays the invoice; if it bounces, cancelling it re-opens the invoice).

---

## 13. Business rules and algorithms

### 13.1 Partners

- Code generated per numbering mode; uniqueness per role.
- New customer defaults: credit limit = `default_credit_limit`, payment term = `default_payment_days`, registered = true for LEGAL persons.
- Balance (customer) = Σ invoices TTC − advances − Σ credit notes TTC − Σ non-cancelled settlements (amount + withholding) ± validated CUSTOMER operations. Supplier: same with PURCHASE documents. Shown in lists ("Solde"), forms (live), statement (§14.2).
- Delete → bin if referenced; G-Booking customers (`source_module=BOOKING`) are read-only for identity fields (owned by G-Booking).

### 13.2 Articles and prices

Unit price proposed on a **sales** line, for quantity q at document date d:
1. start from `sale_price`;
2. the price range containing q applies: FIXED_PRICE replaces the unit price, PERCENT sets the line discount;
3. an ACTIVE promotion on the article at date d sets the line discount if higher;
4. the user may edit price and discount; `min_price` is a hard floor on sales lines (except credit notes), `max_price` a warning.

On **purchase** lines the proposed price is `purchase_price`, without range or promotion. Price ranges are re-evaluated when the quantity changes.

### 13.3 Document editing and the chain

- Lines copied from the source keep `source_line_id`. Conversions: REQUEST → QUOTE; QUOTE → ORDER or INVOICE; ORDER → DELIVERY (remaining quantities only) or INVOICE; DELIVERY → INVOICE or RETURN; RETURN → CREDIT_NOTE; INVOICE → CREDIT_NOTE.
- A delivery cannot exceed the ordered quantity still to deliver; a return cannot exceed the delivered quantity; an order or delivery can be invoiced only once (non-cancelled).
- Editable only in the first status, not locked, not exported, without allocation; an UNPAID invoice with no payment is editable (re-validates stock and credit).
- Header defaults come from the partner (précompte from `registered`, payment mode and term, delivery fields) and from settings (VAT).
- The full chain (ancestors and descendants) is returned by `GET /documents/{id}/chain/` and shown in the document view.

### 13.4 Amount computation (server is the reference — Appendix C)

```
line_total   = round(qty × unit_price × (1 − line_discount/100))
gross        = Σ line_total
discount     = discount_type = AMOUNT ? discount : round(gross × discount/100)
rebate       = round((gross − discount) × rebate_rate/100)
cash_disc    = round((gross − discount − rebate) × cash_discount_rate/100)
net_ht       = gross − discount − rebate − cash_disc
excise       = excise_rate ? round(net_ht × (1 − abatement/100) × excise_rate/100) : 0
vat          = round((net_ht + excise) × vat_rate/100)
precompte    = round(net_ht × precompte_rate/100)
total_ttc    = net_ht + excise + vat + precompte + transport_fee
rest         = max(0, total_ttc − advance − Σ allocations of non-cancelled settlements)
due_date     = date + payment_days
```
Rounding: half-up to the XAF at each step shown. Price requests carry no prices (VAT and précompte 0).

### 13.5 Stock engine

- **Entry** (purchase delivery, sales return, manual entry, transformation output, count surplus, opening): creates a lot (or adds to the matching lot, §9.2) and an IN move at the entry cost. Expiry proposed = date + shelf life for expiring articles.
- **Exit** (sales delivery, direct invoice, POS, purchase return, manual exit, transformation input, count shortage): consumes lots **FEFO** — earliest `expiry_date` first (nulls last), then oldest `deposit_date` — within the requested warehouse (any warehouse if none). One OUT move per lot touched; cost = lot cost; margin = (net unit price − cost) × qty for sales.
- **Availability**: `available = Σ qty_on_hand − Σ reserved` per article (and warehouse). Sales delivery, direct invoice and POS are refused when `available < qty` and negative stock is not allowed.
- **Reservation**: an open SALE ORDER reserves `qty − qty_delivered` of each stocked line; released by delivery or cancellation.
- **Packaging**: when a sales delivery has `packaging_mode = DEPOSIT`, the returnable packaging quantity leaves stock with origin `DEPOSIT`; a return of packaging (credit note reason PACKAGING) brings it back; a deposit older than `deposit_days` is listed for invoicing ("Emballages vendus").
- **Expired lots**: status EXPIRED; excluded from FEFO exits unless the user forces it (privilege); listed in the inventory with filter "Articles périmés".
- **Physical count**: snapshot, counted quantities, posting → COUNT moves; count number `INV-YYYYMMDD`.
- **Valuation**: Σ lot qty × lot cost (FIFO-by-lot valuation). Historical value at a date = replay of moves.

### 13.6 Invoice status synchronisation

After any allocation, settlement status change, advance change or credit note offset: `PAID` if paid ≥ TTC and TTC > 0; `PARTIALLY_PAID` if 0 < paid < TTC; else `UNPAID`. Cancelled documents are excluded everywhere.

### 13.7 Settlement allocation

- Open documents of the partner = invoices with `rest > 0`, sorted by date ascending (oldest first). When the settlement is started from an invoice ("Enregistrer un règlement"), that invoice is served first and the amount defaults to its rest.
- **Automatic split** ("Répartir automatiquement"): allocate `min(remaining, rest)` document by document until the amount is exhausted; any remainder is a deposit on account.
- Manual allocation per document, each ≤ its rest; Σ ≤ amount.
- A credit note can be refunded (PURCHASE settlement for a sales credit note, i.e. money out) or offset against invoices (`POST /credit-notes/{id}/offset/ {allocations}`), which creates a zero-cash settlement of mode `OFFSET`.
- Supplier payments check the treasury minimum balance.
- Receipt printed after creation (A5 / 80 mm).

### 13.8 Treasury balance

```
balance(t, at) = opening_balance
  + Σ CASHED sales settlements on t − Σ CASHED purchase settlements on t
  − Σ bank fees (+ fee VAT) on t
  ± invoice advances received / paid on t
  − validated EXPENSE on t + validated INCOME on t
  − TRANSFER out of t + TRANSFER into t
  ± validated CUSTOMER / SUPPLIER operations with t as counterpart
```
Outflows (supplier payment, expense, transfer, refund) are refused when `balance − amount < min_balance`. A CLOSED cash desk accepts no movement.

### 13.9 Credit limit

On creation or edition of a SALE ORDER or INVOICE (and POS credit / partial sale): if the customer has a limit > 0 and `balance + new TTC (− previous TTC when editing, − advance) > limit` and `allow_over_limit` is false → 409 `CREDIT_LIMIT`. With the privilege *Dépasser le seuil d'endettement* the user may force it (audited).

### 13.10 Negative stock

If `allow_negative_stock` is false, any exit that would make an article's on-hand quantity negative is refused (`STOCK_INSUFFICIENT`, listing article, available and requested). If true, the exit consumes existing lots then takes the remaining quantity from the most recent lot (negative) at the article purchase price, regularised by the next entry.

### 13.11 Point of sale

1. Requires an OPEN cash desk allowing sales and a user in its managers.
2. Cart lines use §13.2 pricing; tiles show stock; an out-of-stock article is disabled unless negative stock is allowed.
3. Payment type: **Cash** (amount received ≥ total, change = received − total), **Partial** (advance 0 < a < total, identified customer, credit limit), **Credit** (identified customer, credit limit).
4. Delivery yes / no; transport fee added to TTC.
5. Validation (one transaction): SALE INVOICE (`source = POS`, précompte 0, `stock_moved = true`, payment days = 0 for cash, customer term for credit) + POS stock exits + CASHED settlement on the desk for the cash part + session counters; returns the 80 mm ticket.
6. Shortcuts (legacy): Alt+V validate, Alt+N new sale, Alt+L sales list, Alt+P reprint last ticket, Alt+M payment mode.
7. Day closing: totals (sales, cash, credit), invitation to count the desk and transfer the takings (§11.5).

### 13.12 Subscriptions

- Contract lines must use recurring articles. Periods start at `reference_date` and follow `periodicity`.
- **Generation** (daily job + "Générer" button): for each ACTIVE contract and each period whose start ≤ next month's start and that has no non-cancelled invoice yet, create a TEMP_INVOICE copied from the contract lines, `period_start/period_end`, date = start (prepaid) or end (postpaid) + offset, payment term 15 days by default. Suspended periods (from `biz_contract_event`) are skipped; first and last periods pro rata when the article has `prorata` (days in period / days in full period).
- **Validation** ("Rendre définitive", single or bulk): TEMP_INVOICE → INVOICE with a number from `facture`, status UNPAID; from then on it behaves as any invoice.
- Suspend / resume / terminate require a reason; terminating stops generation after the current period.

### 13.13 Miscellaneous operations

- Natures are filtered by kind (expense / income); a nature's account and default amount are proposed.
- Transfer: source ≠ destination; both active; a cash desk must be OPEN.
- Customer / supplier operations change the partner balance in the chosen direction; optional cash counterpart.
- Validation checks the minimum balance; invalidation requires a reason and restores balances.

### 13.14 Archiving

Documents dated on or before the archive date of their kind get `archived = true` (nightly job). Archived documents are hidden from default lists (`?archived=true` to see them), read-only, still counted in balances and statistics.

### 13.15 Locking and attachments

"Verrouiller" (privilege) sets `locked`: no edit, no delete, no cancel; "Déverrouiller" requires a specific privilege and is audited. Attachments: any document, settlement or operation; 10 MB; PDF / JPG / PNG.

---

## 14. Reports and dashboard

All reports accept `from`, `to`, `branch` and return JSON for the screen plus `format=csv|xlsx|pdf`. Amounts in XAF; cancelled documents excluded.

### 14.1 Dashboard (`GET /dashboard/?year=`)

| Block | Computation |
|---|---|
| Revenue excl. VAT | Σ net HT of SALE invoices of the year − Σ SALE credit notes; monthly series vs previous year |
| Customer receivables / supplier debts | Σ positive partner balances; overdue part = Σ rest of invoices past due date |
| Treasury | Σ balances of banks + Mobile Money; cash desks |
| Stock value | Σ lots qty × cost; number of lots |
| Articles under threshold | stocked articles with on-hand ≤ `alert_qty`; out of stock = ≤ 0 |
| Ageing (customers and suppliers) | rest of open invoices by invoice age 0–30, 31–60, 61–90, 91+; overdue = past due date |
| Taxes | VAT, précompte, excise on sales vs purchases; VAT to remit = collected − deductible |
| Discounts granted | line + global discounts, off-invoice credit notes (ristournes), cash discounts, rebates |
| Overdue invoices | oldest first, with "Encaisser" |

### 14.2 Statistics

| Screen | Variants | Content |
|---|---|---|
| Partenaires | customer / supplier / sales rep; one partner or all | one partner: statement (date, piece, label, debit, credit, running balance, opening balance before `from`); all: balance (opening, debit, credit, closing); sales reps: customers, invoices, revenue, collected, receivable |
| Trésorerie | one treasury | statement: opening, inflows, outflows, running balance |
| Articles | list / price sheet / packaging | list with stock and stock value; price sheet: purchase, sale, min, max, margin, mark-up rate, price ranges; packaging: stock, on deposit, price |
| Stock | valued inventory / movement history; warehouse | inventory: warehouse, article, qty, average cost, value, threshold, state; history: date, article, origin, document, in, out, price, final stock, margin |
| Achats / Ventes | state by partner / invoice list / analysis by article; all, paid, unpaid | by partner: invoices, HT, VAT, TTC, rest; list: HT, VAT, précompte, TTC, paid, rest, status; analysis: qty, revenue HT (global discounts prorated), cost, margin, margin rate |
| Règlements | customers / suppliers; mode | list + totals by mode and status (cashed, in portfolio, withheld) |
| Opérations diverses | kind | list + totals by nature / counterpart |

---

## 15. REST API and integrations

### 15.1 Conventions

Base `/api/biz/`. Pagination `{count, next, previous, results}`, filters `?search=&status=&branch=&ordering=&page=&archived=`, errors `{code, message, fields}` (Appendix B), `Idempotency-Key` on POST, `version` on PATCH, bulk `POST /{collection}/bulk/{action}/ {ids, note?}` → `{done, skipped:[{id, reason}]}`, history `GET /{collection}/{id}/history/`, attachments `POST|DELETE /{collection}/{id}/attachments/`.

### 15.2 Endpoints

```
GET|PUT  /settings/                      GET|PUT /numbering/   GET /numbering/{key}/next/   # preview
CRUD     /customers/   /suppliers/       POST /{…}/{id}/trash/ /restore/   PUT /{…}/{id}/managers/ {users}
GET      /customers/{id}/balance/        GET /customers/{id}/open-documents/
CRUD     /sales-reps/
CRUD     /treasuries/?kind=bank|mobile_money|cash   POST /treasuries/{id}/open/ /close/
POST     /treasuries/{id}/cash-counts/   GET /treasuries/{id}/balance/?at=
CRUD     /families/  /units/  /promotions/  /packaging/
CRUD     /articles/?kind=&family=&alert=   PUT /articles/{id}/price-ranges/ [{min_qty,max_qty,kind,rate,price}]
GET      /articles/{id}/price/?qty=&direction=&date=    # §13.2 result {unit_price, line_discount, promotion}
GET      /articles/autocomplete/?q=&direction=&contract=
CRUD     /warehouses/
GET      /stock/lots/?article=&warehouse=&status=   POST /stock/entries/   /stock/exits/   /stock/transformations/
CRUD     /stock/counts/   POST /stock/counts/{id}/post/
GET      /stock/moves/?article=&origin=&from=&to=&warehouse=
CRUD     /documents/?direction=&kind=&status=&partner=&from=&to=&contract=&source=
POST     /documents/{id}/convert/ {kind}            # returns a pre-filled draft (no write) or creates with ?commit=true
POST     /documents/{id}/{validate|invalidate|treat|reopen|deliver|undeliver|return|cancel|lock|unlock|finalize}/ {reason?}
POST     /documents/{id}/suspend/ /resume/ /terminate/ {reason, date}     # contracts
POST     /contracts/generate-invoices/ {until?, contracts?}  → {created:[…]}
GET      /documents/{id}/chain/      GET /documents/{id}/print/?format=pdf|ticket
POST     /documents/quote-totals/    # stateless computation for the editor (lines + header → totals)
CRUD     /settlements/?direction=&partner=&mode=&status=   POST /settlements/{id}/{remit|cash|cancel}/   POST /settlements/{id}/allocate/
POST     /settlements/auto-split/ {partner, amount, focus_document?} → proposed allocations
POST     /credit-notes/{id}/offset/ {allocations}
CRUD     /operations/?kind=   POST /operations/{id}/validate/ /invalidate/ {reason}
CRUD     /operation-natures/
POST     /pos/sales/                 GET /pos/sessions/?treasury=&date=   POST /pos/sessions/{id}/close/
GET      /dashboard/?year=
GET      /reports/{partenaires|tresorerie|articles|stock|achats|ventes|reglements|od}/?…&format=
GET      /accounting/export/?from=&to=&kind=      # consumed by G-Accounting
POST     /imports/booking/ {from, to}             # G-Booking revenue → sales invoices
```

**Create a sales invoice**
```json
POST /api/biz/documents/
{ "direction": "SALE", "kind": "INVOICE", "branch": "BTA", "partner": "CLT-178101", "date": "2026-11-28",
  "source": "BL044/2026", "discount_type": "PERCENT", "discount": 0, "vat_rate": 19.25, "precompte_rate": 1,
  "payment_mode": "TRANSFER", "payment_days": 30,
  "lines": [ {"article": "FH-YUT", "qty": 2, "unit_price": 14500, "line_discount": 0},
             {"article": "LOC-70", "qty": 1, "unit_price": 350000, "line_discount": 0} ] }
→ 201 { "id": 51234, "number": "INV-205", "status": "UNPAID", "net_ht": 379000, "vat_amount": 72958,
        "precompte_amount": 3790, "total_ttc": 455748, "due_date": "2026-12-28" }
```
**Credit limit exceeded**
```json
409 { "code": "CREDIT_LIMIT", "message": "Seuil d'endettement dépassé : encours 4 750 000 + 455 748 > 5 000 000 XAF." }
```
**Receipt with automatic split**
```json
POST /api/biz/settlements/
{ "direction": "SALE", "partner": "CLT-178101", "kind": "INVOICES", "mode": "TRANSFER", "date": "2026-11-28",
  "treasury": "AFRILAND", "amount": 1500000, "auto_split": true }
→ 201 { "number": "00196/2026", "status": "CASHED",
        "allocations": [ {"document": "INV-097", "amount": 270563}, {"document": "INV-192", "amount": 949975} ],
        "deposit": 279462 }
```

### 15.3 Accounting export (`GET /accounting/export/?from=&to=&kind=`)

Returns proposed entries `{date, journal_hint, branch, label, source_ref, lines:[{account, label, debit, credit}]}` (contract in ACCOUNTING spec §2.3). `source_ref` = `BIZ:{table}:{id}:{version}` ensures idempotency.

| kind | Source | Entry |
|---|---|---|
| `sales` | SALE invoices | D partner 411x (TTC) / C sales account per article (net HT, global discounts prorated), C 4431 VAT collected, C excise account, C 4478 précompte collected, C transport income |
| `sales_credit_notes` | SALE credit notes | reverse of the above |
| `purchases` | PURCHASE invoices / credit notes | D purchase account per article, D 4452 VAT deductible, C 401x TTC |
| `stock` | stock moves (period) | variation of stock 603x / 3xxx by article accounts |
| `settlements` | CASHED settlements | D treasury 52x / 57x / C partner (receipts), reverse for payments; fees D 631 / C treasury; withholding D 4471 / C partner; cheques in portfolio via 513 |
| `misc` | validated operations | expense: D nature account / C treasury; income: reverse; transfer: through 585 (virements internes); partner operations: D/C partner / C/D counterpart or 471 |

Exported documents get `exported_at`; G-Accounting may call `/accounting/export/ack/ {source_refs}`.

### 15.4 G-Booking import

Ticket, baggage and parcel revenue (legacy invoices like `BTA27646/26`) are imported as SALE invoices with articles RESART / BAGART / COLART, one per agency and day (or per customer for corporate accounts), already PAID by a CASHED settlement on the booking cash desk. Idempotent on `source_ref = BOOKING:{agency}:{date}:{kind}`. Customers created by booking are synchronised (`source_module=BOOKING`).

---

## 16. Authorisation and audit

Module `BUSINESS` in the privilege catalogue (Administration §6.3):

| Function | Privileges |
|---|---|
| Tableau de bord | Consulter |
| Paramétrage | Consulter, Modifier (fiscalité, crédit et stock, numérotation, archivage) |
| Clients / Fournisseurs | Consulter, Créer, Modifier, Supprimer (corbeille), Restaurer, Gestionnaires, Tous les partenaires, Modifier le seuil d'endettement |
| Commerciaux | Consulter, Créer, Modifier, Supprimer |
| Banques / Caisses | Consulter, Créer, Modifier, Supprimer, Ouvrir / Fermer, Billetage, Relevé |
| Familles, Unités, Promotions, Emballages | Consulter, Créer, Modifier, Supprimer |
| Articles | Consulter, Créer, Modifier, Supprimer, Gamme de prix, Voir les prix d'achat, Vendre sous le prix minimal |
| Magasins | Consulter, Créer, Modifier, Supprimer |
| Inventaire | Consulter, Entrée, Sortie, Transformation, Inventaire physique, Sortir un lot périmé |
| Each document kind × direction | Consulter, Créer, Modifier, Supprimer, Annuler, Transformer, Imprimer, Pièces jointes (+ Valider la livraison, Retourner, Verrouiller, Déverrouiller, Dépasser le seuil d'endettement where relevant) |
| Abonnements | Contrats (CRUD, Suspendre, Reprendre, Terminer), Générer, Rendre définitive |
| Point de vente | Vendre, Vente à crédit, Rééditer un ticket, Fermer la journée |
| Opérations diverses | per kind: Consulter, Créer, Modifier, Valider, Invalider; Configuration |
| Règlements | Consulter, Encaisser / Payer, Remettre, Annuler, Imprimer |
| Statistiques | one privilege per report + Exporter |

Data scope: branch (Administration) + partner managers (§6.1) + treasury managers (cashiers) + warehouse managers. Every create / update / status change / cancel / lock / unlock / stock move / settlement writes `audit_event` with before/after JSON; detail sheets show this history ("Historique").

---

## 17. Jobs, non-functional requirements, seed, migration, tests, open points

### 17.1 Jobs (Celery beat)

| Job | Schedule | Action |
|---|---|---|
| `generate_subscription_invoices` | daily 01:00 | §13.12 |
| `archive_documents` | daily 02:00 | §13.14 |
| `stock_alerts` | daily 06:30 | notify managers of articles under threshold, lots expiring in 30 days, deposits past `deposit_days` |
| `overdue_reminders` | weekly Monday 07:00 | list of overdue invoices per sales rep |
| `refresh_views` | every 5 min | `biz_mv_sales_month`, `biz_mv_stock_value`, partner balances |
| `booking_import` | daily 03:00 | §15.4 |
| `exports` | on demand | CSV / XLSX / PDF > 5 000 rows |

### 17.2 Performance

Customer picker and lists must stay < 300 ms with 130 000 customers (trigram index on `name`, `code`, `phone`); document list < 400 ms on 50 000 invoices; POS validation < 500 ms end-to-end; dashboard < 1 s (materialized views).

### 17.3 Concurrency

Stock exits lock the article's lots (`FOR UPDATE` ordered by FEFO); settlement allocation locks the documents; numbering locks the sequence row. Two cashiers selling the last unit: the second gets `STOCK_INSUFFICIENT`.

### 17.4 Seed

Settings with Cameroon rates; numbering defaults (§5.2); families PIECES, LUB, PNEU, LOC, SERV, RECBUS, REPAIR; units; counter customer `CPT`; system articles RESART / BAGART / COLART; operation natures (15); warehouses per branch.

### 17.5 Migration from G-Business V 2.0.5

| Legacy | Target | Notes |
|---|---|---|
| Paramétrage (localisation par défaut, Config Génération per object, archivage) | `biz_settings`, `biz_numbering` | last numbers carried over (expenses 2090, income 43, transfers 541…) |
| Clients (~127 000, CLT-…), Fournisseurs (incl. MOMO, OM, BLUEBIRD), Commerciaux | `biz_partner`, `biz_sales_rep` | deduplicate travellers by phone; legacy "Créance / Dette" → opening balance documents |
| Banques, Caisses (billetage, statut) | `biz_treasury`, `biz_cash_count` | opening balances at go-live date |
| Familles, Unités, Promotions, Articles (+ gamme de prix), Emballages | catalogue tables | accounts mapped to the SYSCOHADA plan |
| Magasins, Inventaire (stock réel / réservé, emplacements, dates de péremption) | `biz_warehouse`, `biz_stock_lot` + OPENING moves | one opening move per lot |
| Achats / Ventes (demandes, devis, commandes, livraisons, retours, factures DOIT, avoirs) | `biz_document*` | open documents migrated with lines; closed ones of the last 2 years for history, older archived |
| Abonnements (contrats, factures temporaires, définitives) | CONTRACT, TEMP_INVOICE, INVOICE | |
| Règlements (dépôt compte tiers, facture unique, multiples; effets) | `biz_settlement`, `biz_allocation` | |
| Opérations diverses + Configuration | `biz_operation`, `biz_operation_nature` | |
| Factures importées de G-Booking (BTA27646/26…) | SALE invoices with RESART/BAGART/COLART | `source_ref` kept for idempotency |

### 17.6 Tests

- Unit: Appendix C examples to the XAF; price resolution (ranges, promotions, min price); FEFO selection; reservation; ageing buckets; numbering formats (`%n/%Y`, `%a`), yearly reset; contract periods (prepaid / postpaid, suspension, prorata).
- Integration: full sales chain quote → order → partial delivery → delivery → invoice → receipt (auto split) → return → credit note → refund; stock and balances at each step; credit limit; negative stock; lock; cancel with payment refused; POS cash / partial / credit; cash desk closed; transfer below minimum balance; settlement cancel re-opens invoices; accounting export idempotency.
- Property: Σ stock moves = Σ lots on hand; Σ allocations ≤ TTC; partner balance = statement closing balance; treasury balance = statement closing balance.

### 17.7 Open points

1. Whether customers and suppliers that are the same company share a balance (compensation) or stay separate as in legacy.
2. Précompte base (HT vs HT + excise) and liability per partner category — to confirm with the tax adviser.
3. Excise duty article list and abatement choice (10 % / 15 %) per product.
4. Purchase price update policy (last price, weighted average) for the price sheet.
5. Credit-limit override: privilege only, or second approval.
6. Bills of exchange: discounting (escompte) accounting and bank remittance slips.
7. Mobile Money reconciliation (MTN / Orange statements) — next iteration.
8. Electronic invoicing requirements of the tax administration, if they become mandatory.

---

## Appendix A — Screen → API → Tables matrix

| Menu | Screen (prototype file) | Endpoints | Tables |
|---|---|---|---|
| Tableau de bord | Tableau de bord (`pilotage-commercial`) | `/dashboard/` | documents, allocations, lots, treasuries |
| Paramétrage | Paramétrage (`parametres-commerciaux`) | `/settings/`, `/numbering/` | `biz_settings`, `biz_numbering` |
| Partenaires | Clients (`fiches-clients`) | `/customers/` + trash / restore / managers / balance | `biz_partner`, `biz_partner_manager` |
| | Fournisseurs (`fiches-fournisseurs`) | `/suppliers/` | idem |
| | Commerciaux (`force-de-vente`) | `/sales-reps/` | `biz_sales_rep` |
| Trésorerie | Banques (`banques-et-mobile-money`) | `/treasuries/?kind=bank,mobile_money` | `biz_treasury` |
| | Caisses (`caisses`) | `/treasuries/?kind=cash`, open / close, cash-counts | `biz_treasury`, `biz_cash_count` |
| Articles | Familles, Unités, Promotions et soldes, Articles, Emballages | `/families/`, `/units/`, `/promotions/`, `/articles/` + price-ranges, `/packaging/` | catalogue tables |
| Gestion du stock | Magasins (`magasins`) | `/warehouses/` | `biz_warehouse` |
| | Inventaire (`inventaire-de-stock`) | `/stock/lots/`, entries, exits, transformations, counts | `biz_stock_lot`, `biz_stock_move`, `biz_stock_count*`, `biz_transformation` |
| | Livraisons et retours (`entrees-et-sorties`) | `/stock/moves/?origin=DELIVERY,RETURN,POS,DIRECT_INVOICE` | `biz_stock_move` |
| | Historique (`historique-des-mouvements`) | `/stock/moves/` | `biz_stock_move` |
| Achats | Demandes de prix, Devis, Commandes, Livraisons, Retours, Factures, Avoirs (`…-fournisseurs`) | `/documents/?direction=PURCHASE&kind=…` + transitions, convert, chain, print | `biz_document*` |
| Ventes | same seven screens (`…-clients`) | `/documents/?direction=SALE&kind=…` | `biz_document*` |
| Abonnements | Contrats, Factures temporaires, Factures définitives | `/documents/?kind=CONTRACT|TEMP_INVOICE|INVOICE&contract=`, suspend / resume / terminate, generate-invoices, finalize | `biz_document*`, `biz_contract_event` |
| Point de vente | Point de vente (`vente-au-comptoir`) | `/pos/sales/`, `/pos/sessions/`, `/articles/autocomplete/` | documents, settlements, moves, `biz_pos_session` |
| Opérations diverses | Dépenses, Recettes, Transferts, Opérations clients, Opérations fournisseurs, Configuration | `/operations/?kind=…`, `/operation-natures/` | `biz_operation`, `biz_operation_nature` |
| Règlements | Règlements clients, Règlements fournisseurs | `/settlements/?direction=…`, auto-split, remit / cash / cancel, print | `biz_settlement`, `biz_allocation` |
| Statistiques | Partenaires, Trésorerie, Articles, Stock, Achats, Ventes, Règlements, Opérations diverses | `/reports/{…}/` | views |

---

## Appendix B — Validation and error messages

| Code | HTTP | Message (UI) |
|---|---|---|
| `REQUIRED` | 400 | Ce champ est requis |
| `CODE_EXISTS` | 400 | Ce code existe déjà |
| `REF_EXISTS` | 400 | Cette référence existe déjà |
| `NUMBER_EXISTS` | 400 | Ce numéro est déjà utilisé |
| `PRICE_MIN_GT_SALE` | 400 | Le prix minimal dépasse le prix de vente |
| `PRICE_MAX_LT_SALE` | 400 | Le prix maximal est inférieur au prix de vente |
| `PROMO_RATE` | 400 | Entre 0 et 90 % |
| `DATE_ORDER` | 400 | La fin précède le début |
| `RANGE_INVALID` | 400 | Tranche {n} : min ≤ max requis. |
| `RANGE_OVERLAP` | 400 | Les tranches se chevauchent. |
| `DOC_PARTNER` | 400 | Choisissez le client. / Choisissez le fournisseur. |
| `DOC_NO_LINES` | 400 | Ajoutez au moins un article. |
| `LINE_UNKNOWN_ITEM` | 400 | Article inconnu |
| `LINE_QTY` | 400 | Quantité invalide |
| `LINE_PRICE` | 400 | Prix invalide |
| `LINE_UNDER_MIN` | 400 | Prix < minimum {min} |
| `LINE_NOT_RECURRING` | 400 | Article non récurrent |
| `CONTRACT_DATES` | 400 | La fin du contrat doit suivre le début. |
| `ADVANCE_TOO_HIGH` | 400 | L'avance dépasse le montant de la facture. |
| `ADVANCE_TREASURY` | 400 | Choisissez la trésorerie qui reçoit l'avance. |
| `CREDIT_LIMIT` | 409 | Seuil d'endettement dépassé : encours {balance} + {amount} > {limit} XAF. |
| `STOCK_INSUFFICIENT` | 409 | Stock insuffisant : {article} ({available} disponible(s), {requested} demandé(s)). |
| `STOCK_NEGATIVE` | 409 | Stock insuffisant dans {warehouse} : {available} disponible(s). |
| `DELIVERY_EXCEEDS_ORDER` | 409 | {article} : {qty} > reste à livrer {rest}. |
| `RETURN_EXCEEDS_DELIVERY` | 409 | {article} : quantité retournée supérieure à la quantité livrée. |
| `QUOTE_EXPIRED` | 409 | Ce devis était valable jusqu'au {date}. Dupliquez-le pour établir une nouvelle offre. |
| `ALREADY_INVOICED` | 409 | Une facture existe déjà pour {number}. |
| `ORDER_DELIVERED` | 409 | Commande entièrement livrée |
| `RETURN_NEEDS_DELIVERY` | 409 | Seule une livraison validée peut faire l'objet d'un retour |
| `INVOICE_HAS_PAYMENTS` | 409 | Cette facture a déjà reçu des règlements : établissez un avoir. |
| `DOC_LOCKED` | 409 | La facture est verrouillée. |
| `DOC_NOT_EDITABLE` | 409 | Document {status} : non modifiable |
| `TRANSFORM_SAME` | 400 | Choisissez un article produit différent et une quantité produite. |
| `PAY_AMOUNT` | 400 | Saisissez un montant positif. |
| `PAY_TREASURY` | 400 | Choisissez la trésorerie. |
| `ALLOC_EXCEEDS_REST` | 409 | L'affectation sur {number} dépasse le reste dû. |
| `ALLOC_EXCEEDS_AMOUNT` | 409 | Le total affecté dépasse le montant du règlement. |
| `TREASURY_MIN_BALANCE` | 409 | Solde insuffisant sur {treasury} : {balance} XAF disponibles (solde minimal {min}). |
| `TREASURY_SAME` | 400 | Choisissez une trésorerie différente |
| `CASH_DESK_CLOSED` | 409 | La caisse {code} est fermée. |
| `POS_EMPTY` | 400 | Le panier est vide. |
| `POS_RECEIVED_LOW` | 400 | Le montant perçu est inférieur au total. |
| `POS_PARTIAL` | 400 | Saisissez une avance inférieure au total. |
| `POS_NEEDS_CUSTOMER` | 400 | Une vente à crédit ou partielle exige un client identifié. |
| `PAYMENT_CANCELLED` | 409 | Règlement annulé : non modifiable |
| `NOTHING_TO_GENERATE` | 200 | Toutes les périodes échues des contrats en cours ont déjà leur facture. |
| `OP_AMOUNT` | 400 | Le montant doit être positif. |
| `VERSION_CONFLICT` | 409 | Cet enregistrement a été modifié par un autre utilisateur. Rechargez. |

---

## Appendix C — Tax computation reference

Example: customer registered (précompte 1 %), 2 × FH-YUT at 14 500 + 1 × LOC-70 at 350 000, no discount, VAT 19.25 %.

| Step | Amount |
|---|---|
| Gross HT | 29 000 + 350 000 = 379 000 |
| Global discount / rebate / cash discount | 0 |
| Net HT | 379 000 |
| Excise (not liable) | 0 |
| VAT 19.25 % × 379 000 | 72 958 |
| Précompte 1 % × 379 000 | 3 790 |
| **Total TTC** | **455 748** |

With a 5 % global discount, 2 % rebate, 1 % cash discount, excise 25 % with 10 % abatement and transport 10 000 on a gross of 1 000 000:
discount 50 000 → 950 000; rebate 19 000 → 931 000; cash discount 9 310 → net HT 921 690; excise = 921 690 × 0.90 × 25 % = 207 380; VAT = (921 690 + 207 380) × 19.25 % = 217 346; précompte 5 % (non-registered) = 46 085; TTC = 921 690 + 207 380 + 217 346 + 46 085 + 10 000 = **1 402 501**.

---

## Appendix D — Legacy features not carried over

| Legacy | Decision |
|---|---|
| "Mode Expert" switch in the shared header | Not carried over in this module: advanced actions are available in each row's ••• menu according to privileges. |
| Any alternative or duplicate presentation of commercial records | Not carried over: there is one set of documents, balances and statistics, computed from the same records. |
| Separate "Archives" screens per document | Replaced by the `archived` flag and a list filter (§13.14). |
