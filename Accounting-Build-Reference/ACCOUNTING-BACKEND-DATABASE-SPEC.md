# Brainstore G-Accounting — Backend & Database Specification

**Module:** G-Accounting — general ledger under SYSCOHADA révisé (BrainStore Post Modern ERP, legacy V 1.0.6)
**Front-end it serves:** `Accounting-Build-Reference/index.html` (14 screens, 4 menus)
**Target stack:** Django 5 (server-rendered templates or Next.js front) · Django REST Framework · PostgreSQL 16 · Celery + Redis · S3-compatible storage · django-fsm · WeasyPrint · openpyxl
**Version:** 1.0 — 27 Nov 2026
**Companion documents:** `ADMIN-BACKEND-DATABASE-SPEC.md` (authoritative for `core_` / `iam_` / `audit_` tables: company, branches, users, privileges, number sequences, attachments, audit), `BACKEND-DATABASE-SPEC.md` (G-HR & Payroll) and `TRANSPORT-BACKEND-DATABASE-SPEC.md` (G-Booking), whose accounting export contracts feed §11.
**Status:** Proposal, to be validated with the chief accountant and the statutory auditor (see §16.5)

---

## Table of contents

1. [Scope and principles](#1-scope-and-principles)
2. [Architecture](#2-architecture)
3. [Global conventions](#3-global-conventions)
4. [Data model overview](#4-data-model-overview)
5. [Tables — Settings and fiscal years](#5-tables--settings-and-fiscal-years)
6. [Tables — Chart of accounts](#6-tables--chart-of-accounts)
7. [Tables — Journals and entry templates](#7-tables--journals-and-entry-templates)
8. [Tables — Journal entries](#8-tables--journal-entries)
9. [Tables — Import batches (transactions)](#9-tables--import-batches-transactions)
10. [State machines](#10-state-machines)
11. [Business rules and algorithms](#11-business-rules-and-algorithms)
12. [Financial statements](#12-financial-statements)
13. [REST API](#13-rest-api)
14. [Authorisation and audit](#14-authorisation-and-audit)
15. [Background jobs, integrations, non-functional requirements](#15-background-jobs-integrations-non-functional-requirements)
16. [Seed data, migration, tests, open points](#16-seed-data-migration-tests-open-points)
17. [Appendix A — Screen → API → Tables matrix](#appendix-a--screen--api--tables-matrix)
18. [Appendix B — Validation and error messages](#appendix-b--validation-and-error-messages)
19. [Appendix C — SYSCOHADA statement mapping](#appendix-c--syscohada-statement-mapping)
20. [Appendix D — Legacy features not carried over](#appendix-d--legacy-features-not-carried-over)

---

## 1. Scope and principles

### 1.1 What the backend must support

Every behaviour visible in the prototype must exist server-side:

- **Settings:** current fiscal year, currency, numbering of operations and import batches, posting rules (final accounts only, mandatory balance, out-of-year dates, editing validated entries, auto-validation of imports, mandatory attachment), closing accounts and journals, treasury alert threshold.
- **Fiscal years:** creation (6–24 months, no overlap), current year, guided closing (checks, result determination entry, next year creation, opening entries "à-nouveaux"), controlled reopening, cancellation of an empty year.
- **Chart of accounts:** hierarchical SYSCOHADA plan (class → principal → divisional → sub-accounts), only *final* accounts are postable, series creation (prefix + count + start), lock / unlock, opening balances for take-over, cumulative balances per node, account statement.
- **Journals:** code, posting mode (manual / automatic), allowed counter-accounts, own piece numbering, managers, open / closed.
- **Entry templates:** lines with side (debit, credit, balancing debit, balancing credit), required flag, allowed accounts, default amount; free or controlled edit mode; managers.
- **Journal entries:** header + lines editor with live balance, account autocomplete, balancing, keyboard shortcuts, draft / validated lifecycle, bulk validate, invalidate with reason, reversal, attachments, preview and print.
- **Import batches ("Transactions"):** idempotent imports from G-Booking (tickets, parcels, expenses), G-HR & Payroll (payroll, payments) and G-Business (purchases, sales, stock variations, customer / supplier settlements, miscellaneous), with preview, batch validate / invalidate.
- **Statements:** account statement, journal (or general journal), general ledger, six-column trial balance with levels, SYSCOHADA balance sheet and income statement (with intermediate balances), exports CSV / XLSX / PDF.
- **Dashboard:** revenue, provisional result, cash, entries validated / to validate, usable accounts, monthly income vs expenses, cash per account, expenses by nature, alerts.

### 1.2 Principles

1. **One set of books.** Every entry is a real accounting record. There is no "fictitious", "real" or "double" mode on entries and no restated copy of the books (Appendix D). Statements read the same validated entries the auditor reads.
2. **Double entry enforced by the database.** A validated entry is balanced (Σ debit = Σ credit) — checked by a deferred constraint trigger (§8.3), not only by the API.
3. **Immutability after validation.** Validated entries are never updated or deleted. Corrections are made by invalidation (back to draft, only while the year is open, audited) or by reversal (new entry). Closed years are read-only.
4. **Gap-free journal numbering** is assigned at validation (piece number), so drafts never leave holes.
5. **Integer amounts in XAF** (`numeric(18,0)`), no floating point anywhere.
6. **Statements are computed, not stored**, from validated lines, with materialized views for speed (§15.4); a closed year's statements are frozen as PDF + JSON snapshots.

---

## 2. Architecture

### 2.1 Django apps

| App | Responsibility | Tables |
|---|---|---|
| `acc_conf` | Settings, fiscal years | `acc_settings`, `acc_settings_history`, `acc_fiscal_year` |
| `acc_coa` | Chart of accounts | `acc_account` |
| `acc_journal` | Journals, templates | `acc_journal`, `acc_journal_manager`, `acc_template`, `acc_template_line`, `acc_template_manager` |
| `acc_entry` | Entries and lines, attachments | `acc_entry`, `acc_entry_line`, `acc_entry_attachment` |
| `acc_import` | Import batches and source adapters | `acc_import_batch`, `acc_import_source` |
| `acc_reports` | Statements, dashboard, exports | views `acc_mv_account_month`, `acc_v_line` |

### 2.2 Runtime

- Django views (templates + HTMX) or a Next.js front consuming DRF; JWT / session auth from Administration.
- Celery: imports, statement exports, year closing (long transaction run in a worker with progress), materialized view refresh.
- PostgreSQL: `SERIALIZABLE` transactions for validation, closing and numbering; advisory lock per company + fiscal year for closing.
- Storage: attachments on S3 (`acc/{company}/{year}/{entry}/…`), 10 MB, PDF / JPG / PNG, antivirus scan (ClamAV) before availability.

### 2.3 Contracts with other modules

| Producer | Endpoint consumed | Content |
|---|---|---|
| G-Booking | `GET /api/bus/accounting/export/?from=&to=&kind=` | daily / monthly sales per branch (cash, Mobile Money), parcel sales HT + VAT, road fees, refunds, cash gaps, transfers — each line with `source_ref` |
| G-HR & Payroll | `GET /api/hr/accounting/export/?period=&kind=salaries|payments` | payroll journal (gross, employer charges, net, CNPS, IRPP…) per period; payments |
| G-Business | `GET /api/biz/accounting/export/?from=&to=&kind=` | purchases, sales, stock variations, settlements, miscellaneous |

Each producer returns proposed entries `{date, journal_hint, branch, label, source_ref, lines:[{account, label, debit, credit}]}`; G-Accounting maps, validates and stores them (§11.9). Producers never write into accounting tables.

---

## 3. Global conventions

### 3.1 Common columns

`id bigint identity`, `company_id` FK `core_company`, `created_at`, `updated_at`, `created_by_id`, `updated_by_id`, `version integer` (optimistic lock, 409 on mismatch).

### 3.2 Types

| Concept | SQL type | Notes |
|---|---|---|
| Amount | `numeric(18,0)` | XAF, ≥ 0 on lines |
| Account number | `varchar(12)` | digits only, `^[1-9][0-9]{0,11}$` |
| Codes | `varchar(10)` upper-case | journals, templates |
| Dates | `date` | entry date; timestamps `timestamptz` (UTC), shown in `Africa/Douala` |
| Enums | `varchar(20)` + CHECK | values listed per table |

### 3.3 Deletion policy

| Entity | Rule |
|---|---|
| Account | Delete only if no line references it and it has no children; otherwise lock (`status=CLOSED`). |
| Journal | Delete only if no entry; otherwise close. |
| Template | Deactivate; delete if never used. |
| Entry | Delete only in DRAFT. VALIDATED: invalidate or reverse. |
| Import batch | Delete only if none of its entries is validated (its drafts are deleted with it). |
| Fiscal year | Cancel only if empty. |

---

## 4. Data model overview

```mermaid
erDiagram
  acc_fiscal_year ||--o{ acc_entry : "dated within"
  acc_account ||--o{ acc_account : "parent (by prefix)"
  acc_account ||--o{ acc_entry_line : "posted on"
  acc_journal ||--o{ acc_entry : contains
  acc_template ||--o{ acc_template_line : lines
  acc_template ||--o{ acc_entry : "used by"
  acc_import_batch ||--o{ acc_entry : groups
  acc_entry ||--o{ acc_entry_line : lines
  acc_entry ||--o{ acc_entry_attachment : pieces
  acc_entry ||--o| acc_entry : "reversal of"
  core_branch ||--o{ acc_entry : branch
```

Volumes (medium company): 15 000 entries / 60 000 lines per year; imports produce 70 % of them. Partition `acc_entry_line` by fiscal year when > 5 M rows.

---

## 5. Tables — Settings and fiscal years

### 5.1 `acc_settings` (1 row per company, history in `acc_settings_history`)

| Column | Type | Default | UI label | Rule |
|---|---|---|---|---|
| `current_fiscal_year_id` | FK | 2026 | Exercice courant | year must be OPEN |
| `currency_id` | FK | XAF | Devise de tenue | |
| `entry_number_format` | varchar(30) | `%n/%Y` | Format n° opération | contains `%n` |
| `entry_number_size` | smallint | 5 | Taille | 3–10 |
| `batch_number_format` | varchar(30) | `%y%m%d-%H%M%S` | Format n° transaction | |
| `batch_number_size` | smallint | 5 | Taille | |
| `post_final_only` | boolean | true | Imputer uniquement des comptes finaux | |
| `require_balance` | boolean | true | Équilibre obligatoire pour valider | cannot be false in production (§16.5) |
| `allow_out_of_year` | boolean | false | Date hors exercice ouvert | |
| `allow_edit_validated` | boolean | false | Modifier une écriture validée | if true, edit = automatic invalidate + re-validate, audited |
| `auto_validate_imports` | boolean | false | Valider automatiquement les imports | |
| `require_attachment` | boolean | false | Pièce jointe obligatoire | |
| `account_profit` / `account_loss` | varchar(12) | 131 / 139 | Résultat bénéfice / perte | final accounts |
| `account_retained_credit` / `_debit` | varchar(12) | 121 / 129 | Report à nouveau | |
| `opening_journal_id` | FK | AN | Journal des à-nouveaux | |
| `closing_journal_id` | FK | CLO | Journal de clôture | |
| `cash_alert_threshold` | numeric(18,0) | 10 000 000 | Seuil d'alerte de trésorerie | |

Numbers come from `core_number_sequence` keys `acc_entry` (per year when the format has `%Y`) and `acc_batch`; "Dernier numéro" edits the sequence and is refused below the highest existing number.

### 5.2 `acc_fiscal_year` — Exercices

| Column | Type | Rule |
|---|---|---|
| `year` | smallint | unique per company (label) |
| `start_date`, `end_date` | date | `end > start`; 6–24 months; no overlap with non-cancelled years (exclusion constraint `daterange(start,end,'[]') &&`) |
| `tax_regime` | enum `REAL`,`SIMPLIFIED` | Réel / Simplifié (legacy "Régime" REEL / Allégé) |
| `status` | enum `OPEN`,`CLOSED`,`CANCELLED` | En cours, Clôturé, Annulé |
| `closed_at`, `closed_by_id` | | |
| `result_amount` | numeric(18,0) null | frozen at closing |
| `closing_entry_id`, `opening_entry_next_id` | FK null | generated entries |
| `snapshot` | jsonb null | frozen statements at closing (§12.7) |

"Progression" in the list = elapsed share of the period for OPEN years, 100 % otherwise.

---

## 6. Tables — Chart of accounts

### 6.1 `acc_account` — Plan comptable

| Column | Type | Rule |
|---|---|---|
| `number` | varchar(12) | unique per company |
| `label` | varchar(160) | |
| `class_digit` | smallint generated | `left(number,1)::int` (1–8, 9 analytical reserved) |
| `level` | smallint generated | `length(number)` |
| `parent_id` | FK self null | longest existing prefix; maintained by trigger |
| `is_leaf` | boolean | maintained by trigger (no child) — "Compte final" |
| `branch_id` | FK null | null = all branches |
| `opening_balance` | numeric(18,0) | signed (+ debit, − credit); take-over only |
| `status` | enum `OPEN`,`CLOSED` | Ouvert / Fermé (legacy "locked") |
| `nature` | enum null | `ASSET`, `LIABILITY`, `EXPENSE`, `INCOME`, `HAO` derived from class, overridable for custom accounts |
| `description` | text | |

Indexes: unique `(company_id, number)`; `text_pattern_ops` on `number` (prefix search); trigram on `label` (autocomplete "caisse centrale" → 5711).

Rules (§11.1): parent must exist (except class), no sub-account under a posted leaf, series creation, lock cascades to children for posting.

---

## 7. Tables — Journals and entry templates

### 7.1 `acc_journal`

| Column | Type | Rule |
|---|---|---|
| `code` | varchar(10) | unique |
| `label` | varchar(120) | |
| `branch_id` | FK null | |
| `posting_mode` | enum `MANUAL`,`AUTOMATIC` | Imputation (automatic = fed by imports) |
| `number_format`, `number_size`, `last_number` | | piece numbering (`BQ1-%n/%y`), sequence per journal + year |
| `allowed_accounts` | varchar(12)[] | prefixes; empty = all — each entry must touch at least one (§11.4) |
| `status` | enum `OPEN`,`CLOSED` | |
| `kind` | enum `GENERAL`,`OPENING`,`CLOSING` | AN and CLO are system journals |

`acc_journal_manager(journal_id, user_id)` — "Gestionnaires": only managers (or holders of `acc.entry.any_journal`) can post in the journal.

### 7.2 `acc_template` + `acc_template_line` + `acc_template_manager`

`acc_template`: `code` unique, `label`, `group` varchar(60), `edit_mode` enum `FREE`,`CONTROLLED`, `branch_id` null, `default_journal_id` null, `required_documents` text (one per line), `description`, `active`.

`acc_template_line`: `template_id`, `position`, `side` enum `DEBIT`,`CREDIT`,`BALANCE_DEBIT`,`BALANCE_CREDIT`, `required` boolean, `allowed_accounts` varchar(12)[] (non-empty, each a prefix of an existing account), `label`, `default_amount` numeric null, `comment`.
Constraints (service): ≤ 1 balancing line; if none, at least one DEBIT and one CREDIT line.

---

## 8. Tables — Journal entries

### 8.1 `acc_entry` — Opérations

| Column | Type | Rule |
|---|---|---|
| `number` | varchar(20) | operation number `00377/2026`, assigned at creation, unique per company |
| `journal_number` | varchar(30) null | piece number in the journal, assigned at validation, gap-free |
| `fiscal_year_id` | FK | derived from `date` |
| `date` | date | within an OPEN year (unless `allow_out_of_year`) |
| `journal_id` | FK | OPEN journal |
| `branch_id` | FK | |
| `template_id` | FK null | |
| `import_batch_id` | FK null | "Transaction" |
| `source_ref` | varchar(80) null | producer reference (session, payslip run…) |
| `label` | varchar(200) | required |
| `detail` | text | |
| `status` | enum `DRAFT`,`VALIDATED` | Brouillon / Validée |
| `system_kind` | enum null | `OPENING`, `CLOSING` (generated, not editable) |
| `reversal_of_id` | FK self null | "Contre-passation de …" |
| `total_debit`, `total_credit` | numeric(18,0) | maintained by trigger from lines |
| `validated_at`, `validated_by_id` | | |

### 8.2 `acc_entry_line`

| Column | Type | Rule |
|---|---|---|
| `entry_id` | FK CASCADE | |
| `position` | smallint | order shown (▲▼) |
| `account_id` | FK PROTECT | leaf (if `post_final_only`) and OPEN account |
| `label` | varchar(200) | defaults to entry label |
| `debit`, `credit` | numeric(18,0) | `CHECK (debit >= 0 AND credit >= 0 AND (debit = 0) <> (credit = 0))` |
| `branch_id` | FK null | defaults to entry branch (analytical later) |

### 8.3 Database guarantees

```sql
-- balanced when validated (deferred so lines and header can be written in one transaction)
CREATE CONSTRAINT TRIGGER acc_entry_balanced AFTER INSERT OR UPDATE ON acc_entry
  DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION acc_check_balanced();
-- acc_check_balanced(): if NEW.status = 'VALIDATED' then
--   require (select sum(debit) - sum(credit) from acc_entry_line where entry_id = NEW.id) = 0
--   and (select count(*) ...) >= 2

-- immutability: forbid UPDATE/DELETE of lines when the entry is VALIDATED, and any write when the fiscal year is CLOSED
CREATE TRIGGER acc_line_lock BEFORE UPDATE OR DELETE OR INSERT ON acc_entry_line FOR EACH ROW EXECUTE FUNCTION acc_line_lock();
```
Indexes: `acc_entry(company_id, fiscal_year_id, date)`, `(journal_id, date)`, `(import_batch_id)`, `(status)`; `acc_entry_line(account_id, entry_id)` and a covering index `(account_id) INCLUDE (debit, credit)` for balances.

### 8.4 `acc_entry_attachment`

`entry_id`, `attachment_id` FK `core_attachment`, `kind` (invoice, delivery note, bank advice…), `uploaded_by`, `uploaded_at`. ("Envoyer des pièces jointes", "Utiliser une pièce jointe" of the legacy.)

---

## 9. Tables — Import batches (transactions)

### 9.1 `acc_import_batch` — Transactions

| Column | Type | Rule |
|---|---|---|
| `number` | varchar(20) | batch format `%y%m%d-%H%M%S` (`261126-184519`) |
| `module` | enum `G_BOOKING`,`G_HR`,`G_BUSINESS` | |
| `kind` | varchar(40) | per module (§11.9) |
| `operation_type` | varchar(40) null | G-Business filter (expenses, receipts, transfers, customers, suppliers) |
| `partner_ref` | varchar(60) null | G-Business partner filter |
| `branch_id` | FK null | null = all |
| `journal_id` | FK | |
| `period_from`, `period_to` | date | month / year or explicit dates |
| `label`, `description` | | |
| `status` | enum `PENDING`,`VALIDATED`,`PARTIAL` | Non validée, Validée |
| `source_hash` | char(64) | sha256 of (module, kind, operation_type, partner, branch, period) — **unique while the batch exists** (idempotency) |
| `entries_count`, `total_amount` | | maintained |

### 9.2 `acc_import_source` (mapping)

Per company, maps producer codes to accounts: `module`, `source_code` (e.g. `BOOKING.TICKETS.CASH`, `HR.GROSS`, `BIZ.PURCHASE.VAT`), `account_id`, `journal_id` null. Seeded from the producers' settings (G-Booking GL accounts §5.1 of its spec, G-HR rubrics). Missing mapping ⇒ import refused with the list of codes.

---

## 10. State machines

### 10.1 Entry

```mermaid
stateDiagram-v2
  direction LR
  [*] --> DRAFT : create / import / reverse
  DRAFT --> VALIDATED : validate (checks §11.3)
  VALIDATED --> DRAFT : invalidate (reason, year open)
  DRAFT --> [*] : delete
```
Bulk validate applies to each selected draft that passes the checks and returns the rejected ones with reasons.

### 10.2 Fiscal year

OPEN → CLOSED (closing §11.7) · CLOSED → OPEN (reopen: privilege, reason, next year has no validated entry other than generated openings) · OPEN → CANCELLED (empty only).

### 10.3 Import batch

PENDING → VALIDATED (validates every balanced draft; any failure ⇒ PARTIAL with report) · VALIDATED/PARTIAL → PENDING (invalidate all, reason, years open).

### 10.4 Account / journal / template

Account OPEN ⇄ CLOSED · Journal OPEN ⇄ CLOSED · Template ACTIVE ⇄ INACTIVE.

---

## 11. Business rules and algorithms

### 11.1 Accounts

- Number: digits; parent = longest existing strict prefix; required unless one digit (class).
- A sub-account cannot be created under a leaf that already has lines (`ACCOUNT_POSTED`): the leaf would stop being final while holding entries.
- Series ("Créer une série"): inputs prefix (the saved account), count (1–500), start number; children `prefix + lpad(start+i, 3)` labelled `label + " " + (i+1)`; existing numbers skipped; one transaction.
- Locking a node forbids posting on every descendant (checked by `account.is_postable()` = leaf ∧ no CLOSED ancestor-or-self).
- Balances: `balance(node, from, to) = Σ(debit − credit)` of validated lines whose account number starts with `node.number`, + opening balances; parents are aggregated, never stored.

### 11.2 Entry editing

- Header: branch, journal (OPEN, user manager), template (ACTIVE, user manager), date, label, detail.
- Template applied on a new entry: one line per template line, account = first leaf matching the first allowed prefix, default amount on its side, balancing line computed as `|Σdebit − Σcredit|` on its side.
- CONTROLLED template: lines cannot be added / removed, each account must match its line's allowed prefixes, required lines must carry an amount.
- Autocomplete: number prefix or label trigram on postable accounts; free text resolved to the best match on blur.
- "Équilibrer": puts the difference on the balancing line, or on the last line with an account and no amount, or on a new line.
- Draft save requires: label, date, journal, ≥ 2 lines, each line valid (account exists / postable / open, exactly one of debit or credit > 0). Balance is not required for drafts.

### 11.3 Validation checks (single, bulk, import)

1. Fiscal year of the date is OPEN (or `allow_out_of_year`).
2. Journal OPEN; user is manager or has `acc.entry.any_journal`.
3. ≥ 2 lines, all postable, amounts valid.
4. `Σdebit = Σcredit` when `require_balance` (DB trigger enforces it regardless).
5. Journal allowed accounts: at least one line on an allowed prefix.
6. Attachment if `require_attachment` or template `required_documents` non-empty (configurable strictness).
7. Assign `journal_number` (sequence per journal + year, `SELECT … FOR UPDATE`), `validated_at/by`; refresh balance caches.

### 11.4 Invalidation and reversal

- Invalidate: VALIDATED → DRAFT, reason required, year OPEN, not a system entry, not part of a VALIDATED import batch unless the batch is invalidated; the journal number is kept on the entry (re-validation reuses it) so numbering stays gap-free.
- Reverse ("Contre-passer"): new DRAFT entry dated today (or chosen date), same journal and branch, debit/credit swapped, label "Contre-passation de {number} · {label}", `reversal_of_id` set; one reversal per entry (unique partial index).

### 11.5 Numbering

Operation number at creation from `acc_entry` sequence (`%n/%Y`, size 5: `00377/2026`). Journal piece number at validation. Batch number from the batch timestamp format; collisions resolved by appending `-n`.

### 11.6 Current fiscal year

Per company setting; changing it (Paramétrage or "Définir comme exercice courant") changes the default period of lists and statements; only OPEN years.

### 11.7 Year-end closing (`POST /fiscal-years/{id}/close/`, Celery, progress)

1. Lock company + year (advisory lock); refuse if another closing runs.
2. Checks: no DRAFT entry dated in the year (`YEAR_HAS_DRAFTS`); all entries balanced; suspense accounts 47 balanced (`SUSPENSE_NOT_CLEARED`); optional: bank reconciliation done (§16.5).
3. Result = Σ(credit − debit) of classes 7 and 8 (products) minus classes 6 and 8 (charges) — i.e. `−Σ(debit − credit)` over classes 6, 7, 8.
4. **Closing entry** in the closing journal, dated `end_date`, `system_kind=CLOSING`: each class 6/7/8 leaf balance reversed; counterpart on `account_profit` (credit) or `account_loss` (debit). Validated.
5. **Next year**: create it (same regime, 12 months) if missing; **opening entry** in the opening journal dated the next `start_date`, `system_kind=OPENING`: every class 1–5 leaf with a non-zero balance (including 13x result). Validated.
6. Year → CLOSED, `result_amount`, `closed_at/by`, snapshot of statements (§12.7); current year moves to the next one if it was the closed one.
7. Result allocation (dividends, reserves, retained earnings) is a separate manual entry after the general assembly (template "Affectation du résultat").

Reopening deletes the generated CLOSING and OPENING entries (only if the next year has no other validated entry) and restores OPEN.

### 11.8 Dashboard (`GET /dashboard/?fiscal_year=`)

Revenue = −balance(70); provisional result = −balance(7) − balance(82…88 products) − balance(6) − balance(81, 83, 85, 89) on validated lines excluding the closing entry; cash = Σ debit balances of class 5 leaves (excluding 58 internal transfers); entries validated / drafts / unbalanced; usable accounts = postable OPEN leaves; monthly income/expense series (classes 7 / 6); expenses by nature (60…68); alerts: drafts, unbalanced entries, pending batches, supplier accounts (40) with debit balance, suspense 47 not cleared, cash below threshold. Cached 60 s, invalidated on validation.

### 11.9 Imports (`POST /import-batches/` with `preview=true|false`)

| Module | Kinds | Generated entries (default mapping) |
|---|---|---|
| G-Booking | Réservations | per branch and period: D 5711 cash, D 5531 / 5532 Mobile Money · C 7061 tickets, C 7062 baggage |
| | Colisage | D 5711 · C 7063 (HT) · C 4431 VAT |
| | Dépenses | D 6188 road fees (and other expense accounts by operation type) · C 5711 |
| G-HR & Payroll | Salaires | D 6611 gross, D 6641 employer charges · C 4221 net, C 4311 CNPS, C 4471 IRPP and payroll taxes |
| | Paiements | D 4221 · C 5211 |
| G-Business | Achats, Ventes, Variations de stock, Règlements clients / fournisseurs, Opérations diverses | per document type, VAT split |

Steps: fetch producer export → map `source_code` → accounts (`acc_import_source`) → build entries → `preview` returns them with totals and warnings → confirm creates the batch (+ `source_hash` unique, `DUPLICATE_IMPORT` otherwise) and entries in DRAFT (or VALIDATED if `auto_validate_imports` and all pass §11.3). Deleting a batch deletes its drafts.

---

## 12. Financial statements

All statements: validated entries only, filters branch (optional) and period, `GET /reports/{name}/?…&format=json|pdf|xlsx|csv`, header with company, period, editor, edition date.

### 12.1 Relevé de compte (account statement)

Inputs: leaf account, branch, from, to. Prior balance = opening balance + lines from year start to `from − 1`; lines sorted by date then number with running balance; totals; final balance with D/C.

### 12.2 Journal

Inputs: journal (empty = general journal), branch, from, to. Entries grouped with their lines, piece number, totals per entry and grand totals (debit = credit).

### 12.3 Grand livre (general ledger)

Inputs: class, prefix, branch, from, to. For each leaf with movement or opening: opening balance, lines with running balance, account total, closing balance.

### 12.4 Balance (trial balance, six columns)

Inputs: display mode (all, principal = 2 digits, divisional = 3, sub-accounts = 4, final leaves), class, branch, from, to. Columns: opening debit / credit (lines before `from` in the year **plus opening-journal entries in the period**), period movements debit / credit (excluding opening journal), closing debit / credit. Sub-totals per class; grand total; check `Σ closing debit = Σ closing credit` shown on the report.

### 12.5 Bilan (balance sheet) — SYSCOHADA révisé

Input: branch, reference date. Balances from year start to date, excluding the closing entry; current-year result added to CJ. Asset lines show gross / depreciation / net. Third-party and treasury accounts are classified **by the sign of each leaf balance** (debit → asset, credit → liability). Control: total net assets = total liabilities. Mapping in Appendix C.

### 12.6 Compte de résultat (income statement)

Input: branch, reference date (year start → date, closing entry excluded). Lines TA…RS and intermediate balances XA…XI (Appendix C). Margin and key ratios shown in the header.

### 12.7 Frozen statements

At closing, the balance, balance sheet, income statement and general ledger totals are stored as JSON + PDF in `acc_fiscal_year.snapshot` and S3; reports on a CLOSED year read the snapshot by default (`?live=1` recomputes for audit).

---

## 13. REST API

Base `/api/acc/`. Conventions identical to the other modules: pagination `{count, next, previous, results}`, filters `?search=&status=&ordering=&page=`, errors `{code, message, fields}` (Appendix B), `Idempotency-Key` on writes, `version` on PATCH, bulk `POST /{collection}/bulk/{action}/ {ids, note?}` → `{done, skipped:[{id, reason}]}`, history `GET /{collection}/{id}/history/`.

```
GET|PUT  /settings/
CRUD     /fiscal-years/              POST /fiscal-years/{id}/close/ (→ job)   /reopen/ {reason}   /cancel/ {reason}   /set-current/
GET      /jobs/{id}/                 # progress of closing / exports
CRUD     /accounts/?class=&search=&status=&leaf=   POST /accounts/series/ {prefix, label, count, start, branch}
POST     /accounts/{id}/lock/   /unlock/          GET /accounts/{id}/balance/?from=&to=
GET      /accounts/autocomplete/?q=               # leaves, postable, open
CRUD     /journals/   POST /journals/{id}/close/ /open/   PUT /journals/{id}/managers/ {users}
CRUD     /templates/ (lines nested)   POST /templates/{id}/deactivate/ /activate/   PUT /templates/{id}/managers/
CRUD     /entries/?fiscal_year=&journal=&status=&branch=&account=&template=&batch=&from=&to=&unbalanced=
POST     /entries/{id}/validate/   /invalidate/ {reason}   /reverse/ {date?}
POST     /entries/bulk/validate/   /entries/bulk/invalidate/
GET      /entries/{id}/print/?format=pdf
POST     /entries/{id}/attachments/   DELETE /entries/{id}/attachments/{aid}/
POST     /entries/apply-template/ {template, amounts?} → proposed lines (no write)
CRUD     /import-batches/ (create = import)   POST /import-batches/preview/ {module, kind, …}
POST     /import-batches/{id}/validate/   /invalidate/ {reason}
GET      /dashboard/?fiscal_year=
GET      /reports/{releve|journal|grandlivre|balance|bilan|resultat}/?…&format=
```

**Create and validate an entry**
```json
POST /api/acc/entries/
{ "journal": "ACH", "branch": "SIEGE", "template": "CARBU", "date": "2026-11-27",
  "label": "Carburant Tradex · novembre", "detail": "Facture TX-88412",
  "lines": [ {"account": "6053", "label": "Gasoil", "debit": 2500000, "credit": 0},
             {"account": "4452", "label": "TVA récupérable", "debit": 481250, "credit": 0},
             {"account": "4011", "label": "Tradex", "debit": 0, "credit": 2981250} ],
  "validate": true }
→ 201 { "id": 9921, "number": "00347/2026", "journal_number": "ACH-0023/26", "status": "VALIDATED",
        "total_debit": 2981250, "total_credit": 2981250 }
```
**Unbalanced**
```json
409 { "code": "ENTRY_UNBALANCED", "message": "Écriture déséquilibrée : écart de 40 625 XAF au débit." }
```

---

## 14. Authorisation and audit

Module `ACCOUNTING` in the privilege catalogue (Administration §6.3):

| Function | Privileges |
|---|---|
| Paramétrage | Consulter, Modifier |
| Exercices | Consulter, Créer, Modifier, Clôturer, Rouvrir, Annuler, Définir l'exercice courant |
| Plan comptable | Consulter, Créer, Créer en série, Modifier, Supprimer, Fermer / Ouvrir |
| Modèles de saisie | Consulter, Créer, Modifier, Supprimer, Lignes, Gestionnaires |
| Journaux | Consulter, Créer, Modifier, Supprimer, Fermer / Ouvrir, Gestionnaires |
| Opérations | Consulter, Créer, Modifier, Supprimer (brouillons), Valider, Invalider, Contre-passer, Pièces jointes, Tous les journaux |
| Transactions | Consulter, Importer, Valider, Invalider, Supprimer |
| États | one privilege per statement + Exporter |

Segregation: the same user should not create and validate a manual entry above a configurable amount (setting `four_eyes_threshold`, open point). Every create / update / validate / invalidate / reverse / close / reopen writes `audit_event` with before/after JSON; the entry detail shows this history. Auditor role: read-only on everything, including closed years and audit trail.

---

## 15. Background jobs, integrations, non-functional requirements

### 15.1 Jobs

| Job | Trigger | Action |
|---|---|---|
| `acc.close_year` | API | §11.7 with progress |
| `acc.import` | API | fetch, map, preview / create |
| `acc.refresh_mv` | every 10 min + on validation (debounced) | refresh `acc_mv_account_month` |
| `acc.export_report` | API | XLSX / PDF large statements |
| `acc.integrity` | nightly | recompute totals, check balanced validated entries, sequences gap-free, report anomalies |

### 15.2 Performance

Trial balance for a year < 2 s via `acc_mv_account_month(company, year, month, account_id, debit, credit)`; statements combine the view with the current month's live lines. Autocomplete < 100 ms. Entry validation < 300 ms.

### 15.3 Security

Amounts and accounts are not personal data, but entry labels and attachments may be: attachments private on S3 with signed URLs (5 min); audit immutable (append-only table, no UPDATE/DELETE grants).

### 15.4 Exports

CSV (UTF-8 BOM, `;`), XLSX (openpyxl, formulas for totals), PDF (WeasyPrint, A4 portrait / landscape for the balance). DSF (Déclaration Statistique et Fiscale) export from the balance and statements is a later deliverable (§16.5).

---

## 16. Seed data, migration, tests, open points

### 16.1 Seed

SYSCOHADA révisé chart (classes 1–8, principal and divisional accounts) + company sub-accounts (banks, Mobile Money, cash desks, VAT, CNPS, IRPP, transport revenue 7061/7062/7063); system journals AN and CLO; standard journals (ACH, VTE, BKG, BQx, MM, CAI, PAIE, OD); templates (fuel purchase, supplier invoice, supplier settlement, customer receipt, cash deposit, monthly depreciation, VAT liquidation, result allocation).

### 16.2 Migration from G-Accounting V 1.0.6

| Legacy | Target | Notes |
|---|---|---|
| Paramétrage (format `%n/%Y`, size 5, last 376; transactions `%y%m%d-%H%M%S`, size 5, last 24) | `acc_settings`, sequences | |
| Exercices (2022, 2023 "En Cours", REEL) | `acc_fiscal_year` | legacy shows two OPEN years: decide which to close (§16.5) |
| Plan comptable (Agence, Solde initial, Nombre à créer / Préfixe / Numéro début, Numéro, Taille, Nom, Description) | `acc_account` | "Taille" (number length) becomes a validation rule per company |
| Modèles de saisie + Flux Entrée/Sortie + Gestionnaires | `acc_template*` | Type Flux Débit / Crédit / Équilibre Débit / Équilibre Crédit; Obligatoire; Comptes; Libellé; Montant; Commentaire |
| Journaux (Code, Libellé, Agence, Imputation, Format, Taille, Dernier numéro, Comptes, Gestionnaires) | `acc_journal*` | test journal "ANGl agilopot" → closed |
| Opérations (incl. 00375/2025 "Test", 00376/2025 "fg") | `acc_entry`, `acc_entry_line` | test entries flagged and excluded after validation with the business |
| Transactions | `acc_import_batch` | |
| "Choix R-F-D" / Mode Réel-Fictif-Double, "Changer le Mode" | **not migrated** | only entries reflecting real transactions are taken over; see Appendix D |

### 16.3 Tests

- Unit: balance computation by prefix; closing math; statement mapping (each class 1–5 leaf lands in exactly one balance-sheet line); trial balance equality; numbering gap-free under concurrency.
- Integration: validate unbalanced → 409; DB trigger rejects a direct SQL insert of an unbalanced validated entry; invalidate in closed year → 409; reversal; import idempotency; batch validation partial; template controlled mode; account series; closing then reopening; opening entry equals previous closing balances.
- Property test: random balanced entries ⇒ balance sheet always balances (net assets = liabilities incl. result).

### 16.4 Non-functional

Same targets as the other modules (availability, backups via Administration, replication by branch disabled for accounting — single central ledger, branches post through imports).

### 16.5 Open points

1. Which legacy years to keep open (2022 and 2023 are both "En Cours").
2. Four-eyes threshold for manual entries.
3. Strictness of attachments (all entries vs. template-defined).
4. VAT treatment of passenger transport and courier (rates are parameters; to confirm with the tax adviser).
5. Bank reconciliation (lettrage / rapprochement) as a closing prerequisite — next iteration.
6. DSF / statistical and tax return export format.
7. Analytical axes (branch, vehicle, route) on lines.

---

## Appendix A — Screen → API → Tables matrix

| Menu | Screen (prototype file) | Endpoints | Tables |
|---|---|---|---|
| Tableau de bord | Tableau de bord (`sante-financiere`) | `/dashboard/` | entries, lines, accounts, batches |
| Configurations | Paramétrage (`parametres-comptables`) | `/settings/` | `acc_settings` |
| | Exercices (`exercices-comptables`) | `/fiscal-years/` + close / reopen / cancel / set-current | `acc_fiscal_year`, generated entries |
| | Plan comptable (`plan-comptable-syscohada`) | `/accounts/`, series, lock / unlock, balance | `acc_account` |
| | Modèles de saisie (`modeles-de-saisie`) | `/templates/` | `acc_template*` |
| | Journaux comptables (`journaux-comptables`) | `/journals/` | `acc_journal*` |
| Saisies comptables | Opérations (`ecritures-comptables`) | `/entries/` + validate / invalidate / reverse / attachments / print, `/accounts/autocomplete/`, `/entries/apply-template/` | `acc_entry`, `acc_entry_line`, `acc_entry_attachment` |
| | Transactions (`imports-des-modules`) | `/import-batches/`, preview, validate / invalidate | `acc_import_batch`, `acc_import_source`, entries |
| États comptables | Relevé de compte | `/reports/releve/` | lines |
| | Journal | `/reports/journal/` | entries, lines |
| | Grand livre | `/reports/grandlivre/` | lines |
| | Balance | `/reports/balance/` | `acc_mv_account_month` + lines |
| | Bilan | `/reports/bilan/` | idem |
| | Compte de résultat | `/reports/resultat/` | idem |

---

## Appendix B — Validation and error messages

| Code | HTTP | Message (UI) |
|---|---|---|
| `REQUIRED` | 400 | Ce champ est requis |
| `ACCOUNT_DIGITS` | 400 | Chiffres uniquement (1 à 12) |
| `ACCOUNT_EXISTS` | 400 | Ce compte existe déjà |
| `ACCOUNT_NO_PARENT` | 400 | Aucun compte parent : créez d'abord {prefix} |
| `ACCOUNT_POSTED` | 409 | Le compte {n} est déjà mouvementé : impossible d'y créer un sous-compte |
| `SERIES_COUNT` | 400 | Entre 1 et 500 |
| `YEAR_EXISTS` | 400 | Cet exercice existe déjà |
| `YEAR_DURATION` | 400 | Durée entre 6 et 24 mois |
| `YEAR_OVERLAP` | 400 | Chevauche un autre exercice |
| `YEAR_NOT_OPEN` | 409 | La date doit appartenir à un exercice en cours. |
| `YEAR_CLOSED` | 409 | L'exercice de cette écriture est clôturé. |
| `YEAR_HAS_DRAFTS` | 409 | {n} écriture(s) en brouillon sur l'exercice {y} : validez-les ou supprimez-les avant la clôture. |
| `SUSPENSE_NOT_CLEARED` | 409 | Le compte d'attente 47 n'est pas soldé ({amount} XAF). |
| `YEAR_NOT_EMPTY` | 409 | L'exercice contient des écritures. |
| `NEXT_YEAR_POSTED` | 409 | L'exercice {y} contient déjà des écritures validées. |
| `JOURNAL_PREFIX` | 400 | Préfixe sans compte : {list} |
| `JOURNAL_CLOSED` | 409 | Le journal {code} est fermé. |
| `JOURNAL_ACCOUNTS` | 409 | Le journal {code} doit mouvementer un compte {prefixes}. |
| `ENTRY_LABEL` | 400 | Saisissez le libellé de l'écriture. |
| `ENTRY_LINES` | 400 | Une écriture compte au moins deux lignes. |
| `LINE_ACCOUNT_UNKNOWN` | 400 | Compte inexistant |
| `LINE_ACCOUNT_NOT_FINAL` | 400 | Compte non final (utilisez un sous-compte) |
| `LINE_ACCOUNT_CLOSED` | 400 | Compte fermé |
| `LINE_BOTH_SIDES` | 400 | Débit ou crédit, pas les deux |
| `LINE_NO_AMOUNT` | 400 | Montant manquant |
| `LINE_OUT_OF_TEMPLATE` | 400 | Compte hors modèle ({prefixes}) |
| `LINE_TEMPLATE_REQUIRED` | 400 | Ligne obligatoire du modèle |
| `ENTRY_UNBALANCED` | 409 | Écriture déséquilibrée : écart de {amount} XAF au {side}. |
| `ATTACHMENT_REQUIRED` | 409 | Joignez au moins une pièce justificative. |
| `ENTRY_VALIDATED` | 409 | Écriture validée : invalidez-la pour la modifier |
| `REVERSE_NOT_VALIDATED` | 409 | Seule une écriture validée se contre-passe |
| `TEMPLATE_LINES` | 400 | Il faut au moins une ligne au débit et une au crédit (ou une ligne d'équilibre). |
| `TEMPLATE_BALANCE_LINES` | 400 | Une seule ligne d'équilibre par modèle. |
| `DUPLICATE_IMPORT` | 409 | Cette source a déjà été importée (transaction {n}). |
| `IMPORT_MAPPING` | 422 | Comptes non paramétrés pour : {codes} |
| `VERSION_CONFLICT` | 409 | Cet enregistrement a été modifié par un autre utilisateur. Rechargez. |

---

## Appendix C — SYSCOHADA statement mapping

**Balance sheet — assets** (gross = debit balances; depreciation = credit balances of 28x/29x)

| Ref | Line | Accounts |
|---|---|---|
| AD | Immobilisations incorporelles | 21 / 281, 291 |
| AJ | Bâtiments, installations, agencements | 23 / 283, 293 |
| AK | Matériel, mobilier | 244 / 2844, 2944 |
| AL | Matériel de transport | 245 / 2845, 2945 |
| AR | Immobilisations financières | 26, 27 / 296, 297 |
| AZ | Total actif immobilisé | |
| BB | Stocks et encours | 3 / 39 |
| BH | Fournisseurs, avances versées | 40 (debit balances) |
| BI | Clients | 41 (debit balances) / 491 |
| BJ | Autres créances | 42, 43, 44, 45, 46, 47 (debit balances) |
| BK | Total actif circulant | |
| BS | Banques, chèques postaux, caisse | 5 (debit balances) |
| BT | Total trésorerie-actif | |
| BZ | Total général | |

**Balance sheet — liabilities**

| Ref | Line | Accounts |
|---|---|---|
| CA | Capital | 101–104 |
| CD | Réserves | 11 |
| CH | Report à nouveau | 12 |
| CJ | Résultat net | 13 + current result |
| CP | Total capitaux propres | |
| DA | Emprunts et dettes financières | 16, 17 |
| DF | Total ressources stables | |
| DH | Fournisseurs d'exploitation | 40 (credit balances) |
| DI | Clients, avances reçues | 41 (credit balances) |
| DJ | Dettes fiscales et sociales | 42, 43, 44 (credit balances) |
| DK | Autres dettes | 45, 46, 47 (credit balances) |
| DP | Total passif circulant | |
| DT | Trésorerie-passif | 5 (credit balances) |
| DZ | Total général | |

**Income statement**

| Ref | Line | Accounts |
|---|---|---|
| TA | Ventes de marchandises | 701 |
| TC | Travaux, services vendus | 705, 706 |
| TD | Produits accessoires | 707 |
| XB | Chiffre d'affaires | TA + TB + TC + TD |
| RA / RC / RE | Achats (marchandises, matières, autres) | 601, 602, 604–608 (± 603) |
| RG | Transports | 61 |
| RH | Services extérieurs | 62, 63 |
| RI | Impôts et taxes | 64 |
| RJ | Autres charges | 65 |
| XC | Valeur ajoutée | |
| RK | Charges de personnel | 66 |
| XD | Excédent brut d'exploitation | |
| RL | Dotations aux amortissements, provisions | 681, 691 |
| XE | Résultat d'exploitation | |
| TK | Revenus financiers | 77 |
| RM | Frais financiers | 67 |
| XF | Résultat financier | |
| XG | Résultat des activités ordinaires | XE + XF |
| TN | Produits HAO | 82, 84, 86, 88 |
| RO | Charges HAO | 81, 83, 85 |
| XH | Résultat HAO | |
| RS | Impôts sur le résultat | 89 |
| XI | Résultat net | XG + XH − RS (− RQ participation) |

The prototype implements the subset used by the demo chart; the full grid (TB, TE–TJ, RB, RD, RF, RP, RQ…) is driven by a mapping table `acc_statement_line(statement, ref, label, formula, account_prefixes[], sign_rule)` so the accountant can maintain it without code.

---

## Appendix D — Legacy features not carried over

The legacy Opérations screen carries a **"Choix R-F-D"** column with three radio buttons per entry — *Mode Réel*, *Mode Fictif*, *Mode Double* — and a toolbar action **"Changer le Mode"**; the platform header also exposes a *Mode Normal / Mode Expert* switch. Together they allow the same ledger to be presented in a "real", a "fictitious" or a "double" version.

This is deliberately **not specified**:

- Each entry is a real accounting record; there is no mode flag on entries, lines or statements, and no per-user view that hides or adds entries.
- Statements (balance, balance sheet, income statement, ledger) are computed from validated entries only and are identical for every user and every export, including those given to the tax administration and the auditor.
- Corrections go through auditable mechanisms: invalidation while the year is open, reversal, or a new entry.
- Migration takes over only entries that reflect real transactions (§16.2).

If the business needs projections or budgets, they should be specified as a separate, clearly labelled **budget / forecast** feature stored outside the general ledger.
