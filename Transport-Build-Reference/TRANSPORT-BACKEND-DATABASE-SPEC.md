# Brainstore G-Booking (Transport) — Backend & Database Specification

**Module:** G-Booking — intercity passenger transport, baggage and parcel (courier) management (BrainStore Post Modern ERP, legacy V 2.0.4)
**Front-end it serves:** `Transport-Build-Reference/index.html` (51 screens, 9 menus)
**Target stack:** Django 5 · Django REST Framework · PostgreSQL 16 · Celery + Redis · S3-compatible storage · django-fsm · WeasyPrint · Channels (optional, live departures board)
**Version:** 1.0 — 18 Nov 2026
**Companion documents:** `ADMIN-BACKEND-DATABASE-SPEC.md` (authoritative for every `core_` / `iam_` / `audit_` table: company, branches, users, privileges, number sequences, attachments, audit) and `BACKEND-DATABASE-SPEC.md` (G-HR & Payroll, for the optional link crew ↔ employee).
**Status:** Proposal, to be validated with the business (see §16.5)

---

## Table of contents

1. [Scope and principles](#1-scope-and-principles)
2. [Architecture](#2-architecture)
3. [Global conventions](#3-global-conventions)
4. [Data model overview](#4-data-model-overview)
5. [Tables — Settings](#5-tables--settings)
6. [Tables — Network, fleet and crew](#6-tables--network-fleet-and-crew)
7. [Tables — Pricing and rules](#7-tables--pricing-and-rules)
8. [Tables — Trips](#8-tables--trips)
9. [Tables — Ticketing and loyalty](#9-tables--ticketing-and-loyalty)
10. [Tables — Baggage and parcels](#10-tables--baggage-and-parcels)
11. [Tables — Treasury](#11-tables--treasury)
12. [Tables — Communication (SMS)](#12-tables--communication-sms)
13. [State machines](#13-state-machines)
14. [Business rules and algorithms](#14-business-rules-and-algorithms)
15. [REST API](#15-rest-api)
16. [Authorisation, jobs, integrations, non-functional, migration, tests, open points](#16-authorisation-jobs-integrations-non-functional-migration-tests-open-points)
17. [Appendix A — Screen → API → Tables matrix](#appendix-a--screen--api--tables-matrix)
18. [Appendix B — Validation and error messages](#appendix-b--validation-and-error-messages)
19. [Appendix C — Number formats and SMS variables](#appendix-c--number-formats-and-sms-variables)
20. [Appendix D — Legacy features not carried over](#appendix-d--legacy-features-not-carried-over)

---

## 1. Scope and principles

### 1.1 What the backend must support

Every behaviour visible in the prototype must have a server-side equivalent. In particular:

- **Configuration:** module settings (numbering, loyalty, archiving, GL accounts, cash tolerances, sales rules); seat maps drawn on a grid; stations with GPS; partners (vehicle owners); vehicles with regulatory documents and breakdowns; crew; fare classes; parcel natures and parcel/baggage types with price ranges; routes with ordered stops; fare grid; commission rules and road-fee rules selected by criteria and priority; catalogue of cash operation types.
- **Trips:** weekly schedule; idempotent trip generation over a date range; full trip lifecycle (waiting, late, started, suspended, arrived, cancelled) with automatic or manual status; trip ledger (revenue, road fees, commission, partner net); passenger manifest; seat plan; passenger transfer between trips (*transbordement*); late / no-show passengers; release of unpaid reservations; pre-departure safety check that can block departure.
- **Ticketing:** point-of-sale with live seat locking, fare lookup, transit fee, cash change, reservation without payment (quota per trip), automatic printing and SMS; ticket lifecycle (reserved, paid, boarded, no-show, cancelled, refunded); change of trip; reprint; loyalty points and gifts.
- **Baggage:** registration (free allowance with a ticket), label, loading/arrival driven by the trip, withdrawal with ID check and lookup.
- **Parcels:** registration (sender, recipient, content, weight, declared value, price computed and bounded by type), pay now or pay on arrival, shipping into a trip (dual list), reception (received / lost / damaged), delivery with ID check, tracking timeline, SMS at each step.
- **Treasury:** cash desks and bank / Mobile Money accounts with managers; cash sessions (open with float, live totals, close with denomination count, gap, automatic explanation request, transfer of funds, supervisor closing, reopening); explanation requests; a unified operations journal (expenses, receipts, road fees, refunds, transfers) with validate / invalidate (reversal) and accounting export to G-Accounting.
- **Communication:** SMS account and top-ups, predefined messages and automatic events, broadcast lists (static or dynamic), manual sending, campaigns and delivery history (aggregator webhooks).
- **Statistics:** 11 reports (trips, tickets, baggage, parcels, receipts, expenses, cash flow, sales journals, summary, financial analysis per vehicle/partner, tax report), CSV / XLSX / PDF export.
- **Cross-cutting:** row-level audit trail on every record (the "Historique" timeline in every detail sheet), attachments, archiving, multi-branch scoping, privileges per function, idempotent POS writes, offline-tolerant counters (§16.4).

### 1.2 Principles

1. **One set of books.** Every figure (reports, tax report, partner statements) is computed from real, validated transactions. There is no "fictitious" mode, no data regeneration or restatement (see Appendix D).
2. **Money is never deleted.** Validated operations, sold tickets and closed sessions are immutable; corrections are made by reversal (invalidate → counter-entry) or by a new transaction (refund, change of trip).
3. **Seats are a scarce resource.** A seat on a trip can be held by at most one live ticket; the database enforces it (partial unique index, §8.3).
4. **Server is the source of truth for prices.** Fares, parcel prices, commissions and road fees are always recomputed server-side; the client value is only a proposal checked against it.
5. **Snapshots.** A trip copies the seat map at creation; a ticket copies the fare, transit fee and points; a session copies tolerances at closing. Later configuration changes never rewrite history.
6. **Status changes go through services** (django-fsm transitions) that write the audit trail and side effects in one DB transaction.
7. **Branch scoping.** Every business row carries `branch_id` (selling / owning branch); querysets are filtered by the user's allowed branches (Administration §12.3).

---

## 2. Architecture

### 2.1 Django apps

| App | Responsibility | Main tables |
|---|---|---|
| `booking_conf` | Settings, stations, seat maps, fare classes, parcel natures/types, operation types | `bk_settings`, `bk_station`, `bk_seat_map`, `bk_fare_class`, `bk_parcel_nature`, `bk_parcel_type`, `bk_cash_operation_type` |
| `fleet` | Partners, vehicles, documents, breakdowns, crew | `fl_partner`, `fl_vehicle`, `fl_vehicle_document`, `fl_breakdown`, `fl_crew_member` |
| `network` | Routes, stops, fares, commission and road-fee rules, schedule | `nw_route`, `nw_route_stop`, `nw_fare`, `nw_commission_rule`, `nw_road_fee_rule`, `nw_schedule_slot`, `nw_schedule_slot_crew` |
| `trips` | Trips, crew assignment, pre-departure checks, trip events | `tr_trip`, `tr_trip_crew`, `tr_predeparture_check`, `tr_trip_event` |
| `ticketing` | Customers, loyalty, tickets, seat holds | `tk_customer`, `tk_loyalty_move`, `tk_ticket`, `tk_seat_hold` |
| `courier` | Baggage, parcels, parcel events | `cr_baggage`, `cr_parcel`, `cr_parcel_event` |
| `treasury` | Treasuries (cash desks, banks), managers, sessions, counts, explanation requests, operations | `ts_treasury`, `ts_treasury_manager`, `ts_cash_session`, `ts_cash_count_line`, `ts_explanation_request`, `ts_operation` |
| `sms` | Accounts, top-ups, templates, lists, campaigns, messages | `sm_account`, `sm_topup`, `sm_template`, `sm_list`, `sm_list_contact`, `sm_campaign`, `sm_message` |
| `booking_reports` | Report queries, exports, dashboard | (read models, materialized views §16.4) |

Shared (from Administration): `core_company`, `core_branch`, `core_currency`, `core_number_sequence`, `core_attachment`, `core_notification`, `iam_user`, privileges, `audit_event`.

### 2.2 Runtime

- **API:** DRF, JWT (access 15 min / refresh 8 h) as in Administration; every write endpoint accepts an `Idempotency-Key` header (POS retries on poor networks).
- **Workers (Celery):** trip auto-status ticker (every minute), seat-hold expiry, unpaid reservation release, archiving, document-expiry alerts, SMS sending and DLR polling, report exports, accounting export.
- **Realtime (optional):** Channels group `branch:{id}:departures` pushes trip status / fill changes to the departures board and to every open POS (seat map refresh).
- **Printing:** tickets, labels and receipts rendered as HTML (80 mm thermal template) and PDF (WeasyPrint) — the client prints with the browser; an optional local print agent can be added later.
- **Time zone:** `Africa/Douala` (UTC+1, no DST). All timestamps stored in UTC (`timestamptz`); trip dates/times shown and entered in local time.

### 2.3 Contracts with other modules

| Consumer | Contract |
|---|---|
| G-Accounting | `GET /api/bus/accounting/export/?from=&to=` journal lines (validated operations + daily sales summary per session) using GL accounts from settings and operation types; idempotent by `source_ref`. |
| G-HR & Payroll | Optional FK `fl_crew_member.hr_person_id` → `hr_person`; crew list read-only from HR when linked. |
| Administration | Users, branches, privileges, number sequences, audit, backups, replication (all `bk_/fl_/nw_/tr_/tk_/cr_/ts_/sm_` tables are replicated per branch, §16.4). |

---

## 3. Global conventions

### 3.1 Common columns

Every table (except pure link tables) has:

| Column | Type | Notes |
|---|---|---|
| `id` | `bigint` identity | PK |
| `company_id` | `bigint` FK `core_company` | multi-tenant |
| `branch_id` | `bigint` FK `core_branch` null | owning / selling branch where relevant |
| `created_at`, `updated_at` | `timestamptz` | default `now()` |
| `created_by_id`, `updated_by_id` | FK `iam_user` null | |
| `is_archived` | `boolean` default false | set by the archiving job (§14.14) |
| `version` | `integer` default 1 | optimistic locking (PATCH must send it; 409 on mismatch) |

### 3.2 Types

| Concept | SQL type | Notes |
|---|---|---|
| Amount in XAF | `numeric(14,0)` | XAF has no minor unit; never `float`. |
| Rate / percentage | `numeric(6,3)` | `15.000` = 15 % |
| Weight | `numeric(9,3)` + unit `kg`/`g` | stored normalised in kg in `weight_kg` |
| Phone | `varchar(20)` E.164 | normalised `+2376XXXXXXXX`; display with spaces |
| Codes | `varchar(20)` upper-case, `^[A-Z0-9_-]+$` | unique per company |
| Enumerations | `varchar(20)` + CHECK | values listed per table; labels in French in the UI |
| Seat layout | `jsonb` | array of rows, each an array of cells (§6.2) |
| Local time | `time` | schedule slots |

### 3.3 Deletion policy

| Entity | Rule |
|---|---|
| Configuration rows (station, route, fare class, seat map, type…) | Hard delete only if unreferenced (`PROTECT` FKs); otherwise deactivate (`active=false`). The UI disables "Supprimer" (e.g. a seat map used by a vehicle). |
| Trip | Delete only if no ticket, baggage, parcel, operation or check; otherwise cancel. |
| Ticket, baggage, parcel | Never deleted once paid; cancel (+ refund). A *reserved* ticket with no payment may be deleted by a privileged user within 10 min (typo); otherwise cancel. |
| Operation | Draft: delete. Validated: invalidate (reversal) only. |
| Cash session | Never deleted. |
| Treasury | Soft delete to "corbeille" (`is_deleted`) if no operation/session. |
| SMS message | Never deleted (billing evidence). |

### 3.4 Audit

All writes go through `audit.record(instance, user, action, note, diff)` (Administration §9.2). The detail sheet "Historique" timeline is `GET /api/bus/{collection}/{id}/history/`, i.e. `audit_event` filtered by `(content_type, object_id)`, newest first. Transition notes (reason for cancellation, late delay, ID number at withdrawal…) are stored in `audit_event.note` **and** in the dedicated column when one exists.

---

## 4. Data model overview

```mermaid
erDiagram
  bk_station ||--o{ nw_route : "from / to"
  nw_route ||--o{ nw_route_stop : stops
  nw_route ||--o{ nw_fare : fares
  bk_fare_class ||--o{ nw_fare : ""
  bk_seat_map ||--o{ fl_vehicle : layout
  fl_partner ||--o{ fl_vehicle : owns
  fl_vehicle ||--o{ fl_vehicle_document : documents
  fl_vehicle ||--o{ fl_breakdown : breakdowns
  nw_route ||--o{ nw_schedule_slot : schedule
  nw_schedule_slot ||--o{ tr_trip : generates
  nw_route ||--o{ tr_trip : ""
  fl_vehicle ||--o{ tr_trip : ""
  tr_trip ||--o{ tr_trip_crew : crew
  fl_crew_member ||--o{ tr_trip_crew : ""
  tr_trip ||--o{ tr_predeparture_check : checks
  tr_trip ||--o{ tk_ticket : seats
  tk_customer ||--o{ tk_ticket : ""
  tk_customer ||--o{ tk_loyalty_move : points
  tr_trip ||--o{ cr_baggage : hold
  tk_ticket ||--o{ cr_baggage : "free allowance"
  tr_trip ||--o{ cr_parcel : carries
  cr_parcel ||--o{ cr_parcel_event : tracking
  ts_treasury ||--o{ ts_cash_session : sessions
  ts_cash_session ||--o{ tk_ticket : "cashed in"
  ts_cash_session ||--o{ cr_parcel : ""
  ts_cash_session ||--o{ cr_baggage : ""
  ts_cash_session ||--o{ ts_cash_count_line : count
  ts_cash_session ||--o{ ts_explanation_request : gaps
  ts_treasury ||--o{ ts_operation : journal
  bk_cash_operation_type ||--o{ ts_operation : ""
  tr_trip ||--o{ ts_operation : "road fees"
  sm_list ||--o{ sm_campaign : ""
  sm_campaign ||--o{ sm_message : ""
```

Row volumes to size for (one medium company, 10 branches): 60 trips/day, 2 000 tickets/day, 300 parcels/day, 30 000 SMS/month → ~750 k tickets/year. Partition `tk_ticket`, `sm_message` and `audit_event` by year (§16.4).

---

## 5. Tables — Settings

### 5.1 `bk_settings` — Paramétrage (1 row per company, versioned)

| Column | Type | Default | UI (section · label) | Rule |
|---|---|---|---|---|
| `ticket_number_format` | varchar(30) | `%a%n/%y` | Numérotation · Format n° billet | must contain `%n` |
| `ticket_number_size` | smallint | 5 | Taille n° billet | 3–10 |
| `baggage_number_format` / `_size` | | `%a%n/%y` / 5 | Format n° bagage | |
| `parcel_number_format` / `_size` | | `%a%n/%y` / 5 | Format n° colis | |
| `trip_number_format` / `_size` | | `%a%n/%y` / 4 | Format n° voyage | |
| `customer_number_format` / `_size` | | `CLT-%n` / 6 | Format n° client | |
| `session_number_format` / `_size` | | `SESS%n/%y` / 3 | Format n° session | |
| `explanation_number_format` / `_size` | | `DEM%n/%y` / 3 | Format n° demande | |
| `loyalty_enabled` | boolean | true | Fidélité · Programme de fidélité | |
| `points_one_way` | smallint | 2 | Points par aller simple | ≥ 0 |
| `points_return` | smallint | 5 | Points par aller-retour | ≥ 0 |
| `points_for_gift` | smallint | 100 | Points pour un cadeau | > 0 |
| `gift_label` | varchar(120) | Billet aller simple offert | Cadeau offert | |
| `archiving_enabled` | boolean | true | Archivage | |
| `archive_days_trip` / `_ticket` / `_baggage` / `_parcel` | smallint | 90/90/90/180 | Délais (jours) | ≥ 7 |
| `gl_ticket_revenue` | varchar(20) | 7061 | Comptes · Recette billets | must exist in G-Accounting |
| `gl_baggage_revenue` | varchar(20) | 7062 | Recette bagages | |
| `gl_parcel_revenue` | varchar(20) | 7063 | Recette colis | |
| `gl_third_party_revenue` | varchar(20) | 4011 | Recette brute tiers | |
| `gl_commission` | varchar(20) | 6324 | Commission | |
| `gl_retention` | varchar(20) | 7068 | Retenue | |
| `gl_cash_surplus` | varchar(20) | 7581 | Excédent de caisse | |
| `gl_cash_shortage` | varchar(20) | 6581 | Manquant de caisse | |
| `label_session_open` / `label_session_close` | varchar(80) | Ouverture / Fermeture de caisse | Caisse · Libellés | |
| `cash_surplus_tolerance` | numeric(14,0) | 2000 | Excédent toléré | ≥ 0 |
| `cash_shortage_tolerance` | numeric(14,0) | 2000 | Manquant toléré | ≥ 0 |
| `explanation_due_hours` | smallint | 48 | Délai de réponse (h) | 1–720 |
| `max_pending_explanations` | smallint | 3 | Demandes max avant blocage | ≥ 1 |
| `subject_surplus` / `subject_shortage` | varchar(120) | Excédent / Manquant de caisse | Objets | |
| `auto_print_ticket` | boolean | true | Vente · Impression automatique | default of the POS toggle |
| `auto_sms` | boolean | false | SMS automatique | master switch for automatic SMS |
| `late_tolerance_minutes` | smallint | 15 | Retard toléré | |
| `release_unpaid_minutes` | smallint | 30 | Libération des sièges non payés (min avant départ) | |
| `unpaid_reservations_per_trip` | smallint | 5 | Réservations sans paiement par voyage | default of `tr_trip.reservations_allowed` |
| `default_transit_fee` | numeric(14,0) | 500 | Frais de transit par défaut | |
| `free_baggage_kg` | smallint | 20 | Franchise bagage (kg) | |
| `predeparture_check_required` | boolean | true | Contrôle avant départ obligatoire | §14.6 |
| `courier_vat_rate` | numeric(6,3) | 19.250 | Taux de TVA messagerie | used by the tax report; to confirm with tax adviser |
| `parcel_storage_fee_after_days` | smallint null | 7 | (open point §16.5) | |

Unique `(company_id)`. Every save writes a `bk_settings_history` row (full JSON snapshot, user, timestamp) — the POS caches settings and reloads on `settings.version` change.

### 5.2 Number sequences

Numbers come from `core_number_sequence(company, branch, key, year, last_value)` (Administration §5.6) with `SELECT … FOR UPDATE`. Keys: `ticket`, `baggage`, `parcel`, `trip`, `customer`, `session`, `explanation`, `op_expense`, `op_receipt`, `op_transfer`. Formatting per Appendix C. Changing "Dernier n°" in settings updates `last_value` and is refused if lower than the highest existing number.

### 5.3 `bk_fare_class` — Catégories tarifaires

`code` varchar(20) unique, `label` varchar(80), `active`. Seed: `CLASS` Classique, `VIP` VIP. PROTECT from `nw_fare`, `tr_trip`, `nw_schedule_slot`.

### 5.4 `bk_parcel_nature` — Natures des colis

`code`, `label`, `active`. Seed: DOC Documents, ALIM Denrées alimentaires, ELEC Électronique, VET Vêtements, FRAG Fragile.

### 5.5 `bk_parcel_type` — Types de colis et bagages

| Column | Type | Rule |
|---|---|---|
| `code` | varchar(20) | unique |
| `label` | varchar(120) | |
| `applies_to` | enum `ALL`,`PARCEL`,`BAGGAGE` | UI "Tous / Colis / Bagage" |
| `min_price`, `max_price` | numeric(14,0) | `min ≤ max` (CHECK) |
| `is_default` | boolean | at most one default per `applies_to` family (partial unique index on `(company_id, applies_to) WHERE is_default`) |
| `price_editable` | boolean | if false, price = `min_price` |
| `description` | text | |
| `active` | boolean | |

### 5.6 `bk_cash_operation_type` — Types d'opération

| Column | Type | Rule |
|---|---|---|
| `kind` | enum `EXPENSE`,`RECEIPT` | UI Dépense / Recette |
| `group` | enum `TRIP`,`BRANCH`,`VEHICLE`,`COURIER`,`REFUND` | UI Voyage / Agence / Véhicule / Messagerie / Remboursement |
| `code` | varchar(20) | unique per `(company, group)` |
| `label` | varchar(120) | |
| `gl_account` | varchar(20) | |
| `default_amount` | numeric(14,0) null | proposed in the form |
| `receipt_required` | boolean | validation needs an attachment (§14.12) |
| `active` | boolean | |

System types (seeded, `is_system=true`, not deletable): road-fee types (CARBU, RATION, RABAT, PEAGE, AUTRE), refunds (REMBRES, REMBCOL, REMBBAG), `CASH_SURPLUS`, `CASH_SHORTAGE`.

---

## 6. Tables — Network, fleet and crew

### 6.1 `bk_station` — Stations

| Column | Type | Rule |
|---|---|---|
| `branch_id` | FK | agency responsible for the station |
| `code` | varchar(20) | unique |
| `label` | varchar(120) | "Bertoua (gare Makok)" |
| `latitude`, `longitude` | numeric(9,6) | CHECK ranges ±90 / ±180 |
| `address` | text | |
| `active` | boolean | |

### 6.2 `bk_seat_map` — Plans des bus

| Column | Type | Rule |
|---|---|---|
| `code` | varchar(20) | unique |
| `label` | varchar(120) | |
| `layout` | jsonb | `[["C","_","_","P"],["1","2","_","3"],…]` — cells: seat number (string of digits), `_` aisle, `C` driver, `P` door, `.` empty |
| `seats_count` | smallint | computed on save |
| `active` | boolean | |

Validation (server): rectangular grid ≤ 20 × 8; ≥ 1 seat; seat numbers unique and contiguous 1..n in reading order (the editor renumbers automatically; the API renumbers too and returns the normalised layout). Legacy "Numéro des sièges" (comma list) is migrated to a 4-column layout (§16.3).

### 6.3 `fl_partner` — Partenaires

| Column | Type | Rule |
|---|---|---|
| `code` | varchar(20) | unique |
| `label` | varchar(160) | |
| `kind` | enum `PERSON`,`COMPANY` | Physique / Morale |
| `gl_account` | varchar(20) | |
| `retention_rate` | numeric(6,3) | default commission when no rule matches |
| `balance` | numeric(14,0) | maintained by services (§14.13); read-only in API |
| `po_box`, `phone`, `email`, `tax_id` (NIU), `trade_register` (RCCM), `address` | | |
| `is_own_fleet` | boolean | the company itself (TEC) — no commission, no payout |

### 6.4 `fl_vehicle` — Véhicules

| Column | Type | Rule |
|---|---|---|
| `plate` | varchar(20) | unique, upper-case |
| `name`, `brand` | varchar(80) | |
| `kind` | enum `STANDARD`,`VIP`,`MINIBUS`,`TRUCK` | |
| `fuel` | enum `DIESEL`,`PETROL` | |
| `tank_litres` | smallint | |
| `partner_id` | FK `fl_partner` PROTECT | owner |
| `seat_map_id` | FK `bk_seat_map` PROTECT | |
| `retention_rate` | numeric(6,3) null | overrides partner rate |
| `status` | enum `IN_SERVICE`,`OUT_OF_SERVICE` | |
| `out_of_service_reason` | text | |
| `odometer_km` | integer null | |

### 6.5 `fl_vehicle_document` — Documents

| Column | Type | Rule |
|---|---|---|
| `vehicle_id` | FK CASCADE | |
| `kind` | enum `REGISTRATION`,`INSURANCE`,`INSPECTION`,`BLUE_CARD`,`PATENT`,`TRANSPORT_LICENCE` | Carte grise, Assurance, Visite technique, Carte bleue, Patente, Licence |
| `number` | varchar(40) | |
| `issued_on`, `expires_on` | date | `expires_on > issued_on`; null = permanent |
| `attachment_id` | FK `core_attachment` null | |

Derived `state` (view / property): `PERMANENT` if no expiry, `EXPIRED` if `< today`, `TO_RENEW` if `< today + 30 d`, else `VALID`. **Mandatory documents:** REGISTRATION, INSURANCE, INSPECTION — an expired one makes the vehicle non-assignable and blocks departure (§14.5, §14.6).

### 6.6 `fl_breakdown` — Pannes

`vehicle_id`, `diagnosed_on` date, `fixed_on` date null (`≥ diagnosed_on`), `status` enum `OPEN`,`FIXED`, `description` text, `cost_operation_id` FK `ts_operation` null. Transition `fix` sets `fixed_on = today` if empty.

### 6.7 `fl_crew_member` — Personnels navigants

`name`, `sex`, `role` enum `DRIVER`,`ATTENDANT`,`COURIER` (Chauffeur, Convoyeur, Moto boy), `phone`, `id_number`, `licence_number` (required for DRIVER), `status` enum `ACTIVE`,`INACTIVE`, `address`, `hr_person_id` FK null.

### 6.8 `nw_route` + `nw_route_stop` — Trajets

`nw_route`: `code` unique, `label`, `distance_km` smallint, `from_station_id`, `to_station_id` (≠), `active`.
`nw_route_stop`: `route_id`, `station_id`, `position` smallint; unique `(route_id, station_id)` and `(route_id, position)`; a stop cannot be the from/to station. Sellable destinations of a route = stops (in order) + final station.

---

## 7. Tables — Pricing and rules

### 7.1 `nw_fare` — Tarification

| Column | Type | Rule |
|---|---|---|
| `route_id` | FK | |
| `from_station_id`, `to_station_id` | FK | `to_station` ∈ stops ∪ {final}; `from` defaults to route origin |
| `fare_class_id` | FK | |
| `trip_type` | enum `ONE_WAY`,`RETURN` | |
| `price` | numeric(14,0) | > 0, **VAT included** |
| `vat_rate` | numeric(6,3) | default 0 |
| `transit_fee` | numeric(14,0) | ≥ 0, added when destination is an intermediate stop |
| `active` | boolean | |
| `valid_from`, `valid_to` | date null | price changes are new rows (history kept) |

Partial unique index `(company_id, route_id, from_station_id, to_station_id, fare_class_id, trip_type) WHERE active AND valid_to IS NULL`.

### 7.2 `nw_commission_rule` — Commissions

| Column | Type |
|---|---|
| `route_id`, `from_station_id`, `to_station_id`, `fare_class_id`, `partner_id`, `seat_map_id`, `vehicle_id`, `vehicle_brand`, `vehicle_kind` | all nullable (null = "Tous") |
| `priority` | smallint ≥ 1 (1 = strongest) |
| `rate` | numeric(6,3) 0–100 |
| `active` | boolean |

### 7.3 `nw_road_fee_rule` — Frais de route

Same criteria columns as 7.2, plus `fee_type_id` FK `bk_cash_operation_type` (group TRIP, kind EXPENSE), `amount` numeric(14,0), `priority`, `active`. Selection algorithm §14.4.

### 7.4 `nw_schedule_slot` (+ `nw_schedule_slot_crew`) — Planification

| Column | Type | Rule |
|---|---|---|
| `route_id`, `fare_class_id`, `seat_map_id` | FK | |
| `vehicle_id` | FK null | "À affecter" |
| `weekdays` | smallint[] | ISO 1–7, non-empty |
| `departs_at`, `arrives_at` | time | `arrives_at ≤ departs_at` ⇒ arrival next day |
| `status` | enum `ACTIVE`,`INACTIVE` | |
| crew | M2M `fl_crew_member` | |

---

## 8. Tables — Trips

### 8.1 `tr_trip` — Voyages

| Column | Type | Rule / UI |
|---|---|---|
| `number` | varchar(30) | unique per company, `trip` sequence (BTA1068/26) |
| `code` | varchar(30) | auto `HHhMM + to_station + DDMMYY (+VIP)`, editable, e.g. `07H00YDE181126` |
| `route_id`, `fare_class_id` | FK PROTECT | |
| `schedule_slot_id` | FK null | set when generated |
| `vehicle_id` | FK null | |
| `seat_map_snapshot` | jsonb | copy of the seat map at creation (or when the vehicle changes before any sale) |
| `seats_count` | smallint | from snapshot |
| `departs_at`, `arrives_at` | timestamptz | `arrives_at > departs_at` |
| `status` | enum `WAITING`,`LATE`,`STARTED`,`SUSPENDED`,`ARRIVED`,`CANCELLED` | En attente, En retard, Démarré, Suspendu, Arrivé, Annulé |
| `status_mode` | enum `AUTO`,`MANUAL` | §14.3 |
| `road_fee_mode` | enum `AUTO`,`MANUAL` | |
| `road_fee_treasury_id` | FK `ts_treasury` null | required if AUTO |
| `seats_on_sale` | smallint | ≤ `seats_count − seats_blocked` |
| `reservations_allowed` | smallint | unpaid reservation quota |
| `seats_blocked` | smallint | highest seat numbers are blocked |
| `seat_assignment` | enum `MANUAL`,`AUTO` | |
| `retention_rate` | numeric(6,3) null | snapshot from vehicle at assignment |
| `delay_minutes` | smallint null, `delay_reason` text | set by "Mettre en retard" |
| `suspension_reason`, `cancellation_reason` | text | |
| `started_at`, `arrived_at`, `cancelled_at` | timestamptz null | actual times |
| `sales_closed` | boolean | true once started |

Indexes: `(company_id, departs_at)`, `(route_id, fare_class_id, departs_at)` unique where not cancelled (idempotent generation), `(vehicle_id, departs_at)`.
Exclusion constraint (btree_gist) to forbid overlapping trips of the same vehicle: `EXCLUDE USING gist (vehicle_id WITH =, tstzrange(departs_at, arrives_at) WITH &&) WHERE (status NOT IN ('CANCELLED','ARRIVED') AND vehicle_id IS NOT NULL)`. Same for crew via `tr_trip_crew` (checked in service; a DB trigger optional).

### 8.2 `tr_trip_crew`

`trip_id`, `crew_member_id`, `role` (copied), unique `(trip_id, crew_member_id)`.

### 8.3 `tr_predeparture_check` — Contrôle avant départ

| Column | Type | Rule |
|---|---|---|
| `trip_id` | FK | many per trip; **the last one prevails** |
| `items` | jsonb | `{ "alcool": "Non", "Carte grise": "Valide", "fprin": "Bon", … }` — 29 items (§14.6) |
| `verdict` | enum `COMPLIANT`,`NON_COMPLIANT` | computed server-side from items + documents + vehicle |
| `blocking_items` | text[] | |
| `warning_items` | text[] | |
| `checked_by_id` | FK user | |
| `checked_at` | timestamptz | |

### 8.4 `tr_trip_event`

Free journal of operational events not covered by status (transfer in/out, seats released, no-shows declared): `trip_id`, `kind`, `payload jsonb`, `user`, `at`. Feeds the trip "Historique" alongside `audit_event`.

---

## 9. Tables — Ticketing and loyalty

### 9.1 `tk_customer` — Clients fidèles

| Column | Type | Rule |
|---|---|---|
| `code` | varchar(20) | `customer` sequence (CLT-178161) |
| `name` | varchar(160) | upper-case |
| `phone` | varchar(20) | **unique per company** — identifies the customer at the POS |
| `title` | enum `MR`,`MRS` | |
| `id_type` | enum `CNI`,`PASSPORT`,`RESIDENCE`,`CNI_RECEIPT`,`STUDENT`,`CHILD`,`LOSS_CERT`,`NONE` | |
| `id_number`, `birth_date`, `email` | | |
| `points` | integer ≥ 0 | maintained from `tk_loyalty_move` |
| `last_gift_on` | date null | |
| `sms_opt_out` | boolean | honoured by manual campaigns |

### 9.2 `tk_loyalty_move`

`customer_id`, `ticket_id` null, `points` (signed), `reason` enum `TICKET`,`TICKET_CANCELLED`,`GIFT`,`RESET`,`ADJUST`, `note`, `user`, `at`. `tk_customer.points = Σ points` (updated in the same transaction; nightly check job).

### 9.3 `tk_ticket` — Billets

| Column | Type | Rule |
|---|---|---|
| `number` | varchar(30) | `ticket` sequence, unique (BTA27707/26) |
| `trip_id` | FK PROTECT | |
| `seat_number` | smallint | 1..seats_count, not blocked |
| `customer_id` | FK null | |
| `passenger_name` | varchar(160) | required |
| `phone`, `id_type`, `id_number` | | |
| `from_station_id`, `to_station_id` | FK | `to_station` ∈ sellable destinations of the route |
| `fare_class_id` | FK | = trip class |
| `trip_type` | enum `ONE_WAY`,`RETURN` | |
| `return_of_id` | FK self null | RETURN: the return leg ticket points to the outbound |
| `fare_id` | FK `nw_fare` | snapshot reference |
| `fare_amount`, `transit_fee`, `amount` | numeric(14,0) | `amount = fare + transit` (0 if GIFT) |
| `vat_rate` | numeric(6,3) | snapshot |
| `paid_amount` | numeric(14,0) | = advance; `0 ≤ paid ≤ amount` |
| `refunded_amount` | numeric(14,0) | |
| `payment_mode` | enum `CASH`,`MOMO`,`OM`,`TRANSFER`,`GIFT`,`NONE` | UI Espèces, Mobile Money, Virement, Gratuit |
| `payment_ref` | varchar(60) null | Mobile Money transaction id |
| `cash_session_id` | FK `ts_cash_session` | required when `paid_amount > 0` |
| `status` | enum `RESERVED`,`PAID`,`BOARDED`,`NO_SHOW`,`CANCELLED`,`REFUNDED` | Réservé, Payé, Embarqué, Non-partant, Annulé, Remboursé |
| `is_late` | boolean | "Mettre en retard" (retardataire) |
| `cancellation_reason` | varchar(60) | Demande du voyageur, Voyage annulé, Erreur de saisie, Double vente, Libération automatique |
| `penalty_amount` | numeric(14,0) | §14.8 |
| `points` | smallint | snapshot of points earned |
| `sold_at` | timestamptz | |
| `observation` | text | |

**Seat uniqueness:** `CREATE UNIQUE INDEX tk_ticket_seat_live ON tk_ticket(trip_id, seat_number) WHERE status IN ('RESERVED','PAID','BOARDED','NO_SHOW');`
Other indexes: `(trip_id, status)`, `(cash_session_id)`, `(phone)`, `(sold_at)`, trigram on `passenger_name`.

### 9.4 `tk_payment` — payment ledger

Every money movement on a ticket is a row: `ticket_id`, `cash_session_id` null, `treasury_id`, `kind` enum `PAYMENT`,`REFUND`,`PENALTY`, `amount` (signed), `mode`, `reference`, `user`, `at`. `tk_ticket.paid_amount = Σ PAYMENT`, `refunded_amount = −Σ REFUND`. Session totals sum this table (a reservation advanced in one session and settled in another is counted in each for its part). The same pattern applies to baggage and parcels (`cr_payment`, columns identical with `baggage_id` / `parcel_id`).

### 9.5 `tk_seat_hold` — seat locking during sale

`trip_id`, `seat_number`, `user_id`, `pos_id` (client uuid), `expires_at` (now + 2 min). Unique `(trip_id, seat_number)`. Created when the cashier clicks a seat (`POST /trips/{id}/holds/`), refreshed every 30 s by the POS, deleted on sale/cancel/expiry (job every 30 s). A seat with a hold by another POS is shown as taken and refused at sale.

---

## 10. Tables — Baggage and parcels

### 10.1 `cr_baggage` — Bagages

| Column | Type | Rule |
|---|---|---|
| `number` | varchar(30) | `baggage` sequence |
| `trip_id` | FK | trip must be WAITING/LATE at registration |
| `ticket_id` | FK null | passenger ticket on the same trip |
| `owner_name`, `phone` | | required |
| `type_id` | FK `bk_parcel_type` (applies_to ∈ ALL, BAGGAGE) | |
| `count` | smallint ≥ 1 | |
| `declared_value` | numeric(14,0) | |
| `price` | numeric(14,0) | §14.10 |
| `description` | varchar(200) | |
| `payment_mode`, `cash_session_id` | | as tickets |
| `status` | enum `REGISTERED`,`LOADED`,`ARRIVED`,`WITHDRAWN`,`CANCELLED` | Enregistré, Chargé, Arrivé, Retiré, Annulé |
| `withdrawn_at`, `withdrawn_by_id_number` | | |

### 10.2 `cr_parcel` — Colis

| Column | Type | Rule |
|---|---|---|
| `number` | varchar(30) | `parcel` sequence |
| `route_id` | FK | |
| `to_station_id` | FK | ∈ sellable destinations of route |
| `type_id` | FK (applies_to ∈ ALL, PARCEL) | |
| `nature_id` | FK | |
| `sender_name`, `sender_phone`, `sender_id_number` | | name + phone required |
| `recipient_name`, `recipient_phone`, `recipient_id_number` | | name + phone required; id number filled at delivery |
| `count` | smallint ≥ 1 | |
| `declared_value` | numeric(14,0) | |
| `weight`, `weight_unit`, `weight_kg` | | |
| `description` (required), `content` | | |
| `price` | numeric(14,0) | §14.11, within type range |
| `payment_mode` | enum `CASH`,`MOMO`,`OM`,`TRANSFER`,`ON_ARRIVAL` | |
| `cash_session_id` | FK null | origin session (or destination session for ON_ARRIVAL, set at delivery) |
| `trip_id` | FK null | set by shipping |
| `received_count`, `lost_count`, `damaged_count` | smallint | at reception; sum = `count` |
| `status` | enum `REGISTERED`,`SHIPPED`,`RECEIVED`,`DELIVERED`,`CANCELLED`,`LOST`,`DAMAGED` | Enregistré, Expédié, Reçu, Livré, Annulé, Perdu, Endommagé |
| `received_at`, `delivered_at` | timestamptz | |
| `delivered_to_id_number` | varchar(40) | |
| `storage_fee` | numeric(14,0) | §16.5 |

### 10.3 `cr_parcel_event`

`parcel_id`, `kind` enum `REGISTERED`,`SHIPPED`,`UNLOADED`,`TRANSFERRED`,`RECEIVED`,`DELIVERED`,`CANCELLED`,`INCIDENT`, `trip_id`, `branch_id`, `note`, `user`, `at`. Feeds "Suivi du colis" and the public tracking endpoint (§15.9).

---

## 11. Tables — Treasury

### 11.1 `ts_treasury` — Caisses et banques

| Column | Type | Rule |
|---|---|---|
| `kind` | enum `CASH`,`BANK`,`MOBILE_MONEY` | |
| `code` | varchar(20) | unique |
| `label` | varchar(120) | |
| `branch_id` | FK | |
| `flags` | text[] | legacy flags: `MAIN`, `COUNTER`, `BRANCH`, `THIRD_PARTY`, `DEPOSIT`, `WITHDRAWAL`, `EXPENSE`, `RECEIPT` — UI "Nature" |
| `gl_account` | varchar(20) | |
| `currency_id` | FK | XAF |
| `min_balance` | numeric(14,0) | expenses refused below |
| `balance` | numeric(14,0) | maintained by services; reconciled nightly from operations + sessions |
| `partner_id` | FK null | third-party treasury |
| bank fields | | `bank_code`, `agency_code`, `account_number`, `rib_key`, `swift`, `iban` (RIB 23 chars CEMAC check), `merchant_number` for Mobile Money |
| `active`, `is_deleted` | | "Masquer", "Corbeille" |

`ts_treasury_manager(treasury_id, user_id)` — only managers open sessions / record operations on it ("Gestionnaires").

### 11.2 `ts_cash_session` — Journaux de vente

| Column | Type | Rule |
|---|---|---|
| `number` | varchar(30) | `session` sequence (SESS302/26) |
| `treasury_id` | FK (kind CASH) | |
| `cashier_id` | FK user | |
| `opened_at`, `opening_float` | | |
| `closed_at` | timestamptz null | Fermeture (cashier) |
| `settled_at`, `settled_by_id` | | Clôture (supervisor) |
| `total_tickets`, `total_baggage`, `total_parcels`, `total_expenses` | numeric(14,0) | frozen at closing |
| `theoretical_balance` | numeric(14,0) | frozen at closing |
| `counted_balance` | numeric(14,0) | |
| `gap` | numeric(14,0) | counted − theoretical |
| `surplus_tolerance`, `shortage_tolerance` | numeric(14,0) | snapshot of settings |
| `transfer_to_id` | FK `ts_treasury` null | |
| `status` | enum `OPEN`,`CLOSED`,`SETTLED` | Ouverte, Fermée, Clôturée |
| `observation` | text | |
| `reopen_count` | smallint | |

Constraints: partial unique `(treasury_id) WHERE status='OPEN'`; partial unique `(cashier_id) WHERE status='OPEN'`.

### 11.3 `ts_cash_count_line`

`session_id`, `denomination` enum (`B10000`,`B5000`,`B2000`,`B1000`,`B500`,`P500`,`P100`,`P50`,`P25`,`VOUCHER`,`FOREIGN`,`DIGITAL`,`OTHER`), `quantity` (bills/coins) or `amount` (other values), `subtotal`. Sum = `counted_balance`.

### 11.4 `ts_explanation_request` — Demandes d'explication

`number` (DEM015/26), `session_id` FK null, `treasury_id`, `requested_on`, `due_hours`, `subject`, `body`, `answer`, `answered_on`, `status` enum `PENDING`,`ANSWERED`,`FILED` (En attente, Répondue, Classée), `addressed_to_id` (cashier).

### 11.5 `ts_operation` — Opérations (unified journal)

| Column | Type | Rule |
|---|---|---|
| `number` | varchar(20) | EXP-NNNN / REC-NNNN / TRF-NNNN |
| `kind` | enum `EXPENSE`,`RECEIPT`,`TRANSFER` | |
| `group` | enum `VEHICLE`,`BRANCH`,`COURIER`,`TRIP`,`REFUND`,`TRANSFER` | UI filter: Tiers, Agence, Messagerie, Frais de route, Remboursement, Transfert |
| `type_id` | FK `bk_cash_operation_type` null | null for transfers |
| `treasury_id` | FK | "Trésorerie (−)" (or the receiving one for receipts) |
| `counter_treasury_id` | FK null | "Trésorerie (+)" for transfers; ≠ treasury, same currency |
| `vehicle_id`, `trip_id`, `partner_id` | FK null | partner derived from vehicle for group VEHICLE |
| `cash_session_id` | FK null | when recorded at a counter during a session |
| `date` | date | |
| `amount` | numeric(14,0) > 0 | |
| `vat_amount` | numeric(14,0) | |
| `label`, `detail` | | |
| `attachment_id` | FK null | |
| `source` | enum `MANUAL`,`ROAD_FEE_AUTO`,`REFUND`,`CASH_GAP`,`SESSION_TRANSFER` | |
| `source_ref` | varchar(60) | e.g. ticket number |
| `status` | enum `DRAFT`,`VALIDATED`,`INVALIDATED` | Brouillon, Validée, Invalidée |
| `validated_at/by`, `invalidated_at/by`, `invalidation_reason` | | |
| `reversal_of_id` | FK self null | invalidation creates a mirror row (accounting) |

---

## 12. Tables — Communication (SMS)

| Table | Columns |
|---|---|
| `sm_account` | `provider` (aggregator key), `sender_id` (≤ 11 chars, "TEC"), `api_credentials` (encrypted, Administration secret store), `balance` integer (SMS units), `cost_per_sms` numeric |
| `sm_topup` | `account_id`, `at`, `balance_before`, `quantity`, `balance_after`, `amount_paid`, `reference` |
| `sm_template` | `code` unique, `label`, `active`, `auto_event` enum `NONE`,`NEW_TICKET`,`NEW_BAGGAGE`,`NEW_PARCEL`,`PARCEL_RECEIVED`,`TRIP_LATE`,`TRIP_CANCELLED` (partial unique per event where active), `body` text (variables Appendix C) |
| `sm_list` | `type` enum `CREW`,`CUSTOMERS`,`TICKETS`,`SENDERS`,`RECIPIENTS`,`MANUAL`, `code`, `label`, `period_field` enum `NONE`,`CREATED`,`DEPARTURE`,`ARRIVAL`, `date_from`, `date_to`, `filter jsonb` (e.g. `{"min_points":50}`), `active` |
| `sm_list_contact` | `list_id`, `name`, `phone` (MANUAL lists) |
| `sm_campaign` | `list_id` null, `name`, `sender`, `body`, `started_at`, `finished_at`, `total`, `sent`, `failed`, `coef` (segments per message), `status` enum `QUEUED`,`RUNNING`,`DONE`,`FAILED` |
| `sm_message` | `campaign_id` null, `to_phone`, `to_name`, `body`, `segments`, `auto_event`, `source_ref` (ticket/parcel number), `status` enum `QUEUED`,`SENT`,`DELIVERED`,`FAILED` (UI: En file, Envoyé, Échec), `provider_message_id`, `error`, `queued_at`, `sent_at`, `delivered_at` |

---

## 13. State machines

Each transition is a django-fsm `@transition` method calling a service; the API exposes `POST /{collection}/{id}/{action}/`. "Guard" = refused with HTTP 409 and an Appendix B message; the UI shows it in an alert ("… impossible").

### 13.1 Trip (`tr_trip.status`)

```mermaid
stateDiagram-v2
  direction LR
  [*] --> WAITING : create / generate
  WAITING --> LATE : delay (minutes, reason)
  LATE --> WAITING : put back on time
  WAITING --> STARTED : start
  LATE --> STARTED : start
  WAITING --> SUSPENDED : suspend (reason)
  LATE --> SUSPENDED : suspend
  STARTED --> SUSPENDED : suspend (incident en route)
  SUSPENDED --> WAITING : resume
  STARTED --> ARRIVED : arrive
  WAITING --> CANCELLED : cancel (reason)
  LATE --> CANCELLED : cancel
  SUSPENDED --> CANCELLED : cancel
```

| Action (UI) | From | To | Guards | Side effects (same transaction) |
|---|---|---|---|---|
| Mettre en retard | WAITING | LATE | — | `delay_minutes`, `delay_reason`; SMS `TRIP_LATE` to paid passengers if enabled |
| Mettre en attente | LATE, SUSPENDED | WAITING | — | clears delay |
| Démarrer | WAITING, LATE | STARTED | vehicle assigned; vehicle IN_SERVICE; no expired mandatory document; last pre-departure check COMPLIANT (or none and `predeparture_check_required=false`) | `sales_closed=true`; PAID → BOARDED; RESERVED → NO_SHOW; baggage REGISTERED → LOADED; road-fee DRAFT operations → VALIDATED; `started_at` |
| Suspendre | WAITING, LATE, STARTED | SUSPENDED | reason required | parcels / baggage stay attached; transfer becomes possible |
| Terminer (arrivé) | STARTED | ARRIVED | — | baggage LOADED → ARRIVED; parcels remain SHIPPED and appear in destination "Réception"; `arrived_at`; partner balance credited (§14.13) |
| Annuler | WAITING, LATE, SUSPENDED | CANCELLED | reason required | live tickets → CANCELLED (reason "Voyage annulé", no penalty, refundable); parcels SHIPPED → REGISTERED (trip cleared); DRAFT road fees → INVALIDATED; SMS `TRIP_CANCELLED` |

Automatic mode (`status_mode=AUTO`): the ticker (§16.2) applies *start* at `departs_at + late_tolerance` (only if guards pass, otherwise it sets LATE and notifies the station chief) and *arrive* at `arrives_at`. Bulk actions in the list apply the transition to every selected trip that passes its guards and report the skipped ones.

### 13.2 Ticket (`tk_ticket.status`)

| Action (UI) | From | To | Guards / effects |
|---|---|---|---|
| (sale) | — | PAID / RESERVED | §14.7 |
| Encaisser le solde | RESERVED | PAID | open session on the cashier's desk; `paid_amount = amount`; session line |
| Embarquer | PAID | BOARDED | trip WAITING/LATE/STARTED (scan of QR at boarding) |
| Déclarer non-partant | PAID, RESERVED | NO_SHOW | also done automatically at start |
| Annuler le billet | RESERVED, PAID, NO_SHOW | CANCELLED | reason (list); penalty computed (§14.8); loyalty points reversed |
| Rembourser | CANCELLED | REFUNDED | open session; creates `ts_operation` (REFUND, REMBRES) for `paid_amount − penalty`; `refunded_amount` |
| Changer de voyage | RESERVED, PAID, NO_SHOW | same (PAID if was NO_SHOW) | target trip same route & class, WAITING/LATE, free seat; current trip not started; price difference cashed/refunded |
| Mettre en retard | PAID, RESERVED | (flag) | `is_late=true`, seat kept |

### 13.3 Baggage

REGISTERED → LOADED (trip start or manual "Charger") → ARRIVED (trip arrive or manual) → WITHDRAWN ("Remettre", ID number required). REGISTERED → CANCELLED (refund REMBBAG if price > 0).

### 13.4 Parcel

```mermaid
stateDiagram-v2
  direction LR
  [*] --> REGISTERED
  REGISTERED --> SHIPPED : ship (trip)
  SHIPPED --> REGISTERED : unship / trip cancelled
  SHIPPED --> RECEIVED : receive (counts)
  SHIPPED --> LOST : receive all lost / declare lost
  RECEIVED --> DAMAGED : declare damaged
  RECEIVED --> DELIVERED : deliver (ID, payment if ON_ARRIVAL)
  REGISTERED --> CANCELLED : cancel (refund)
```

Guards: ship only into a WAITING/LATE trip whose sellable destinations contain `to_station`; receive only if the trip is ARRIVED (or STARTED with a supervisor override for intermediate stops); deliver only RECEIVED, with an open courier session when `payment_mode=ON_ARRIVAL`.

### 13.5 Cash session

OPEN → CLOSED (cashier count; gap; operations; explanation request) → SETTLED (supervisor "Clôturer"). CLOSED/SETTLED → OPEN ("Rouvrir", privilege `treasury.session.reopen`, reason; reverses the CASH_GAP and SESSION_TRANSFER operations; `reopen_count++`; refused if the desk already has an open session).

### 13.6 Operation

DRAFT → VALIDATED (guards: attachment if type requires it; treasury balance − amount ≥ min_balance for expenses/transfers; treasury active; user is a manager). VALIDATED → INVALIDATED (reason; creates the reversal row; restores balances). DRAFT may be edited/deleted; VALIDATED is read-only.

### 13.7 Explanation request

PENDING → ANSWERED (answer text) → FILED; ANSWERED/FILED → PENDING ("Invalider"). Overdue (now > requested_on + due_hours, still PENDING) → notification to the treasury supervisor.

### 13.8 Vehicle, breakdown, SMS

Vehicle IN_SERVICE ⇄ OUT_OF_SERVICE (reason). Breakdown OPEN → FIXED (sets `fixed_on`), FIXED → OPEN (Invalider). SMS message FAILED → QUEUED ("Renvoyer").

---

## 14. Business rules and algorithms

### 14.1 Sellable destinations and fare lookup

```
destinations(route) = [stop.station for stop in route.stops order by position] + [route.to_station]
fare(route, from, to, class, trip_type, on_date) =
    nw_fare where active and route=route and from_station=from and to_station=to
      and fare_class=class and trip_type=trip_type
      and (valid_from is null or valid_from <= on_date) and (valid_to is null or valid_to >= on_date)
amount = fare.price + (fare.transit_fee if to != route.to_station else 0)
```
No fare ⇒ 422 `FARE_NOT_FOUND` ("Aucun tarif actif pour ce trajet, cette destination et cette classe"). VAT is included: `ht = round(amount / (1 + vat_rate/100))`, `vat = amount − ht`.

### 14.2 Schedule → trip generation (`POST /schedule/generate/`)

Inputs: `route?`, `fare_class?`, `date_from`, `date_to` (≤ 62 days), `status_mode`. For each date and each ACTIVE slot whose `weekdays` contains the ISO weekday: if no non-cancelled trip exists with the same `(route, fare_class, departs_at)`, create it with the slot's seat map snapshot, vehicle, crew, `seats_on_sale = seats_count`, `reservations_allowed = settings.unpaid_reservations_per_trip`, then road fees per §14.4 when `road_fee_mode=AUTO`. Arrival = date + `arrives_at` (+1 day if `arrives_at ≤ departs_at`). Returns `{created, skipped}`; a dry-run (`?preview=1`) returns the counts only (the UI preview). Vehicle conflicts (§8.1 exclusion) leave `vehicle_id` null and return a warning list.

### 14.3 Trip creation / edition

- Number from sequence; code auto `HH'H'MM + to_station.code + DDMMYY (+ 'VIP')` unless provided.
- Arrival default = departure + `round(distance_km / 58 h, 15 min)` (minimum 15 min) — editable.
- Vehicle assignment: IN_SERVICE, no expired mandatory document, no overlap; copies seat map (only if no ticket sold yet; otherwise the new map must have ≥ highest sold seat) and retention rate.
- `seats_on_sale ≤ seats_count − seats_blocked`; reducing below sold seats is refused.
- Editing departure updates the denormalised `departs_at` shown on tickets (computed, not stored) and triggers SMS `TRIP_LATE` if moved later by > tolerance (optional).

### 14.4 Criteria rules (commissions and road fees)

```
match(rule, trip) = rule.active and every non-null criterion equals the trip's value
   (route, from/to station of route, fare_class, vehicle.partner, trip.seat_map, vehicle, vehicle.brand, vehicle.kind)
order by priority asc, number_of_non_null_criteria desc, id asc
commission_rate(trip) = 0 if vehicle.partner.is_own_fleet
                      else first(match(commission rules)).rate
                        ?? trip.retention_rate ?? vehicle.retention_rate ?? partner.retention_rate ?? 0
road_fees(trip) = for each fee_type: first matching road-fee rule (same ordering) → amount
```
On trip creation in AUTO mode, one DRAFT `ts_operation` (group TRIP, source ROAD_FEE_AUTO, treasury = `road_fee_treasury`) per fee type; validated at start.

### 14.5 Trip ledger ("Bilan du voyage", `GET /trips/{id}/ledger/`)

```
tickets_revenue  = Σ paid_amount of tickets not CANCELLED/REFUNDED   (penalties on cancelled tickets are revenue of the day, not of the trip)
baggage_revenue  = Σ price of baggage not CANCELLED
parcel_revenue   = Σ price of parcels carried (trip_id) not CANCELLED
other_receipts   = Σ VALIDATED receipts with trip_id
gross            = tickets + baggage + parcels + other_receipts
road_fees        = Σ VALIDATED (and DRAFT, flagged) expenses with trip_id
rate             = commission_rate(trip)
commission       = round(gross × rate / 100)
own fleet:   result = gross − road_fees
partner:     partner_net = gross − commission − road_fees ; company keeps commission
```

### 14.6 Pre-departure check (`POST /trips/{id}/checks/`)

29 items in 7 sections; the server recomputes the verdict:

| Section | Items (key) | Allowed values (first = OK) | Blocking if not OK |
|---|---|---|---|
| Équipage | alcool, tabac, stup, medic | Non / Oui | yes |
| Documents de bord | Carte grise, Assurance, Visite technique, Carte bleue | Valide / Expiré (pre-filled from `fl_vehicle_document` state) | yes |
| Freins | fstat, fprin, fsec | Bon / Mauvais | yes |
| Roues et outillage | roues (blocking), rsec, cle, cric, cale | Bon/Mauvais, Présent/Absent | roues only |
| Équipements | pharma, outils, triangle | Présent / Absent | no (warning) |
| Feux | froute, fdir (blocking), fpos, fgab | Bon / Mauvais | route + clignotants |
| Habitacle | ceint, pb, retro (blocking), sieges, lun, chev | Bon / Mauvais | ceintures, pare-brise, rétroviseurs |

Plus: no vehicle ⇒ blocking. A document declared "Valide" while the register says expired is overridden to "Expiré" (the register wins). `verdict = COMPLIANT` iff no blocking item. The section/item catalogue lives in `bk_settings.check_catalogue jsonb` so the company can add items (keys immutable once used). "Autoriser et démarrer" = check + start transition in one call (`?start=1`).

### 14.7 Ticket sale (`POST /tickets/`)

Request: `trip`, `seat`, `to_station`, `trip_type`, `passenger{name, phone, id_type, id_number}`, `payment{mode, amount_received?, reference?}`, `reserve` (bool), `print`, `sms`, `hold_id`.

In one transaction (`SELECT … FOR UPDATE` on the trip row):
1. Trip WAITING or LATE and not `sales_closed`; `departs_at > now − late_tolerance`.
2. Seat ∈ 1..seats_count, not blocked, not held by another POS, not taken (unique index is the final guard → 409 `SEAT_TAKEN` "Le siège n vient d'être vendu").
3. Count of live tickets < `seats_on_sale`.
4. Fare §14.1; GIFT mode requires a customer with `points ≥ points_for_gift` (consumes them, §14.9) or privilege `ticketing.free_ticket`.
5. `reserve=true`: count of RESERVED on the trip < `reservations_allowed`; `paid_amount` = advance (may be 0).
6. Paid amount > 0 ⇒ the user's OPEN session on the chosen cash desk (user must be a manager of it) — else 409 `NO_OPEN_SESSION`.
7. Cash: `amount_received ≥ paid_amount` when provided; change returned in the response (not stored).
8. Number from sequence; customer upsert by phone (if loyalty enabled and phone given; creates `CLT-…`); loyalty move `+points` when status PAID (RESERVED earns at payment).
9. Delete the seat hold; audit; SMS `NEW_TICKET` queued if `sms` and template active; realtime push.
Response: ticket + printable HTML/PDF URLs + change.

### 14.8 Cancellation, penalty, refund

Penalty (settings `cancellation_policy jsonb`, default proposal): ≥ 24 h before departure 0 %; < 24 h 10 %; after departure / NO_SHOW 100 % unless reason "Voyage annulé" (0 %). Refund = `paid_amount − penalty`, paid from the refunding cashier's open session (operation REFUND/REMBRES, source_ref = ticket number). Release of unpaid seats (`POST /trips/{id}/release-unpaid/`, also job at `departs_at − release_unpaid_minutes`): RESERVED tickets with `paid_amount < amount` → CANCELLED reason "Libération automatique"; any advance stays refundable.

### 14.9 Loyalty

Earn on PAID (ONE_WAY `points_one_way`, RETURN `points_return`; GIFT tickets earn nothing). Reverse on cancellation. Gift ("Offrir le cadeau"): requires `points ≥ points_for_gift`; move `−points_for_gift`, `last_gift_on = today`; the free ticket is then sold with mode GIFT. Reset: reason required, move `−points`. Customer history = tickets with the same phone.

### 14.10 Baggage pricing

`BAGS` (standard, with a ticket): first piece free within `free_baggage_kg`, extra pieces at 1 000 each (type min/max bound); without a ticket 1 000 per piece. Other types: `max(type.min_price, 1000) × count`, editable within `[min, max]` if `price_editable`. Registration requires a WAITING/LATE trip; a ticket, when given, must be live and on the same trip. Transfers of a passenger carry his baggage.

### 14.11 Parcel pricing and flow

Proposed price (server recomputes, client may override within range if editable):
```
p = type.min_price + max(0, weight_kg − 1) × 200 + declared_value × 1 %
if route.distance_km > 400: p ×= 1.4
price = clamp(round_to_500(p), type.min_price, type.max_price)
```
Coefficients in `bk_settings.parcel_pricing jsonb` (open point §16.5). Ship: dual list = parcels REGISTERED whose `to_station` ∈ destinations(trip.route) and same origin branch; "Tout charger" = bulk. Unship before departure only. Reception at destination branch: `received + lost + damaged = count`; status RECEIVED (or LOST if all lost; DAMAGED if none received and some damaged); SMS `PARCEL_RECEIVED` to recipient. Delivery: search by number / phone / name (barcode-scanner friendly), ID number required, payment at arrival cashed into the courier session of the destination; storage fee after N days (open point). Cancellation only while REGISTERED, refund REMBCOL unless ON_ARRIVAL.

### 14.12 Cash session

- **Open** (`POST /cash-sessions/`): desk active, user manager, no open session on desk or for user, pending explanation requests for the desk < `max_pending_explanations` (else 409 `DESK_BLOCKED`). Opening float recorded; ticket "Ouverture".
- **Live totals** (`GET /cash-sessions/{id}/totals/`): `tickets = Σ paid_amount` (sales and balance payments recorded in this session), `baggage`, `parcels` (excluding ON_ARRIVAL at origin; including ON_ARRIVAL collected at delivery), `expenses = Σ VALIDATED expenses with this session` (refunds included), `theoretical = float + tickets + baggage + parcels − expenses`. Payment lines carry their own `cash_session_id`, so a ticket reserved in session A and paid in session B counts in B (implemented with the payment ledger `tk_payment` / `cr_payment`, §9.4).
- **Close** (`POST /cash-sessions/{id}/close/`): count lines (Appendix: denominations), `counted = Σ`, `gap = counted − theoretical`. If gap ≠ 0 → VALIDATED operation CASH_SURPLUS (receipt, gl surplus) or CASH_SHORTAGE (expense, gl shortage). If `gap > surplus_tolerance` or `−gap > shortage_tolerance` → explanation request (subject from settings, due hours, addressed to cashier). If `transfer_to` given → VALIDATED TRANSFER of `counted` (source SESSION_TRANSFER). Totals frozen. Ticket "Fermeture" printed.
- **Settle** ("Clôturer"): supervisor; session becomes read-only.
- Mobile Money sales do not enter the drawer: they are posted to the Mobile Money treasury (`payment_mode` MOMO/OM) and excluded from `theoretical` (shown separately).

### 14.13 Treasury balances and partners

`balance` changes only through: operation validate/invalidate (expense −, receipt +, transfer −/+), session close transfer, Mobile Money settlement. Expense/transfer refused if `balance − amount < min_balance`. Partner balance: + partner_net at trip arrival (§14.5) for non-own-fleet vehicles; − VALIDATED VEHICLE-group expenses on its vehicles; − payouts (TRANSFER or EXPENSE with `partner_id`, type "Reversement partenaire"). Nightly job recomputes balances from source rows and alerts on drift.

### 14.14 Archiving

Daily: trips ARRIVED/CANCELLED with `arrives_at < today − archive_days_trip` → `is_archived`; same for tickets (by trip), baggage (WITHDRAWN/CANCELLED), parcels (DELIVERED/CANCELLED/LOST). Lists exclude archived rows unless `?archived=1` ("Archives"). Reports always include them.

### 14.15 Dashboard (`GET /dashboard/?date=`)

Departures of the day (trip, time, destination, stops, class, vehicle, sold/on sale, status), KPIs (departures, started, late, passengers, average fill = Σ live / Σ on sale, parcels in transit = SHIPPED+RECEIVED, parcels to ship, open sessions, revenue of the day = tickets paid + baggage + parcels registered today, net of cancellations), 14-day series (revenue, passengers), revenue by route (14 days), alerts (documents expired / expiring 30 d, open breakdowns, pending explanation requests, parcels RECEIVED not delivered, baggage ARRIVED not withdrawn). Cache 60 s per branch; realtime push for the departures table.

### 14.16 SMS

Segments: GSM-7 ≤ 160 → 1, else ⌈len/153⌉ (UCS-2: 70/67). Variables rendered by a strict formatter (unknown variable ⇒ 400 on template save). Sending: balance ≥ Σ segments × coef else 409 `SMS_CREDIT`; phones normalised, duplicates removed, opt-outs skipped (manual campaigns only); messages QUEUED then sent by worker (rate-limited per provider), DLR webhook `POST /sms/webhook/{provider}/` (HMAC-verified) updates status. Dynamic lists resolved at send time (CUSTOMERS with filter, TICKETS by departure period, SENDERS/RECIPIENTS by parcel date, CREW active).

### 14.17 Reports

All reports are SQL views / query services with the filters of the UI (stations, class, partner, vehicle, cash desk, payment mode, status, period, group-by) and return `{columns, rows, totals}`; export CSV (UTF-8 BOM, `;`), XLSX, PDF.

| Report | Source / formula |
|---|---|
| Voyages | trips in period (departure ≤ today) + ledger (§14.5) + fill |
| Billets | tickets by sale date; totals by payment mode |
| Bagages | baggage by registration date |
| Colisage | parcels; average delivery delay = avg(delivered_at − created_at) |
| Recettes | per day: tickets paid, baggage, parcels, other validated receipts |
| Dépenses | validated expenses, totals per group |
| Flux de trésorerie | per treasury: inflows (receipts, transfers in, session sales), outflows, variation, current balance |
| Journaux de vente | sessions with float, sales, theoretical, counted, surplus, shortage |
| État récapitulatif | group by day / route / vehicle / class / cash desk: trips, passengers, tickets, baggage, parcels, road fees, commission, net |
| Analyse financière | per vehicle: partner, trips, km, gross, road fees, vehicle expenses, commission, partner net, company result |
| État fiscal | revenue HT / VAT / TTC per nature (passenger transport by fare VAT rate; courier at `courier_vat_rate`; other receipts), **only validated real transactions**; to reconcile with G-Accounting |

---

## 15. REST API

### 15.1 Conventions

Base `/api/bus/`. JSON, French labels returned in `*_label` fields, enums in English codes. List endpoints: `?search=&status=&ordering=&page=&page_size=&archived=&branch=` → `{count, next, previous, results}`. Errors: `{code, message, fields: {field: [msg]}}` with messages from Appendix B. Writes accept `Idempotency-Key`; PATCH requires `version`. Bulk: `POST /{collection}/bulk/{action}/ {ids:[…], note?}` → `{done:[ids], skipped:[{id, reason}]}`. History: `GET /{collection}/{id}/history/`. Attachments: `POST /{collection}/{id}/attachments/` (multipart, 10 MB, PDF/JPG/PNG).

### 15.2 Configuration

```
GET|PUT  /settings/
CRUD     /stations/   /seat-maps/   /partners/   /vehicles/   /vehicle-documents/   /breakdowns/
CRUD     /crew/   /fare-classes/   /parcel-natures/   /parcel-types/   /routes/ (stops nested)   /fares/
CRUD     /commission-rules/   /road-fee-rules/   /operation-types/
POST     /vehicles/{id}/out-of-service/ {reason}    POST /vehicles/{id}/in-service/
POST     /breakdowns/{id}/fix/    POST /breakdowns/{id}/reopen/
GET      /partners/{id}/statement/?from=&to=          # Relevé du partenaire
GET      /vehicle-documents/?state=EXPIRED|TO_RENEW    # « Expirés »
POST     /seat-maps/{id}/layout/ {layout}               # éditeur graphique → layout normalisé
GET      /rules/preview/?trip=… → {commission_rate, road_fees:{type: amount}, matched_rules}
```

### 15.3 Trips

```
CRUD  /schedule-slots/
POST  /schedule/generate/ {route?, fare_class?, date_from, date_to, status_mode, preview?}
CRUD  /trips/            ?date=&status=&route=&vehicle=
POST  /trips/{id}/delay/ {minutes, reason}   /resume/   /start/   /suspend/ {reason}   /arrive/   /cancel/ {reason}
GET   /trips/{id}/seats/          → layout + [{seat, state: free|held|sold|reserved|blocked, ticket?}]
POST  /trips/{id}/holds/ {seat, pos_id}   DELETE /trips/{id}/holds/{seat}/
GET   /trips/{id}/ledger/         GET /trips/{id}/manifest/?format=pdf
POST  /trips/{id}/transfer/ {target_trip, tickets:[ids], move_baggage_parcels:bool}
GET   /trips/{id}/latecomers/     POST /trips/{id}/latecomers/ {tickets:[ids], action: late|no_show}
POST  /trips/{id}/release-unpaid/
GET|POST /trips/{id}/checks/  (?start=1)
```

### 15.4 Ticketing

```
POST  /tickets/                                  # vente (§14.7)
GET   /tickets/  ?trip=&status=&search=&sold_from=&sold_to=&cash_desk=
GET   /tickets/{id}/print/?format=html|pdf       # Réimprimer
POST  /tickets/{id}/pay/ {mode, cash_desk}   /board/   /no-show/   /cancel/ {reason}   /refund/ {cash_desk}
POST  /tickets/{id}/change-trip/ {target_trip, seat?}
POST  /tickets/bulk/print/ {ids}                 # Imprimer en lot
GET   /tickets/scan/{number}/                    # embarquement par QR
CRUD  /customers/    GET /customers/lookup/?phone=
POST  /customers/{id}/gift/   POST /customers/{id}/reset-points/ {reason}   GET /customers/{id}/trips/
```

### 15.5 Baggage & parcels

```
CRUD  /baggage/   POST /baggage/{id}/load/ /arrive/ /withdraw/ {id_number} /cancel/
GET   /baggage/lookup/?q=           GET /baggage/{id}/label/
CRUD  /parcels/   GET /parcels/price/?route=&to=&type=&weight=&value=
POST  /parcels/ship/ {trip, ids}   POST /parcels/unship/ {ids}   GET /trips/{id}/parcel-manifest/
GET   /parcels/to-receive/?branch=  POST /parcels/{id}/receive/ {received, lost, damaged}   POST /parcels/receive-all/ {ids}
GET   /parcels/lookup/?q=           POST /parcels/{id}/deliver/ {id_number, cash_desk?}
POST  /parcels/{id}/cancel/  /declare-lost/ {note}  /declare-damaged/ {note}
GET   /parcels/{id}/tracking/       GET /parcels/{id}/receipt/
```

### 15.6 Treasury

```
CRUD  /treasuries/?kind=CASH|BANK|MOBILE_MONEY        PUT /treasuries/{id}/managers/ {users}
GET   /my-cash-desks/                                   # caisses dont je suis gestionnaire
POST  /cash-sessions/ {treasury, opening_float}         GET /cash-sessions/?status=&treasury=
GET   /cash-sessions/{id}/totals/   GET /cash-sessions/{id}/journal/?format=pdf
POST  /cash-sessions/{id}/close/ {lines:[{denomination, quantity|amount}], transfer_to?, observation}
POST  /cash-sessions/{id}/settle/   POST /cash-sessions/{id}/reopen/ {reason}
POST  /treasuries/{id}/count/ {lines}                   # Billetage hors session (contrôle)
CRUD  /explanation-requests/  POST /explanation-requests/{id}/answer/ {answer} /file/ /reopen/
CRUD  /operations/ ?group=&kind=&status=&treasury=&date_from=&date_to=
POST  /operations/{id}/validate/   POST /operations/{id}/invalidate/ {reason}
GET   /accounting/export/?from=&to=                      # G-Accounting
```

### 15.7 Communication

```
GET  /sms/account/   POST /sms/account/topups/ {quantity, amount_paid, reference}
CRUD /sms/templates/   CRUD /sms/lists/ (contacts nested)   GET /sms/lists/{id}/preview/ → {count, sample}
POST /sms/send/ {list? | contacts:[{name, phone}], template?, body} → campaign
GET  /sms/messages/?status=&auto=   POST /sms/messages/{id}/retry/
GET  /sms/campaigns/   POST /sms/webhook/{provider}/   (public, HMAC)
```

### 15.8 Reports & dashboard

```
GET /dashboard/?date=
GET /reports/{voyages|reservations|bagages|colis|recettes|depenses|flux|sessions|recap|analyse|fiscal}/?…filters&format=json|csv|xlsx|pdf
```

### 15.9 Public endpoints (optional)

`GET /public/parcels/{number}/?phone_last4=` — tracking for customers (rate-limited, no personal data beyond status timeline). `GET /public/departures/{branch}/` — departures board for a TV screen.

### 15.10 Example payloads

**Sell a ticket**
```json
POST /api/bus/tickets/
Idempotency-Key: 7f3c…
{ "trip": 18842, "seat": 10, "to_station": "YDE", "trip_type": "ONE_WAY",
  "passenger": { "name": "MBALLA CHRISTIAN", "phone": "+237699001122", "id_type": "CNI", "id_number": "112345678" },
  "payment": { "mode": "CASH", "cash_desk": "GUICHET33", "amount_received": 10000 },
  "reserve": false, "print": true, "sms": false }
→ 201 { "id": 902114, "number": "BTA27707/26", "status": "PAID", "amount": 6000, "paid_amount": 6000,
        "change": 4000, "seat": 10, "trip": { "number": "BTA1041/26", "departs_at": "2026-11-18T13:10:00+01:00" },
        "loyalty": { "customer": "CLT-178161", "points": 2 }, "print_url": "/api/bus/tickets/902114/print/?format=html" }
```
**Seat taken**
```json
409 { "code": "SEAT_TAKEN", "message": "Le siège 10 vient d'être vendu. Choisissez-en un autre." }
```
**Close a session**
```json
POST /api/bus/cash-sessions/311/close/
{ "lines": [ {"denomination":"B10000","quantity":42}, {"denomination":"B5000","quantity":18}, {"denomination":"P100","quantity":35} ],
  "transfer_to": "CENTRALE", "observation": "" }
→ 200 { "status": "CLOSED", "theoretical_balance": 516000, "counted_balance": 513500, "gap": -2500,
        "operations": ["EXP-2241","TRF-546"], "explanation_request": "DEM015/26" }
```
**Start blocked by the check**
```json
409 { "code": "CHECK_NON_COMPLIANT", "message": "Le dernier contrôle avant départ est non conforme : Frein principal." }
```

---

## 16. Authorisation, jobs, integrations, non-functional, migration, tests, open points

### 16.1 Privileges (catalogue entries for Administration §6.3)

Module code `BOOKING`. Format `function: privileges`.

| Function | Privileges |
|---|---|
| Paramétrage | Consulter, Modifier |
| Référentiels (stations, plans, partenaires, véhicules, documents, pannes, personnels, catégories, natures, types, trajets, tarifs, commissions, frais de route, types d'opération) | Consulter, Créer, Modifier, Supprimer, Exporter — one function per screen |
| Planification | Consulter, Créer, Modifier, Supprimer, Générer les voyages |
| Voyages | Consulter, Créer, Modifier, Supprimer, Mettre en retard, Démarrer, Suspendre, Terminer, Annuler, Transborder, Libérer les sièges, Voir le bilan, Imprimer le manifeste, Archives |
| Contrôle avant départ | Consulter, Contrôler, Forcer le départ (override, audited) |
| Vente de billets | Vendre, Réserver sans paiement, Billet gratuit, Modifier le prix (none by default) |
| Billets | Consulter, Modifier, Encaisser, Embarquer, Non-partant, Annuler, Rembourser, Changer de voyage, Réimprimer, Imprimer en lot |
| Fidélité | Consulter, Créer, Modifier, Offrir le cadeau, Réinitialiser les points |
| Bagages | Consulter, Créer, Modifier, Charger, Remettre, Annuler |
| Colis | Consulter, Créer, Modifier, Expédier, Réceptionner, Livrer, Annuler, Déclarer perdu/endommagé, Changer le type |
| Ma caisse | Ouvrir, Fermer |
| Journaux de vente | Consulter, Clôturer, Rouvrir |
| Demandes d'explication | Consulter, Créer, Répondre, Classer |
| Opérations | Consulter, Créer, Modifier, Supprimer, Valider, Invalider — per group (Tiers, Agence, Messagerie, Frais de route, Remboursements, Transferts) |
| Caisses et banques | Consulter, Créer, Modifier, Supprimer, Gestionnaires, Billetage |
| Communication | Consulter, Envoyer, Recharger, Modèles, Listes |
| Statistique | one privilege per report + Exporter |

Object-level rules: cash operations only on treasuries where the user is manager; lists filtered by the user's branches; a cashier sees his own sessions unless `Journaux de vente: Consulter` on all.

### 16.2 Background jobs (Celery beat)

| Job | Schedule | Action |
|---|---|---|
| `trips.auto_status` | every minute | AUTO trips: start (guards) / late / arrive (§13.1) |
| `ticketing.expire_holds` | every 30 s | delete expired `tk_seat_hold` |
| `ticketing.release_unpaid` | every minute | trips departing within `release_unpaid_minutes` (§14.8) |
| `fleet.document_alerts` | daily 06:00 | notifications for documents expiring ≤ 30 d / expired; vehicles flagged |
| `treasury.explanation_overdue` | hourly | overdue requests → supervisor notification |
| `treasury.reconcile_balances` | daily 02:00 | recompute treasury & partner balances, report drift |
| `booking.archive` | daily 03:00 | §14.14 |
| `sms.dispatch` / `sms.poll_dlr` | continuous / 5 min | send queue, fetch delivery reports when no webhook |
| `reports.refresh_mv` | every 15 min | refresh materialized views (daily revenue, trip ledger) |
| `accounting.export` | daily 23:30 | push validated operations + sales summary to G-Accounting |

### 16.3 Migration from G-Booking V 2.0.4

| Legacy | Target | Notes |
|---|---|---|
| Paramétrage (formats `%a%n/%y`, sizes, last numbers, codes, caisse) | `bk_settings`, `core_number_sequence` | last numbers per key/year |
| Plan des bus "Numéro des sièges" `1,2,…,n` | `bk_seat_map.layout` | generated rows `[a, b, "_", c]` (2+1) or 2+2 by seat count; to review in the editor |
| Stations, partenaires, véhicules, documents, pannes, personnels | `bk_station`, `fl_*` | statuses mapped |
| Catégories, natures, types de colis, trajets (escales), tarification | `bk_*`, `nw_route(_stop)`, `nw_fare` | duplicate active fares → keep latest, deactivate others |
| Commissions, frais de route (criteria "Tous") | `nw_*_rule` | "Tous" → NULL |
| Planification | `nw_schedule_slot` | one row per day in legacy → merged into `weekdays` |
| Voyages (attente / démarré / arrivé / annulé / suspendu) | `tr_trip` | seat map snapshot from vehicle's map |
| Réservations, Bagages, Colis, Fidélité | `tk_ticket`, `cr_baggage`, `cr_parcel`, `tk_customer` | statuses mapped; payments → `tk_payment` with the legacy session |
| Banques, Caisses, Journaux de vente, Demandes, Opérations (9 screens) | `ts_*` | 9 legacy operation screens → `ts_operation.group` |
| SMS (comptes, prédéfinis, listes, campagnes, historique) | `sm_*` | |
| Data generated by "Mode Expert" (Retraitement / Génération) | **not migrated** | identify and exclude rows created in fictitious mode; reports rebuilt from real transactions only (Appendix D) |

Migration is run per branch, idempotent (`legacy_id` columns), with a reconciliation report (counts and sums per table, per month).

### 16.4 Non-functional requirements

- **Performance:** POS sale ≤ 300 ms p95; seat map ≤ 150 ms; dashboard ≤ 500 ms (cached); reports on one year ≤ 5 s (materialized views `mv_daily_revenue`, `mv_trip_ledger`).
- **Concurrency:** 30 POS on the same trip: row lock on `tr_trip` + unique seat index; holds avoid most conflicts.
- **Resilience at stations:** POS keeps a local queue of sales when offline only if the branch runs a local replica (Administration replication); sequences are allocated per branch (`%a` prefix) so numbers never collide.
- **Partitioning:** `tk_ticket`, `tk_payment`, `sm_message`, `audit_event` by year (declarative partitioning on `created_at`).
- **Security:** PII (phones, ID numbers) visible only with Consulter privileges; ID numbers masked in lists (`1123****78`); SMS credentials encrypted; webhooks HMAC; rate-limits on public endpoints.
- **Printing:** 80 mm thermal template (≤ 72 mm printable), A4 PDF for manifests and reports.
- **Accessibility / i18n:** labels in French, API codes in English; amounts integer XAF.

### 16.5 Open points to validate with the business

1. Cancellation penalty grid (§14.8) and who can waive it.
2. Parcel pricing coefficients and storage fee after N days (§14.11).
3. Is the pre-departure check mandatory on every trip or only on routes > X km?
4. VAT treatment: passenger transport and courier rates to confirm with the tax adviser (settings already parametrable).
5. Partner payout frequency and document (statement → transfer).
6. Mobile Money: direct API collection (MTN MoMo / Orange Money / Campay) at the POS vs. manual reference entry.
7. Return tickets: open-date return or return trip chosen at sale.
8. Child fares and seat-less infants (new fare class or discount rule).

### 16.6 Tests (minimum)

- Unit: fare lookup (stop vs final, validity dates), rule selection (priority, specificity, own fleet), parcel and baggage pricing, segments count, session totals with split payments, check verdict.
- Integration: concurrent sale of the same seat (one 201, one 409); reservation quota; start guards (vehicle, documents, check); start/arrive side effects; cancellation cascade; transfer with baggage/parcels; parcel ship → receive → deliver with ON_ARRIVAL payment; session close with gap above tolerance (operation + explanation request + transfer); reopen reverses operations; operation invalidate reverses balances; generation idempotence.
- Contract: every screen of the prototype mapped in Appendix A has an API test.
- Migration: reconciliation totals equal legacy totals per month (real data only).

---

## Appendix A — Screen → API → Tables matrix

| Menu | Screen (prototype file) | Endpoints | Tables |
|---|---|---|---|
| Tableau de bord | Tableau de bord (`tableau-des-departs`) | `/dashboard/` | trips, tickets, baggage, parcels, sessions, documents, breakdowns, explanation requests |
| Configuration | Paramétrage (`parametres-de-la-gare`) | `/settings/` | `bk_settings`, `core_number_sequence` |
| | Plans des bus (`plans-de-salle-des-bus`) | `/seat-maps/`, `/seat-maps/{id}/layout/` | `bk_seat_map` |
| | Stations (`stations-et-gares`) | `/stations/` | `bk_station` |
| | Partenaires (`proprietaires-de-vehicules`) | `/partners/`, `/partners/{id}/statement/` | `fl_partner` |
| | Véhicules (`flotte-de-vehicules`) | `/vehicles/` + transitions | `fl_vehicle` |
| | Documents (`documents-des-vehicules`) | `/vehicle-documents/` | `fl_vehicle_document` |
| | Pannes (`pannes-et-maintenance`) | `/breakdowns/` + fix/reopen | `fl_breakdown` |
| | Personnels navigants (`chauffeurs-et-convoyeurs`) | `/crew/` | `fl_crew_member` |
| | Catégories tarifaires | `/fare-classes/` | `bk_fare_class` |
| | Natures des colis | `/parcel-natures/` | `bk_parcel_nature` |
| | Types de colis et bagages | `/parcel-types/` | `bk_parcel_type` |
| | Trajets (`trajets-et-escales`) | `/routes/` | `nw_route`, `nw_route_stop` |
| | Tarification (`grille-tarifaire`) | `/fares/` | `nw_fare` |
| | Commissions | `/commission-rules/` | `nw_commission_rule` |
| | Frais de route | `/road-fee-rules/` | `nw_road_fee_rule` |
| | Types d'opération | `/operation-types/` | `bk_cash_operation_type` |
| Voyages | Planification (`grille-horaire-hebdomadaire`) | `/schedule-slots/`, `/schedule/generate/` | `nw_schedule_slot` |
| | Voyages (`liste-et-cycle-des-voyages`) | `/trips/` + transitions, ledger, manifest, seats, transfer, latecomers, release-unpaid | `tr_trip`, `tr_trip_crew`, `tr_trip_event`, tickets, `ts_operation` |
| | Contrôle avant départ (`check-list-securite`) | `/trips/{id}/checks/` | `tr_predeparture_check` |
| Billetterie | Vente de billets (`guichet-de-vente`) | `/trips/?date=`, `/trips/{id}/seats/`, holds, `/customers/lookup/`, `POST /tickets/` | `tk_ticket`, `tk_seat_hold`, `tk_payment`, `tk_customer`, `tk_loyalty_move`, `sm_message` |
| | Billets (`gestion-des-billets`) | `/tickets/` + transitions, print, change-trip | `tk_ticket`, `tk_payment`, `ts_operation` |
| | Fidélité (`clients-fideles`) | `/customers/` + gift/reset/trips | `tk_customer`, `tk_loyalty_move` |
| Bagages | Bagages (`bagages-en-soute`) | `/baggage/` + transitions, label | `cr_baggage`, `cr_payment` |
| | Retrait des bagages (`remise-des-bagages`) | `/baggage/lookup/`, withdraw | `cr_baggage` |
| Colisage | Colis (`colis-et-courrier`) | `/parcels/`, price, receipt, tracking | `cr_parcel`, `cr_parcel_event`, `cr_payment` |
| | Expédition (`chargement-des-colis`) | `/parcels/ship/`, unship, parcel-manifest | `cr_parcel` |
| | Réception (`reception-des-colis`) | `/parcels/to-receive/`, receive | `cr_parcel`, `sm_message` |
| | Livraison (`remise-des-colis`) | `/parcels/lookup/`, deliver | `cr_parcel`, `cr_payment` |
| Trésorerie | Ma caisse (`ouverture-et-fermeture-de-caisse`) | `/my-cash-desks/`, `/cash-sessions/` open/totals/close/journal | `ts_cash_session`, `ts_cash_count_line`, `ts_operation`, `ts_explanation_request` |
| | Journaux de vente (`sessions-de-caisse`) | `/cash-sessions/` settle/reopen/journal | `ts_cash_session` |
| | Demandes d'explication | `/explanation-requests/` | `ts_explanation_request` |
| | Opérations (`depenses-recettes-transferts`) | `/operations/` validate/invalidate, attachments | `ts_operation`, `core_attachment` |
| | Caisses et banques / Banques | `/treasuries/`, managers, count | `ts_treasury`, `ts_treasury_manager` |
| Communication | Envoi de SMS | `/sms/send/`, `/sms/lists/{id}/preview/` | `sm_campaign`, `sm_message` |
| | Historique SMS | `/sms/messages/`, retry, `/sms/campaigns/` | `sm_message`, `sm_campaign` |
| | SMS prédéfinis | `/sms/templates/` | `sm_template` |
| | Listes de diffusion | `/sms/lists/` | `sm_list`, `sm_list_contact` |
| | Compte SMS | `/sms/account/`, topups | `sm_account`, `sm_topup` |
| Statistique | 11 reports | `/reports/{name}/` | read models |

---

## Appendix B — Validation and error messages

| Code | HTTP | Message (UI) |
|---|---|---|
| `REQUIRED` | 400 | Ce champ est requis |
| `CODE_EXISTS` | 400 | Ce code existe déjà |
| `PHONE_EXISTS` | 400 | Ce numéro est déjà enregistré |
| `ROUTE_SAME_STATIONS` | 400 | La station d'arrivée doit différer du départ |
| `STOP_IS_ENDPOINT` | 400 | Une escale ne peut pas être le départ ou l'arrivée |
| `TYPE_MIN_MAX` | 400 | Le maximum doit être ≥ au minimum |
| `PRICE_OUT_OF_RANGE` | 400 | Entre {min} et {max} XAF pour ce type |
| `FARE_DUPLICATE` | 400 | Un tarif actif existe déjà pour cette combinaison |
| `FARE_NOT_FOUND` | 422 | Aucun tarif actif pour ce trajet, cette destination et cette classe |
| `DOC_DATES` | 400 | L'expiration doit suivre la délivrance |
| `BREAKDOWN_DATES` | 400 | Le dépannage ne peut précéder le diagnostic |
| `WEEKDAYS_REQUIRED` | 400 | Choisissez au moins un jour |
| `LICENCE_REQUIRED` | 400 | Permis obligatoire pour un chauffeur |
| `SEATMAP_EMPTY` | 400 | Le plan doit contenir au moins un siège |
| `VEHICLE_OUT_OF_SERVICE` | 409 | Véhicule hors service |
| `VEHICLE_DOC_EXPIRED` | 409 | Document expiré : {documents} |
| `VEHICLE_OVERLAP` | 409 | Déjà affecté au voyage {numero} ({heure}) |
| `SEATS_ON_SALE_MAX` | 400 | Maximum {n} places |
| `ARRIVAL_BEFORE_DEPARTURE` | 400 | L'arrivée doit suivre le départ |
| `NO_VEHICLE` | 409 | Affectez un véhicule avant le départ. |
| `CHECK_MISSING` | 409 | Le contrôle avant départ n'a pas été effectué (Voyages › Contrôle avant départ). |
| `CHECK_NON_COMPLIANT` | 409 | Le dernier contrôle avant départ est non conforme : {items}. |
| `TRIP_NOT_OPEN` | 409 | Le voyage est {statut}. |
| `SEAT_TAKEN` | 409 | Le siège {n} vient d'être vendu. Choisissez-en un autre. |
| `SEAT_REQUIRED` | 400 | Choisissez un siège sur le plan. |
| `RESERVATION_QUOTA` | 409 | Le nombre de réservations sans paiement autorisées sur ce départ ({n}) est atteint. |
| `NO_OPEN_SESSION` | 409 | Aucune session ouverte sur la caisse {caisse}. |
| `AMOUNT_RECEIVED_LOW` | 400 | Le montant reçu est inférieur au prix. |
| `CHANGE_NOT_ALLOWED` | 409 | Un billet ne peut être changé qu'avant le départ. |
| `NO_TARGET_TRIP` | 409 | Aucun voyage ne correspond (même trajet, en attente, places libres). |
| `NOT_ENOUGH_SEATS` | 409 | Seulement {n} place(s) libre(s) |
| `GIFT_NOT_REACHED` | 409 | {nom} a {points} point(s) sur {requis} requis. |
| `RECEIVE_COUNTS` | 400 | Reçus + perdus + endommagés doit faire {n} |
| `PARCEL_NOT_READY` | 409 | Pas encore arrivé à destination |
| `ID_REQUIRED` | 400 | N° de pièce de la personne qui retire |
| `DESK_BLOCKED` | 409 | {n} demandes d'explication sont en attente pour cette caisse (maximum {max}). |
| `SESSION_ALREADY_OPEN` | 409 | La caisse {caisse} a déjà une session ouverte. |
| `RECEIPT_REQUIRED` | 409 | Ce type d'opération exige une pièce justificative. |
| `INSUFFICIENT_BALANCE` | 409 | Solde insuffisant sur {tresorerie} : {solde} XAF disponibles. |
| `SAME_TREASURY` | 400 | Choisissez une trésorerie différente |
| `SMS_CREDIT` | 409 | {n} SMS nécessaires, {solde} disponibles. Rechargez le compte. |
| `SMS_UNKNOWN_VARIABLE` | 400 | Variable inconnue : {variables} |
| `VERSION_CONFLICT` | 409 | Cet enregistrement a été modifié par un autre utilisateur. Rechargez. |

---

## Appendix C — Number formats and SMS variables

**Number formats** — tokens: `%a` branch code (BTA), `%n` sequence zero-padded to *size*, `%y` 2-digit year, `%Y` 4-digit year, `%m` month. Sequences reset yearly when the format contains `%y`/`%Y`.

| Key | Default format | Example |
|---|---|---|
| ticket | `%a%n/%y`, 5 | BTA27707/26 |
| baggage | `%a%n/%y`, 5 | BTA27643/26 |
| parcel | `%a%n/%y`, 5 | BTA27648/26 |
| trip | `%a%n/%y`, 4 | BTA1068/26 |
| customer | `CLT-%n`, 6 | CLT-178161 |
| session | `SESS%n/%y`, 3 | SESS302/26 |
| explanation | `DEM%n/%y`, 3 | DEM015/26 |
| operations | `EXP-%n`, `REC-%n`, `TRF-%n` | EXP-2075 |

**SMS variables** — `{client}` passenger/customer name, `{ticket}` ticket/baggage/parcel number, `{destination}` destination station, `{date}` departure date (dd/mm/yyyy), `{heure}` departure time, `{siege}` seat, `{voyage}` trip number, `{destinataire}` parcel recipient, `{agence}` branch name, `{minutes}` delay. Seeded templates: ADDRES (Nouvelle réservation), ADDBAG (Nouveau bagage), ADDCOL (Nouveau colis), COLARR (Colis reçu), RETARD (Retard voyage).

---

## Appendix D — Legacy features not carried over

The legacy module exposes a **"Mode Expert"** (`Mode Normal / Mode Expert`, privilege "Mode Fictif/Réel") with the menus **Retraitement des données** and **Génération des données**, which suggest producing restated or generated figures distinct from the real transactions (in particular feeding the "État fiscal"). These menus were not accessible during the analysis and **are deliberately not specified**:

- The proposal keeps a single set of real books: tickets, baggage, parcels, sessions and operations are the only sources of every report, including the tax report.
- Corrections are made through auditable transactions (cancellation, refund, invalidation with reversal), never by regenerating or restating data.
- There is no "fictitious" flag or mode on any table; migration excludes data produced by the legacy fictitious mode (§16.3).

If the business need behind these menus is legitimate (e.g. simulations or forecasts), it should be specified separately as a clearly labelled *simulation* feature isolated from accounting and tax outputs.
