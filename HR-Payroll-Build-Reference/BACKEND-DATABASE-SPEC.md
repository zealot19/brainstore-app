# G-HR & Payroll — Backend & Database Specification

**Module:** Ressources Humaines & Paie (BrainStore Post Modern ERP)
**Front-end it serves:** `G-HR-Payroll-Build-Reference/index.html` (38 screens, 5 menus)
**Target stack:** Django 5 · Django REST Framework · PostgreSQL 16 · Celery + Redis · S3-compatible storage · django-fsm
**Version:** 1.0 — 18 Nov 2026
**Status:** Proposal, to be validated with the business (see §16, open points)

---

## Table of contents

1. [Scope and principles](#1-scope-and-principles)
2. [Architecture](#2-architecture)
3. [Global conventions](#3-global-conventions)
4. [Data model overview](#4-data-model-overview)
5. [Tables — Core & security](#5-tables--core--security)
6. [Tables — Configuration](#6-tables--configuration)
7. [Tables — HR (people, contracts, events)](#7-tables--hr)
8. [Tables — Payroll](#8-tables--payroll)
9. [Tables — Payments, reports, notifications](#9-tables--payments-reports-notifications)
10. [State machines](#10-state-machines)
11. [Business rules and calculations](#11-business-rules-and-calculations)
12. [REST API](#12-rest-api)
13. [Roles and permissions](#13-roles-and-permissions)
14. [Background jobs and integrations](#14-background-jobs-and-integrations)
15. [Reference data (seed)](#15-reference-data-seed)
16. [Non-functional requirements, migration, testing, open points](#16-non-functional-requirements-migration-testing-open-points)
17. [Appendix A — Screen → API → Tables matrix](#appendix-a--screen--api--tables-matrix)
18. [Appendix B — Validation messages](#appendix-b--validation-messages)
19. [Appendix C — DIPE file layout](#appendix-c--dipe-file-layout)

---

## 1. Scope and principles

### 1.1 What the backend must support

Every screen, form field, list column, filter, row action, bulk action, status transition, calculated box and report of the front-end prototype:

| Menu | Screens |
|---|---|
| Tableau de bord | Vue d'ensemble (KPIs, chart, agencies, payments, HR alerts) |
| Configuration | Paramétrage, Départements, Postes, Trésorerie, Grades, Partenaires, Types de contrat, Types de dépense, Assiettes de salaire, Avantages de salaire, Retenues sur salaire, Permissions, Emploi du temps (+ Horaires), Barèmes (+ Plages), Réglementations (+ Tester) |
| Gestion des RH | Personnel (+ Dossier salarié: Aperçu, Expériences, Études, Enfants, Documents, Historique), Personnel employé (contracts), Personnel extérieur, Stagiaires, Congés, Absences, Suspensions, Jours non-ouvrables, Promotions, Transferts, Missions, Formations |
| Gestion de la Paie | Éléments de paie (attribution), Prêts / Avances (+ Échéancier), Salaires (simulation, validation, clôture, bulletin), Paiements |
| Rapports | Fiche de présence, Fiche de paie (livre de paie), Fiche des dépenses, Liste du personnel, Télé-déclaration (DIPE) |

Plus cross-cutting features: global search (⌘K), audit history on every record ("Historique" timeline), attachments ("Joindre un document"), duplication, guided spec drawer (static, no backend), dark/light theme (client only).

### 1.2 Principles

1. **Single source of truth per concept.** A *person* is separate from their *contracts*; a *payslip* is immutable once closed.
2. **Status changes only through transitions.** No endpoint may set `status` directly; every change goes through a named action that checks the source state, permissions and business rules, then writes an audit entry.
3. **Everything is configurable.** Rates, brackets, bases and formulas live in configuration tables (Assiettes, Avantages, Retenues, Barèmes, Réglementations). The payroll engine contains no hard-coded tax rate.
4. **Snapshots for payroll.** Each pay run stores a snapshot of the settings, scales and rules it used, so a closed month can always be reproduced.
5. **Period lock.** A closed pay period (`pay_period.status = CLOSED`) makes every record that feeds that month read-only (attributions, absences, leaves, suspensions, missions paid on salary, loans' installments).
6. **Multi-company.** Every business table carries `company_id`; all queries are scoped to the user's active company.
7. **Money in XAF, integers.** XAF has no minor unit; amounts are stored as `NUMERIC(14,0)`; intermediate engine maths use `Decimal` and round half-up to the franc at line level.

---

## 2. Architecture

### 2.1 Django apps

| App | Responsibility | Main models |
|---|---|---|
| `core` | Company, branches (agences), users, roles, audit log, attachments, number sequences, notifications | `Company`, `Branch`, `User`, `Role`, `AuditLog`, `Attachment`, `NumberSequence`, `Notification` |
| `hr_config` | All Configuration screens | `HrSettings`, `Department`, `SalaryCategory`, `Position`, `Treasury`, `Grade`, `Partner`, `ContractType`, `ExpenseType`, `SalaryBase`, `Allowance`, `Deduction`, `LeavePermission`, `WorkSchedule`, `WorkScheduleSlot`, `Scale`, `ScaleBracket`, `Rule`, `RuleVersion`, `Holiday` |
| `hr_people` | Persons and their sub-records, contracts, external staff, interns | `Person`, `PersonExperience`, `PersonEducation`, `PersonChild`, `PersonDocument`, `Contract`, `ContractAllowance`, `ExternalStaff`, `Internship` |
| `hr_events` | Time and career events | `LeaveRequest`, `Absence`, `Suspension`, `CareerMove`, `Transfer`, `Mission`, `Training` |
| `payroll` | Pay items, loans, engine, runs, payslips | `PayItemAssignment`, `Loan`, `LoanInstallment`, `PayPeriod`, `PayRun`, `Payslip`, `PayslipLine` |
| `payments` | Disbursements | `Payment`, `PaymentPayslip` |
| `hr_reports` | Report generation, exports, DIPE | `ReportJob`, `DipeDeclaration` |
| `hr_alerts` | Daily alert computation (dashboard + bell) | uses `core.Notification` |

### 2.2 Runtime components

```
Angular / Next.js SPA ──HTTPS/JSON──▶ Django + DRF (gunicorn, stateless)
                                        │        │
                                        │        ├──▶ PostgreSQL 16 (primary + read replica for reports)
                                        │        ├──▶ Redis (cache, Celery broker, locks)
                                        │        └──▶ S3 (attachments, generated PDFs/CSV/DIPE)
                                        └──▶ Celery workers (payroll simulation, reports, alerts, accounting export)
                                        └──▶ Celery beat (daily alerts 02:00 Africa/Douala, monthly reminders)
G-Accounting module ◀── journal entries (internal service call or outbox table)
```

### 2.3 Service layer

Views never hold business logic. Each app exposes services:

- `hr_people.services.contracts` — `create_contract`, `suspend`, `resume`, `stop(reason)`, `reopen`, `compute_final_settlement`.
- `hr_events.services` — `validate_leave`, `pay_leave_allowance`, `apply_career_move`, `revert_career_move`, `apply_transfer`, …
- `payroll.engine` — `PayrollEngine(period).simulate(filters)`, `compute_payslip(contract, period, ctx)`.
- `payroll.services` — `validate_payslips(ids)`, `invalidate_payslips(ids)`, `close_period(period)`, `reopen_period(period)`, `delete_simulated(ids)`.
- `payments.services` — `generate_from_payroll(period)`, `validate(payment)`, `invalidate(payment)`.
- `hr_reports.services` — one builder per report + `DipeExporter`.

---

## 3. Global conventions

### 3.1 Naming

- Tables: `snake_case`, prefixed by app (`hr_contract`, `pay_payslip`). Columns English; the **UI key** used by the front-end is given in every table so the serializer can map 1:1.
- Enum values stored as stable uppercase codes; labels (French) returned by the API in `*_label` fields.

### 3.2 Common columns (every business table)

| Column | Type | Notes |
|---|---|---|
| `id` | `UUID` PK | `gen_random_uuid()` |
| `company_id` | `UUID` FK → `core_company` | NOT NULL, indexed, part of every unique constraint |
| `created_at` | `TIMESTAMPTZ` | default `now()` |
| `created_by_id` | `UUID` FK → `core_user` | |
| `updated_at` | `TIMESTAMPTZ` | auto |
| `updated_by_id` | `UUID` FK → `core_user` | |
| `is_deleted` | `BOOLEAN` | soft delete for reference data only (see 3.5) |
| `version` | `INTEGER` | optimistic locking; API rejects stale `PATCH` with `409` |

### 3.3 Types

| Concept | PostgreSQL | Django |
|---|---|---|
| Amount XAF | `NUMERIC(14,0)` | `DecimalField(max_digits=14, decimal_places=0)` |
| Rate (%) | `NUMERIC(7,4)` | `DecimalField(7,4)` (e.g. `4.2000`) |
| Hours / days | `NUMERIC(7,2)` | |
| Date | `DATE` | ISO `YYYY-MM-DD` |
| Period | `CHAR(7)` `YYYY-MM` | plus `year SMALLINT`, `month SMALLINT` on `pay_period` |
| Phone | `VARCHAR(20)` | E.164 recommended (`+2376…`) |
| Enum | `VARCHAR(30)` + `CHECK` | Django `TextChoices` |

### 3.4 Time zone and dates

All timestamps UTC in DB; business dates (`DATE`) are Africa/Douala. "Today" for alerts and defaults = Africa/Douala date.

### 3.5 Deletion policy

| Kind | Rule |
|---|---|
| Reference data (departments, positions, grades…) | Soft delete if referenced; hard delete if never used. UI "Supprimer" returns `409 IN_USE` with the list of blocking objects when hard delete is impossible and soft delete is not allowed. |
| System reference rows (`is_system = true`): system expense types, system bases, allowances and deductions, `DEFAUT` schedule | Not deletable (`403 SYSTEM_RECORD`). UI shows "Suppression non autorisée". |
| Transactions (leaves, absences, missions, loans, payments…) | Hard delete only in initial state (En attente / Saisie / Brouillon / Planifiée). Otherwise `409 INVALID_STATE`. |
| Payslips | Delete only when `SIMULATED`. |
| Persons | Never deleted once they have a contract or a payslip → use `deactivate`. |

### 3.6 Audit

Every create, update (with field diff), transition, deletion, attachment and bulk action writes `core_audit_log`. The front-end "Historique" timeline (detail sheet and Dossier salarié) reads from it.

### 3.7 Duplication

"Dupliquer" = `POST /…/{id}/duplicate/`: copies business fields, resets status to the initial state, clears unique fields (`code` gets suffix `-COPIE`, `order_no` regenerated), writes an audit entry "Dupliqué depuis …".

---

## 4. Data model overview

```mermaid
erDiagram
  COMPANY ||--o{ BRANCH : has
  COMPANY ||--|| HR_SETTINGS : configures
  DEPARTMENT ||--o{ DEPARTMENT : parent
  SALARY_CATEGORY ||--o{ POSITION : "min salary"
  WORK_SCHEDULE ||--o{ WORK_SCHEDULE_SLOT : slots
  WORK_SCHEDULE ||--o{ POSITION : default
  SCALE ||--o{ SCALE_BRACKET : brackets
  RULE ||--o{ RULE_VERSION : versions
  SALARY_BASE }o--o{ ALLOWANCE : includes
  DEDUCTION }o--|| SALARY_BASE : "computed on"
  DEDUCTION }o--o| SCALE : uses
  DEDUCTION }o--o| RULE : uses
  ALLOWANCE }o--o| RULE : uses
  DEDUCTION }o--o| PARTNER : beneficiary
  PERSON ||--o{ CONTRACT : signs
  PERSON ||--o{ PERSON_EXPERIENCE : has
  PERSON ||--o{ PERSON_EDUCATION : has
  PERSON ||--o{ PERSON_CHILD : has
  PERSON ||--o{ PERSON_DOCUMENT : has
  CONTRACT }o--|| CONTRACT_TYPE : of
  CONTRACT }o--|| POSITION : holds
  CONTRACT }o--|| DEPARTMENT : in
  CONTRACT }o--|| BRANCH : at
  CONTRACT }o--o| SALARY_CATEGORY : classified
  CONTRACT ||--o{ CONTRACT_ALLOWANCE : permanent
  CONTRACT ||--o{ LEAVE_REQUEST : ""
  CONTRACT ||--o{ ABSENCE : ""
  CONTRACT ||--o{ SUSPENSION : ""
  CONTRACT ||--o{ CAREER_MOVE : ""
  CONTRACT ||--o{ TRANSFER : ""
  CONTRACT ||--o{ MISSION : ""
  CONTRACT ||--o{ TRAINING : ""
  CONTRACT ||--o{ PAY_ITEM_ASSIGNMENT : ""
  CONTRACT ||--o{ LOAN : ""
  LOAN ||--o{ LOAN_INSTALLMENT : schedule
  PAY_PERIOD ||--o{ PAY_RUN : runs
  PAY_RUN ||--o{ PAYSLIP : produces
  CONTRACT ||--o{ PAYSLIP : paid
  PAYSLIP ||--o{ PAYSLIP_LINE : lines
  PAYMENT ||--o{ PAYMENT_PAYSLIP : settles
  PAYSLIP ||--o| PAYMENT_PAYSLIP : ""
  PAYMENT }o--|| TREASURY : from
  PAYMENT }o--|| EXPENSE_TYPE : typed
  EXTERNAL_STAFF }o--|| PARTNER : company
  INTERNSHIP }o--o| PERSON : supervisor
```

---

## 5. Tables — Core & security

### 5.1 `core_company`

| Column | Type | Null | Notes |
|---|---|---|---|
| id | UUID | no | PK |
| name | VARCHAR(150) | no | "Transport Express Cameroun SA" — printed on payslips/reports |
| legal_form | VARCHAR(30) | yes | SA, SARL… |
| niu | VARCHAR(20) | no | Numéro d'Identifiant Unique (tax ID), printed on payslip, DIPE |
| rccm | VARCHAR(40) | yes | |
| city | VARCHAR(60) | no | "Douala" (attestations "Fait à …") |
| address | TEXT | yes | |
| logo_attachment_id | UUID | yes | FK core_attachment |
| currency | CHAR(3) | no | `XAF` |
| timezone | VARCHAR(40) | no | `Africa/Douala` |

### 5.2 `core_branch` — Agences

| Column | Type | Null | UI key | Notes |
|---|---|---|---|---|
| code | VARCHAR(12) | no | `code` | unique per company: SIEGE, DLA, YDE, BTA, BTRI, GRB, BAF |
| name | VARCHAR(80) | no | `nom` | |
| analytic_code | VARCHAR(20) | yes | | for accounting split |
| is_active | BOOLEAN | no | | |

### 5.3 `core_user`, `core_role`, `core_user_role`

Standard Django `AbstractUser` + `role` M2M. `core_user.person_id` (nullable FK to `hr_person`) links a user to an employee. `core_user_branch_scope` (user_id, branch_id) restricts a user to some agences (§13.3).

### 5.4 `core_audit_log`

| Column | Type | Notes |
|---|---|---|
| id | BIGSERIAL | PK |
| company_id | UUID | |
| object_type | VARCHAR(60) | e.g. `hr_people.contract` |
| object_id | UUID | indexed with object_type |
| person_id | UUID null | denormalised to build the Dossier timeline fast |
| action | VARCHAR(40) | `CREATE`, `UPDATE`, `DELETE`, `TRANSITION`, `ATTACH`, `DUPLICATE`, `BULK`, `EXPORT` |
| transition | VARCHAR(40) null | e.g. `validate`, `stop` |
| from_status / to_status | VARCHAR(30) null | |
| note | TEXT null | motif entered in the confirmation dialog |
| diff | JSONB null | `{field: [old, new]}` |
| user_id | UUID | |
| at | TIMESTAMPTZ | |
| ip | INET null | |

Indexes: `(object_type, object_id, at DESC)`, `(person_id, at DESC)`, `(company_id, at DESC)`.

### 5.5 `core_attachment`

| Column | Type | Notes |
|---|---|---|
| object_type, object_id | | generic owner |
| person_id | UUID null | so every document also appears in Dossier › Documents |
| file_key | VARCHAR(255) | S3 key `company/{id}/hr/{object}/{uuid}.{ext}` |
| file_name | VARCHAR(200) | original name |
| mime_type | VARCHAR(80) | allowed: pdf, jpeg, png |
| size_bytes | INTEGER | max 10 MB |
| doc_type | VARCHAR(30) | `SIGNED_CONTRACT`, `ID_CARD`, `DIPLOMA`, `MEDICAL_CERT`, `OTHER` (UI: Contrat signé, CNI, Diplôme, Certificat médical, Autre) |
| expires_on | DATE null | feeds "Exp documents" alert |
| scan_status | VARCHAR(12) | `PENDING`, `CLEAN`, `INFECTED` |

### 5.6 `core_number_sequence`

| Column | Type | Notes |
|---|---|---|
| key | VARCHAR(40) | `MATRICULE`, `EXT`, `STG`, `MISSION_ORDER`, `PAYMENT_PIECE`, `DIPE` |
| year | SMALLINT null | yearly reset when relevant (OM-AAAA-NNN) |
| last_value | INTEGER | incremented with `SELECT … FOR UPDATE` |
| unique | (company_id, key, year) | |

### 5.7 `core_notification`

| Column | Type | Notes |
|---|---|---|
| kind | VARCHAR(30) | `CONTRACT_END`, `TRIAL_END`, `BIRTHDAY`, `DOC_EXPIRY`, `LEAVE_START`, `RETIREMENT`, `STEP_ADVANCE`, `LEAVE_TO_VALIDATE` |
| person_id | UUID | |
| object_type, object_id | | target |
| due_on | DATE | event date |
| title, body | VARCHAR(200), TEXT | French, as displayed ("Fin de contrat · NOM Prénom", "CDD se termine le …") |
| sort_key | INTEGER | days until due (dashboard ordering) |
| read_at | TIMESTAMPTZ null | per user via `core_notification_read` |
| unique | (company_id, kind, object_id, due_on) | idempotent daily job |

---

## 6. Tables — Configuration

### 6.1 `hr_settings` — Paramétrage (one row per company)

| Column | Type | UI key | Default | Validation |
|---|---|---|---|---|
| matricule_mode | VARCHAR(10) | `modeMat` | `AUTO` (Automatique) / `MANUAL` (Manuel) | |
| matricule_format | VARCHAR(30) | `formatMat` | `MAT{0000}` | must contain one `{0…0}` placeholder |
| matricule_size | SMALLINT | `tailleMat` | 4 | 3 ≤ x ≤ 8 ("Taille du numéro : entre 3 et 8") |
| matricule_last | INTEGER | `dernierMat` | 662 | ≥ highest existing matricule number |
| employer_cnps_no | VARCHAR(20) | `cnpsEmployeur` | | |
| employer_cnps_date | DATE | `cnpsDate` | | |
| employer_cnps_centre | VARCHAR(80) | `cnpsCentre` | | |
| period_first_day | SMALLINT | `premierJour` | 1 | 1–28 |
| cnps_ceiling | NUMERIC(14,0) | `plafond` | 750000 | > 0; applied to base `SALCNPS` |
| thirteenth_month | BOOLEAN | `mois13` | false | if true, `MOIS13` = base salary in December |
| auto_base_salary | BOOLEAN | `salaireAuto` | true | contract form proposes category minimum |
| use_salary_grid | BOOLEAN | `grille` | true | if true, base salary < category minimum is **blocking** |
| ot_rate_holiday | NUMERIC(5,2) | `majNonOuvr` | 50 | % |
| ot_rate_sunday | NUMERIC(5,2) | `majDimanche` | 40 | % |
| ot_rate_night | NUMERIC(5,2) | `majNuit` | 50 | % |
| night_range | VARCHAR(11) | `plageNuit` | `22h00-06h00` | regex `^\d\dh\d\d-\d\dh\d\d$` |
| leave_ref_month | SMALLINT | `moisRef` | 1 | 1–12 (UI: month name) |
| leave_days_per_month | NUMERIC(4,2) | `droitConge` | 1.5 | |
| leave_enjoy_after_months | SMALLINT | `debutJouiss` | 12 | |
| leave_allowance_pct | NUMERIC(5,2) | `allocCongePct` | 100 | 0–100 |
| report_absences | BOOLEAN | `repAbs` | true | Fiche de présence |
| report_leaves | BOOLEAN | `repConges` | true | |
| report_missions | BOOLEAN | `repMissions` | true | |
| report_trainings | BOOLEAN | `repFormations` | false | |
| report_holidays | BOOLEAN | `repNonOuvr` | true | |
| notif_contract_end_days | SMALLINT | `nFinContrat` | 30 | |
| notif_trial_end_days | SMALLINT | `nFinEssai` | 15 | |
| notif_birthday_days | SMALLINT | `nAnniv` | 3 | |
| notif_doc_expiry_days | SMALLINT | `nExpDoc` | 30 | |
| notif_leave_start_days | SMALLINT | `nDepartConge` | 7 | |
| notif_retirement_months | SMALLINT | `nRetraite` | 6 | months |
| notif_step_days | SMALLINT | `nEchelon` | 30 | |
| step_delay_years | SMALLINT | `delaiEchelon` | 2 | avancement d'échelon every N years |
| retirement_age | SMALLINT | `ageRetraite` | 60 | |
| loan_max_ratio | NUMERIC(5,4) | (engine) | 0.3333 | quotité cessible — warning threshold |
| internship_max_months | SMALLINT | (engine) | 6 | |
| disciplinary_max_days | SMALLINT | (engine) | 8 | warning above |

`hr_settings_version` keeps `(settings_id, data JSONB, user_id, at)` on every save — "Réinitialiser" in the UI only reloads the last saved version; the history is for audit.

### 6.2 `hr_department` — Départements

| Column | Type | Null | UI key | Rules |
|---|---|---|---|---|
| code | VARCHAR(12) | no | `code` | unique per company, uppercase, 2–12 chars |
| name | VARCHAR(80) | no | `nom` | |
| parent_id | UUID | yes | `parent` | FK self; no cycle (checked by recursive CTE on save) |
| is_active | BOOLEAN | no | | |

List column "Effectif" = `COUNT(contracts WHERE department_id = id AND status <> 'STOPPED')` (annotated).
Delete: forbidden if an active contract references it → `409 IN_USE` with count; UI should propose reassignment.

### 6.3 `hr_salary_category` — Grille salariale (catégories)

| Column | Type | Notes |
|---|---|---|
| code | VARCHAR(10) | I-A, I-B, I-C, I-D, II-A, II-B, III-A, IV-A, V-A, VI-A, VII-A, VIII-A, IX-A, X-A (extendable to XII) |
| min_salary | NUMERIC(14,0) | 32 746, 34 276, 35 805, 39 606, 41 840, 44 613, 52 140, 61 200, 78 350, 96 500, 128 400, 176 900, 245 000, 352 000 |
| sector | VARCHAR(40) | convention collective (transport) |
| sort_order | SMALLINT | |
| valid_from | DATE | grid revisions keep history; engine picks the row valid at period start |

No dedicated screen in the prototype (shown inside Postes / contracts selects as "I-A · 32 746 XAF"); admin through Django admin or a future screen.

### 6.4 `hr_position` — Postes

| Column | Type | Null | UI key | Rules |
|---|---|---|---|---|
| code | VARCHAR(12) | no | `code` | unique, uppercase |
| label | VARCHAR(80) | no | `libelle` | |
| category_id | UUID | yes | `categorie` | FK salary_category ("Non catégorisé" = null) |
| schedule_id | UUID | no | `planning` | FK work_schedule, default `DEFAUT` |
| department_id | UUID | yes | (`departement`, used to pre-fill contract) | |
| tasks | TEXT | yes | `taches` | |

### 6.5 `hr_treasury` — Trésorerie

| Column | Type | Null | UI key | Rules |
|---|---|---|---|---|
| kind | VARCHAR(10) | no | `type` | `BANK` (Banque) / `CASH` (Caisse) |
| code | VARCHAR(20) | no | `code` | unique |
| label | VARCHAR(80) | no | `libelle` | |
| account_number | VARCHAR(40) | yes | `numero` | RIB; required if BANK and used for transfers |
| gl_account | VARCHAR(12) | no | `compte` | must start with `52` (bank) or `57` (cash) — OHADA |
| address | TEXT | yes | `adresse` | |
| accounting_journal | VARCHAR(10) | yes | | journal code in G-Accounting |

### 6.6 `hr_grade` — Grades

| Column | Type | UI key | Rules |
|---|---|---|---|
| label | VARCHAR(60) | `libelle` | |
| sort_order | SMALLINT | `ordre` | unique, positive; default sort of the list |

Seed: Apprentis(1), Manœuvres(2), Employés(3), Ouvriers(4), Ouvriers qualifiés(5), Agents de maîtrise(6), Techniciens(7), Cadres moyens(8), Cadres supérieurs 1(9), 2(10), 3(11).

### 6.7 `hr_partner` — Partenaires

| Column | Type | Null | UI key | Rules |
|---|---|---|---|---|
| code | VARCHAR(12) | no | `code` | unique |
| label | VARCHAR(120) | no | `libelle` | |
| bank_domiciliation | VARCHAR(80) | yes | `domiciliation` | |
| account_number | VARCHAR(40) | yes | `compte` | |
| payment_mode | VARCHAR(12) | no | `mode` | `CASH` Paiement espèce · `TRANSFER` Virement bancaire · `CHEQUE` Chèque bancaire |
| bank_treasury_id | UUID | cond. | `banque` | required if TRANSFER/CHEQUE |
| cash_treasury_id | UUID | cond. | `caisse` | required if CASH |
| address | TEXT | yes | `adresse` | |
| gl_account | VARCHAR(12) | yes | | third-party account (43x) |

### 6.8 `hr_contract_type` — Types de contrat

| Column | Type | UI key | Rules |
|---|---|---|---|
| code | VARCHAR(10) | `code` | CDI, CDD, TEMP, OCCAS, SAISON |
| label | VARCHAR(80) | `libelle` | |
| kind | VARCHAR(10) | `type` | `PERMANENT` / `TEMPORARY` |
| months | SMALLINT null | `nbMois` | only for TEMPORARY; null = "Indéterminée" |
| renewals | VARCHAR(10) | `renouvellement` | `NONE` Aucun · `ONCE` 1 fois · `TWICE` 2 fois · `UNLIMITED` Illimité |
| max_total_months | SMALLINT null | | CDD legal max 24 |

### 6.9 `hr_expense_type` — Types de dépense

| Column | Type | UI key | Rules |
|---|---|---|---|
| label | VARCHAR(80) | `libelle` | |
| gl_account | VARCHAR(12) | `compte` | |
| system_code | VARCHAR(20) null | — | `SALARIES`, `LEAVE_ALLOWANCE`, `MISSION_FEES`, `TRAINING_FEES`, `LOANS` → `is_system=true` |
| is_system | BOOLEAN | `systeme` (Origine: Système / Personnalisé) | not deletable |

Seed: Rémunération des salaires 661 · Allocation congé 6612 · Frais de mission 6251 · Frais de formation du personnel 633 · Prêts / avances sur salaire 421 · Cotisations CNPS 664 · Impôts et taxes sur salaires 641 · Indemnités de fin de contrat 6613 · Rémunération du personnel extérieur 637.

### 6.10 `hr_salary_base` + `hr_salary_base_item` — Assiettes de salaire

`hr_salary_base`

| Column | Type | UI key | Rules |
|---|---|---|---|
| code | VARCHAR(12) | `code` | SALBASE, SALBRUT, SALCNPS, SALIMP, SALRET, SALCONGE… |
| label | VARCHAR(80) | `libelle` | |
| ceiling | NUMERIC(14,0) null | `plafond` | `SALCNPS` ceiling = `hr_settings.cnps_ceiling` (kept in sync) |
| is_system | BOOLEAN | | system bases not deletable |

`hr_salary_base_item` (M2M) — UI key `avantages` (chips)

| Column | Type |
|---|---|
| base_id | UUID FK |
| allowance_id | UUID FK |
| unique | (base_id, allowance_id) |

### 6.11 `hr_allowance` — Avantages de salaire (gains)

| Column | Type | Null | UI key | Rules |
|---|---|---|---|---|
| kind | VARCHAR(20) | no | `type` | `BASE_SALARY` Salaire Base · `OVERTIME` Heure supplémentaire · `BONUS` Prime · `INDEMNITY` Indemnité · `EXCEPTIONAL` Élément exceptionnel · `IN_KIND` Avantage en nature |
| attribution | VARCHAR(10) | no | `attribution` | `MANUAL` / `AUTO` |
| code | VARCHAR(12) | no | `code` | unique; **immutable after first use in a payslip** |
| label | VARCHAR(80) | no | `libelle` | |
| period_unit | VARCHAR(10) | no | `base` | `MONTH`, `WEEK`, `DAY`, `HOUR`, `TASK` |
| is_permanent | BOOLEAN | no | `permanent` | reconducted every month |
| is_variable | BOOLEAN | no | `variable` | entered per month |
| prorata | BOOLEAN | no | `prorata` | amount × paid days / 30 |
| taxable | BOOLEAN | no | `imposable` | informative; actual taxability is membership of `SALIMP` |
| rule_id | UUID | cond. | `reglementation` | required when AUTO |
| gl_third | VARCHAR(12) | yes | `compteTiers` | 422 |
| gl_charge1 | VARCHAR(12) | yes | `charge1` | 661x |
| gl_charge2 | VARCHAR(12) | yes | `charge2` | |
| sort_order | SMALLINT | no | | order on payslip |
| is_system | BOOLEAN | no | | `noDelete` — all allowances are non-deletable in UI; deactivate instead (`is_active`) |
| is_active | BOOLEAN | no | | |

List filter: `type` ∈ {Prime, Indemnité, Avantage en nature, Élément exceptionnel}.

### 6.12 `hr_deduction` — Retenues sur salaire

| Column | Type | Null | UI key | Rules |
|---|---|---|---|---|
| kind | VARCHAR(20) | no | `type` | `TAX` Impôt · `LEVY` Taxe · `SOCIAL` Cotisation sociale · `LOAN` Prêts / avances |
| attribution | VARCHAR(10) | no | `attribution` | MANUAL / AUTO |
| code | VARCHAR(12) | no | `code` | CNPS, CNPSPF, CNPSAT, IRPP, CAC, CFC, FNE, RAV, TDL, PRET, LOYER, MUTUELLE |
| label | VARCHAR(120) | no | `libelle` | |
| beneficiary_id | UUID | yes | `beneficiaire` | FK partner (CNPS, IMPOTS, SYND…) — used to group payments to organisations |
| base_id | UUID | yes | `base` | FK salary_base |
| scale_id | UUID | yes | `bareme` | FK scale |
| rule_id | UUID | yes | `reglementation` | FK rule |
| rate_employee | NUMERIC(7,4) | no | `tauxSal` | % |
| rate_employer | NUMERIC(7,4) | no | `tauxPat` | % |
| params | VARCHAR(200) | yes | `parametres` | `key=value;…` passed to rule |
| depends_on_code | VARCHAR(12) | yes | | e.g. CAC depends on IRPP (base = IRPP amount) |
| gl_third | VARCHAR(12) | yes | `compteTiers` | 43x |
| gl_charge1 / gl_charge2 | VARCHAR(12) | yes | `charge1` / `charge2` | 664 |
| sort_order | SMALLINT | no | | engine order (see §11.3) and payslip order |
| is_system, is_active | BOOLEAN | | | non-deletable |

Priority: rule > scale > rate (§11.3.6).

### 6.13 `hr_leave_permission` — Permissions

| Column | Type | UI key | Rules |
|---|---|---|---|
| label | VARCHAR(80) | `libelle` | |
| days | SMALLINT | `nbJours` | > 0 |

Seed: Mariage de l'employé 4 · Naissance d'un enfant 3 · Décès conjoint / enfant 5 · Déménagement 1.

### 6.14 `hr_work_schedule` + `hr_work_schedule_slot` — Emploi du temps / Horaires

`hr_work_schedule`

| Column | Type | UI key | Rules |
|---|---|---|---|
| code | VARCHAR(12) | `code` | `DEFAUT` is system, not deletable |
| label | VARCHAR(80) | `libelle` | |
| weekly_hours | NUMERIC(5,2) | `heures` | "Heures normales" |
| night_work | BOOLEAN | `nuit` | |

`hr_work_schedule_slot` — UI "Horaires" grid (7 days × 4 plages; text `HHhMM-HHhMM`)

| Column | Type | Notes |
|---|---|---|
| schedule_id | UUID FK | |
| weekday | SMALLINT | 1 = Lundi … 7 = Dimanche |
| slot_no | SMALLINT | 1–4 |
| start_time | TIME | parsed from `08h00` |
| end_time | TIME | may be < start (night slot crossing midnight) |
| unique | (schedule_id, weekday, slot_no) | |

Rules: format `^\d\dh\d\d-\d\dh\d\d$`; no overlap within a day; API returns `weekly_total_hours` and a warning when ≠ `weekly_hours`. Endpoint `PUT /schedules/{id}/slots/` replaces the whole grid (UI "Copier lundi sur la semaine" is client-side).

### 6.15 `hr_scale` + `hr_scale_bracket` — Barèmes / Plages de calcul

`hr_scale`

| Column | Type | UI key | Notes |
|---|---|---|---|
| code | VARCHAR(12) | `code` | IRPP, RAV, TDL, INDLIC, CONGE, MUTUELLE |
| label | VARCHAR(120) | `libelle` | |
| mode | VARCHAR(12) | (derived in UI) | `PROGRESSIVE` (Σ slices × rate) or `FIXED` (indice of matching bracket). Rule: FIXED when every bracket rate = 0 |
| unit | VARCHAR(10) | | `XAF_YEAR`, `XAF_MONTH`, `YEARS`… informative |

`hr_scale_bracket`

| Column | Type | UI key | Rules |
|---|---|---|---|
| scale_id | UUID FK | | |
| low | NUMERIC(14,0) | `de` (Plage 1) | |
| high | NUMERIC(14,0) | `a` (Plage 2) | 999 999 999 = ∞ (UI shows "∞") |
| rate | NUMERIC(7,4) | `coef` (Coefficient %) | |
| fixed_amount | NUMERIC(14,0) | `indice` (Indice) | |
| sort_order | SMALLINT | | |

Rules: brackets sorted, continuous (`next.low = prev.high + 1`), no overlap, last `high` may be ∞. `PUT /scales/{id}/brackets/` replaces all; `POST /scales/{id}/test/ {amount}` returns `{result}` (UI "Tester avec un montant").

### 6.16 `hr_rule` + `hr_rule_version` — Réglementations

`hr_rule`

| Column | Type | UI key | Rules |
|---|---|---|---|
| code | VARCHAR(12) | `code` | IRPP, AVTGNAT, PRMANC |
| label | VARCHAR(120) | `libelle` | |
| is_active | BOOLEAN | `actif` | inactive ⇒ linked items = 0 + simulation warning |
| scale_id | UUID null | `bareme` | default scale for `bareme()` |
| params | VARCHAR(200) | `parametres` | `abattement=0.30;forfait=500000;seuil=62000` |
| source | TEXT | `source` (Code source) | expression language, see §11.9 |
| current_version | INTEGER | | |

`hr_rule_version` — `(rule_id, version, source, params, created_by, created_at)`; immutable. Every payslip line stores `rule_version`.
Validation on save: parse with the sandbox interpreter; syntax error ⇒ `400` with line/column.
`POST /rules/{id}/test/ {contract_id?, period?}` evaluates against a real contract (UI "Tester la formule") and returns `{context: {...}, result}`.

### 6.17 `hr_holiday` — Jours non-ouvrables (UI under Gestion des RH)

| Column | Type | UI key | Rules |
|---|---|---|---|
| start_date | DATE | `debut` | |
| end_date | DATE | `fin` | ≥ start |
| reason | VARCHAR(120) | `motif` | |
| comments | TEXT | `commentaires` | |
| is_legal | BOOLEAN | | legal public holiday vs company closure |

Computed column "Jours" = end − start + 1. Used by `working_days()`, leave counts, overtime majoration and attendance sheet.

---

## 7. Tables — HR

### 7.1 `hr_person` — Personnel

Wizard steps: Présentation · Identification · Contacts · Autres.

| Column | Type | Null | UI key | Step | Rules |
|---|---|---|---|---|---|
| matricule | VARCHAR(20) | no | `matricule` | 1 | unique per company; auto-generated when empty and mode AUTO (§11.1) |
| last_name | VARCHAR(60) | no | `nom` | 1 | stored uppercase |
| first_name | VARCHAR(80) | no | `prenom` | 1 | |
| birth_country | VARCHAR(2) | no | `pays` | 1 | ISO-3166 (CM default); UI list: Cameroun, Tchad, RCA, Nigeria, Gabon, Congo, France |
| birth_date | DATE | no | `dateNaissance` | 1 | age ≥ 14 at hiring |
| birth_place | VARCHAR(80) | yes | `lieu` | 1 | |
| sex | CHAR(1) | no | `sexe` | 1 | `M` Masculin / `F` Féminin |
| marital_status | VARCHAR(10) | no | `statutCivil` | 1 | `SINGLE` Célibataire · `MARRIED` Marié(e) · `DIVORCED` Divorcé(e) · `WIDOWED` Veuf(ve) |
| marriage_date / divorce_date / death_date | DATE | yes | (legacy fields) | 1 | shown conditionally in legacy app; kept |
| children_count | SMALLINT | no | `enfants` | 1 | auto-synced with `hr_person_child` count when children are recorded |
| id_card_no | VARCHAR(30) | yes | `cni` | 2 | CNI / titre de séjour |
| id_card_issued_at | VARCHAR(60) | yes | `cniDelivre` | 2 | place |
| id_card_issued_on | DATE | yes | `cniLe` | 2 | |
| id_card_expires_on | DATE | yes | `cniExpire` | 2 | alert "CNI à renouveler" |
| passport_no (+ issued_at/on, expires_on) | | yes | `passport` | 2 | |
| driving_licence_no (+ issued_at/on, expires_on) | | yes | `permis` | 2 | required by policy for driver positions (warning) |
| cnps_no | VARCHAR(20) | yes | `cnps` | 2 | required before first closed payslip (DIPE) |
| cnps_registered_on | DATE | yes | `cnpsDate` | 2 | |
| cnps_centre | VARCHAR(80) | yes | `centre` | 2 | |
| bank_treasury_id | UUID | yes | `banque` | 3 | employee's bank (Banque) |
| bank_account | VARCHAR(40) | yes | `comptePrincipal` | 3 | RIB |
| savings_account | VARCHAR(40) | yes | (legacy "Compte Epargne") | 3 | |
| phone1 | VARCHAR(20) | no | `tel1` | 3 | |
| phone2 | VARCHAR(20) | yes | `tel2` | 3 | |
| email1 / email2 | VARCHAR(120) | yes | `email` | 3 | email format |
| address | VARCHAR(200) | yes | `adresse` | 3 | |
| father_name / father_phone | | yes | `pere` | 4 | |
| mother_name / mother_phone | | yes | `mere` | 4 | |
| spouse_name / spouse_phone | | yes | `conjoint` | 4 | |
| emergency_name / emergency_phone | | yes | `proche` | 4 | "Personne à prévenir" |
| comments | TEXT | yes | `commentaires` | 4 | |
| status | VARCHAR(10) | no | `statut` | — | `ACTIVE` Actif / `INACTIVE` Inactif (FSM §10.1) |
| photo_attachment_id | UUID | yes | | | avatar (UI shows initials if null) |

Computed in list: `age` (years at today). List columns: Matricule, Nom, Sexe, Âge, Statut civil, Statut. Filter: statut. Search: matricule, names, phone, CNI.
Indexes: unique `(company_id, matricule)`; `gin_trgm_ops` on `last_name || ' ' || first_name` for ⌘K search.

### 7.2 Person sub-records (Dossier salarié tabs)

`hr_person_experience` — Expériences

| Column | Type | UI key |
|---|---|---|
| person_id | UUID FK | |
| employer | VARCHAR(120) | `entreprise` |
| position | VARCHAR(80) | `poste` |
| start_month | DATE (1st of month) | `debut` (input type month) |
| end_month | DATE null | `fin` |

`hr_person_education` — Études

| Column | Type | UI key |
|---|---|---|
| diploma | VARCHAR(80) | `diplome` |
| school | VARCHAR(120) | `ecole` |
| year | SMALLINT | `annee` |

`hr_person_child` — Enfants

| Column | Type | UI key | Rules |
|---|---|---|---|
| full_name | VARCHAR(120) | `nom` | |
| birth_date | DATE | `naissance` | |
| sex | CHAR(1) | `sexe` | |
| is_dependent | BOOLEAN | | default true; used for CNPS family allowances |
| — | | | insert/delete updates `hr_person.children_count` |

`hr_person_document` is **not** a separate table: documents are `core_attachment` rows with `person_id` set (UI columns Fichier, Type, Date).

### 7.3 `hr_contract` — Personnel employé

Wizard: Présentation · Classement · Rémunération · Avantages.

| Column | Type | Null | UI key | Step | Rules |
|---|---|---|---|---|---|
| person_id | UUID | no | `matricule` | 1 | only persons with status ACTIVE; **one non-STOPPED contract per person** (partial unique index) |
| contract_type_id | UUID | no | `type` | 1 | |
| grade_id | UUID | yes | `grade` | 1 | |
| hired_on | DATE | no | `dateEmbauche` | 1 | seniority origin |
| start_date | DATE | no | `debut` | 1 | |
| trial_end_date | DATE | yes | `finEssai` | 1 | ≤ start + 6 months (cadres) / 1 month (ouvriers) — configurable, warning |
| end_date | DATE | cond. | `fin` | 1 | required if type TEMPORARY; null if PERMANENT; default = start + months − 1 day |
| is_retired | BOOLEAN | no | `retraite` | 1 | |
| retirement_date | DATE | yes | (legacy "Date Retraite") | 1 | |
| leave_days_per_month | NUMERIC(4,2) | no | `droitConge` | 1 | default from settings (1.5) |
| leave_allowance_pct | NUMERIC(5,2) | no | `allocation` | 1 | default 100 |
| branch_id | UUID | no | `agence` | 2 | |
| department_id | UUID | no | `departement` | 2 | pre-filled from position |
| position_id | UUID | no | `poste` | 2 | |
| schedule_id | UUID | no | `planning` | 2 | pre-filled from position |
| pay_kind | VARCHAR(10) | no | `remuneration` | 3 | `HOURLY` horaire · `DAILY` journalier · `WEEKLY` hebdomadaire · `MONTHLY` mensuel · `TASK` à la tâche |
| category_id | UUID | yes | `categorie` | 3 | pre-filled from position |
| base_salary | NUMERIC(14,0) | no | `salaireBase` | 3 | ≥ category minimum when `use_salary_grid` (blocking) |
| monthly_hours | NUMERIC(6,2) | no | `tauxMensuel` | 3 | default 173.33 |
| pay_mode | VARCHAR(12) | no | `mode` | 3 | CASH / TRANSFER / CHEQUE |
| bank_treasury_id | UUID | cond. | `banque` | 3 | required if TRANSFER/CHEQUE |
| cash_treasury_id | UUID | cond. | `caisse` | 3 | required if CASH |
| status | VARCHAR(12) | no | `statut` | — | `ACTIVE` En cours · `SUSPENDED` Suspendu · `STOPPED` Arrêté |
| stop_reason | VARCHAR(20) | cond. | `motifArret` | — | `RESIGNATION` Démission · `DISMISSAL` Licenciement · `END_OF_FIXED_TERM` Fin de CDD · `RETIREMENT` Retraite · `DEATH` Décès · `MUTUAL` Rupture conventionnelle |
| stopped_on | DATE | cond. | | | required with STOPPED |
| suspend_reason | TEXT | cond. | (motif dialog) | | |
| renewal_count | SMALLINT | no | | | for CDD renewals |
| previous_contract_id | UUID | yes | | | renewal chain |

Partial unique index: `UNIQUE (company_id, person_id) WHERE status <> 'STOPPED'` → error "Cette personne a déjà un contrat en cours".

`hr_contract_allowance` — step 4 "Avantages permanents du contrat" (lines code + montant)

| Column | Type | UI key | Rules |
|---|---|---|---|
| contract_id | UUID FK | | |
| allowance_id | UUID FK | `avantages[].code` | only MANUAL allowances |
| amount | NUMERIC(14,0) | `avantages[].montant` | > 0 |
| unique | (contract_id, allowance_id) | | |

Calculated box (API `GET /contracts/{id}/summary` and `POST /contracts/preview`): `estimated_gross = base_salary + Σ allowances`, `category_minimum`, `grid_compliance` ∈ {Conforme, Inférieur au minimum}.

List columns: Type, Matricule, Nom et prénom (+ poste), Début, Fin, Poste, Agence, Salaire de base, Statut. Filter: statut. Advanced search (legacy "Recherche avancée"): type, poste, département, agence, grade.

`hr_contract_event` is not needed: transitions are in `core_audit_log`, and contract history = audit + career moves + transfers.

### 7.4 `hr_external_staff` — Personnel extérieur

Wizard: Contrat · Mission.

| Column | Type | Null | UI key | Rules |
|---|---|---|---|---|
| matricule | VARCHAR(20) | no | `matricule` | auto `EXT0001` sequence |
| person_id | UUID | yes | | optional link to a Person |
| display_name | VARCHAR(120) | no | `nom` | person or team ("SECURIS SARL (équipe nuit)") |
| status | VARCHAR(12) | no | `statut` | `PENDING` En attente · `ACTIVE` En cours · `ENDED` Terminé |
| start_date / end_date | DATE | no | `debut` / `fin` | end ≥ start |
| pay_kind | VARCHAR(10) | no | `remuneration` | `NONE` Aucune · `PERIODIC` Périodique · `LUMP_SUM` Forfaitaire |
| amount | NUMERIC(14,0) | cond. | `montant` | required unless NONE |
| pay_mode, bank_treasury_id, cash_treasury_id | | | `mode`, `banque`, `caisse` | same rule as partners |
| kind | VARCHAR(20) | no | `type` | `TEMP_WORKER` Intérimaire · `CONSULTANT` · `SUBCONTRACTOR` Sous-traitant · `LENT` Personnel prêté · `SECONDED` Personnel détaché |
| qualification | VARCHAR(80) | yes | `qualification` | |
| branch_id | UUID | yes | `agence` | |
| partner_id | UUID | yes | `entreprise` | |
| phone, email, address | | yes | `telephone`, `email`, `adresse` | |
| tasks | TEXT | yes | `taches` | |

Paid via Payments (expense type "Rémunération du personnel extérieur"), never via payslips. PERIODIC ⇒ a draft payment proposed each month by `generate_external_payments(period)`; LUMP_SUM ⇒ one.

### 7.5 `hr_internship` — Stagiaires

Wizard: Convention · Académique.

| Column | Type | Null | UI key | Rules |
|---|---|---|---|---|
| matricule | VARCHAR(20) | no | `matricule` | auto `STG0001` |
| full_name | VARCHAR(120) | no | `nom` | |
| person_id | UUID | yes | | |
| status | VARCHAR(12) | no | `statut` | PENDING / ACTIVE / ENDED |
| start_date / end_date | DATE | no | `debut` / `fin` | duration ≤ `internship_max_months` (warning) |
| pay_kind, amount, pay_mode, bank/cash | | | `remuneration` (Gratification), `montant`, `mode`, `banque`, `caisse` | |
| school | VARCHAR(120) | no | `ecole` | |
| diploma | VARCHAR(60) | yes | `diplome` | |
| field | VARCHAR(80) | yes | `filiere` | |
| specialty | VARCHAR(80) | yes | `specialite` | |
| level | VARCHAR(20) | yes | `niveau` | |
| topic | VARCHAR(200) | yes | `theme` | |
| branch_id | UUID | yes | `agence` | |
| supervisor_person_id | UUID | yes | `encadreur` | |
| comments | TEXT | yes | `commentaires` | |

Row action "Attestation de stage": `GET /internships/{id}/certificate.pdf`, only when status ENDED (else `409` "L'attestation n'est disponible qu'au statut « Terminé »").

### 7.6 `hr_leave_request` — Congés

| Column | Type | Null | UI key | Rules |
|---|---|---|---|---|
| contract_id | UUID | no | `matricule` (Personne) | resolved from person's active contract |
| leave_type | VARCHAR(20) | no | `type` | `ANNUAL` Congé annuel · `MATERNITY` Congé maternité · `SICK` Congé maladie · `ACCIDENT` Congé accident · `TRAINING` Congé formation · `UNPAID` Congé sans solde |
| start_date / end_date | DATE | no | `debut` / `fin` | end ≥ start; no overlap with another validated leave or absence |
| days | NUMERIC(5,1) | no | `jours` | computed working days (§11.5), overridable |
| allowance | NUMERIC(14,0) | no | `allocation` | computed (§11.5.4), overridable |
| pay_mode | VARCHAR(14) | no | `mode` | CASH / TRANSFER / CHEQUE / `PAYROLL` (Élément de salaire) |
| bank/cash treasury | | cond. | `banque`, `caisse` | |
| pay_period | CHAR(7) | cond. | `mois` + `annee` | required if PAYROLL |
| comments | TEXT | yes | `commentaires` | |
| reject_reason | TEXT | cond. | (dialog "Motif du rejet") | |
| status | VARCHAR(10) | no | `statut` | `PENDING` En attente · `APPROVED` Validé · `PAID` Payé · `REJECTED` Rejeté |
| payment_id | UUID | yes | | created when PAID with non-payroll mode |

Calculated box (`GET /leaves/balance?person=&date=` and in detail): Droit annuel, Déjà pris, Solde, Jours ouvrables demandés, Allocation estimée.

### 7.7 `hr_absence` — Absences

| Column | Type | Null | UI key | Rules |
|---|---|---|---|---|
| contract_id | UUID | no | `matricule` | |
| permission_id | UUID | yes | `permission` | choosing one ⇒ paid = justified = true, end = start + days − 1, reason defaults to label |
| start_date / end_date | DATE | no | `debut` / `fin` | |
| days | NUMERIC(5,1) | no | `jours` | calendar days by default |
| charged_to_leave | BOOLEAN | no | `conge` | deducted from leave balance, salary kept |
| paid | BOOLEAN | no | `paye` | false ⇒ payroll deduction |
| justified | BOOLEAN | no | `justifie` | |
| reason | VARCHAR(200) | no | `motif` | |
| comments | TEXT | yes | `commentaires` | |
| status | VARCHAR(10) | no | `statut` | `ENTERED` Saisie · `VALIDATED` Validée |

Calculated box: Salaire de base, Retenue au bulletin (= base/30 × days if unpaid), Impact congé.

### 7.8 `hr_suspension` — Suspensions (mise à pied)

| Column | Type | UI key | Rules |
|---|---|---|---|
| contract_id | UUID | `matricule` | |
| suspension_date | DATE | `date` | |
| pay_period | CHAR(7) | `mois` + `annee` | month of the deduction |
| days | SMALLINT | `jours` | > 0; warning if > `disciplinary_max_days` |
| reason | VARCHAR(200) | `motif` | |
| details | TEXT | `details` | |
| status | VARCHAR(10) | `statut` | `ACTIVE` En cours · `LIFTED` Levée |

### 7.9 `hr_career_move` — Promotions

| Column | Type | Null | UI key | Rules |
|---|---|---|---|---|
| contract_id | UUID | no | `matricule` | form pre-filled with current contract values |
| kind | VARCHAR(15) | no | `type` | `PROMOTION` · `DEMOTION` Rétrogradation · `ACTING` Intérim · `ROTATION` · `RECLASSIFICATION` Reclassement |
| effective_date | DATE | no | `date` | must not fall in a closed period |
| schedule_id | UUID | yes | `planning` | |
| position_id | UUID | no | `poste` | |
| grade_id | UUID | yes | `grade` | DEMOTION ⇒ grade order lower than current |
| pay_kind | VARCHAR(10) | yes | `remuneration` | |
| category_id | UUID | yes | `categorie` | |
| base_salary | NUMERIC(14,0) | no | `salaireBase` | |
| monthly_hours | NUMERIC(6,2) | yes | `tauxMensuel` | |
| comments | TEXT | yes | `commentaires` | |
| previous_values | JSONB | yes | (`_prev`) | snapshot of contract fields before apply (position, grade, category, base_salary, schedule, pay_kind, monthly_hours) |
| status | VARCHAR(10) | no | `statut` | `PENDING` En attente · `APPLIED` Appliquée · `CANCELLED` Annulée |

Calculated box: Poste actuel, Salaire actuel, Nouveau salaire, Écart (amount and %).
Effective date in the future: `apply` sets status APPLIED but contract update is executed by the daily job on the effective date (store `applied_on_contract BOOLEAN`).

### 7.10 `hr_transfer` — Transferts

| Column | Type | UI key | Rules |
|---|---|---|---|
| contract_id | UUID | `matricule` | |
| kind | VARCHAR(12) | `type` | `MUTATION` · `ASSIGNMENT` Affectation · `SECONDMENT` Détachement |
| transfer_date | DATE | `date` | |
| schedule_id | UUID null | `planning` | |
| branch_id | UUID | `agence` | ≠ current unless department changes |
| department_id | UUID | `departement` | |
| comments | TEXT | `commentaires` | |
| previous_values | JSONB | | branch, department, schedule |
| status | VARCHAR(10) | `statut` | PENDING / APPLIED (Appliqué) / CANCELLED (Annulé) |

### 7.11 `hr_mission` — Missions

| Column | Type | Null | UI key | Rules |
|---|---|---|---|---|
| contract_id | UUID | no | `matricule` | |
| order_no | VARCHAR(20) | no | `ordre` | auto `OM-AAAA-NNN` if empty; unique |
| start_date / end_date | DATE | no | `debut` / `fin` | no overlap for same person |
| fees | NUMERIC(14,0) | no | `frais` | ≥ 0 |
| pay_mode | VARCHAR(14) | no | `mode` | CASH / TRANSFER / CHEQUE / PAYROLL |
| bank/cash treasury | | cond. | `banque`, `caisse` | |
| pay_period | CHAR(7) | cond. | `mois` + `annee` | if PAYROLL → allowance `MISSION` (non-taxable) |
| transport_mode | VARCHAR(60) | yes | `transport` | |
| place | VARCHAR(80) | no | `lieu` | |
| reason | VARCHAR(200) | no | `motif` | |
| comments | TEXT | yes | `commentaires` | |
| status | VARCHAR(10) | no | `statut` | `DRAFT` Brouillon · `VALIDATED` Validée · `PAID` Payée · `CANCELLED` Annulée |
| payment_id | UUID | yes | | |

Row action "Imprimer l'ordre de mission" → `GET /missions/{id}/order.pdf`.

### 7.12 `hr_training` — Formations

| Column | Type | Null | UI key | Rules |
|---|---|---|---|---|
| contract_id | UUID | no | `matricule` | |
| kind | VARCHAR(10) | no | `type` | `INTERNAL` / `EXTERNAL` |
| start_date / end_date | DATE | no | `debut` / `fin` | |
| title | VARCHAR(160) | no | `intitule` | |
| trainer | VARCHAR(120) | cond. | `formateur` | required if EXTERNAL |
| trainer_contact | VARCHAR(60) | yes | `contact` | |
| fees | NUMERIC(14,0) | no | `frais` | > 0 ⇒ draft payment "Frais de formation" proposed on validation |
| certificate | BOOLEAN | no | `certificat` | |
| place | VARCHAR(120) | yes | `lieu` | |
| comments | TEXT | yes | `commentaires` | |
| status | VARCHAR(12) | no | `statut` | `PLANNED` Planifiée · `IN_PROGRESS` En cours · `DONE` Terminée · `CANCELLED` Annulée |

---

## 8. Tables — Payroll

### 8.1 `pay_item_assignment` — Éléments de paie

| Column | Type | Null | UI key | Rules |
|---|---|---|---|---|
| contract_id | UUID | no | `matricule` | |
| allowance_id | UUID | no | `code` | only MANUAL allowances |
| amount | NUMERIC(14,0) | no | `montant` | > 0 ("Chaque montant doit être supérieur à 0") |
| kind | VARCHAR(10) | no | `kind` | `PERMANENT` / `VARIABLE` |
| period | CHAR(7) | cond. | `period` | required if VARIABLE; null if PERMANENT |
| quantity | NUMERIC(8,2) | yes | | e.g. overtime hours (amount computed = hourly rate × qty × (1+maj%)) |
| unique | (contract_id, allowance_id, kind, coalesce(period,'')) | | | |

Note: the contract's own permanent allowances live in `hr_contract_allowance` (contract-level); `pay_item_assignment` PERMANENT rows are attributions made from the Éléments de paie screen. The engine sums both (§11.3.3).
Read-only when `period` (VARIABLE) belongs to a CLOSED pay period.

UI modes map to queries:
- **Par personnel**: `GET /pay-items/?contract={id}&kind=VARIABLE&period=2026-11` → right list; left list = MANUAL allowances not yet assigned.
- **Par élément**: `GET /pay-items/?allowance={id}&kind=…&period=…` → right list; left = active persons without that element.
Buttons ›, », ‹, «, "Modifier tout", "Enregistrer" → `POST /pay-items/bulk/` (§12.6.1).

Default amount when adding (UI): HS → `round(base_salary / monthly_hours × 1.2 × 8)`; others 10 000. Server must not rely on defaults; it receives explicit amounts.

### 8.2 `pay_loan` — Prêts / Avances

| Column | Type | Null | UI key | Rules |
|---|---|---|---|---|
| contract_id | UUID | no | `matricule` | |
| reason | VARCHAR(10) | no | `motif` | `ACPTE` Acompte sur salaire · `CREDIT` Remboursement crédit · `RATION` Retenue ration · `LOYER` Retenue loyer |
| to_repay | BOOLEAN | no | `reverser` (À reverser) | false = grant (no deduction) |
| loan_date | DATE | no | `date` | |
| amount | NUMERIC(14,0) | no | `montant` | > 0 |
| interest_pct | NUMERIC(5,2) | no | `interet` | ≥ 0 |
| advance | NUMERIC(14,0) | no | `avance` | amount already paid back upfront |
| pay_mode, bank/cash treasury | | | `mode`, `banque`, `caisse` | disbursement |
| months | SMALLINT | no | `nbMois` | 1,2,3,4,5,6,8,10,12,18,24 |
| installment | NUMERIC(14,0) | no | `mensualite` | computed `ceil(total / months)` |
| start_period | CHAR(7) | no | `moisDebut` + `anneeDebut` | |
| comments | TEXT | yes | `commentaires` | |
| status | VARCHAR(10) | no | `statut` | `PENDING` En attente · `APPROVED` Validé · `REPAID` Remboursé · `REJECTED` Rejeté |
| repaid_amount | NUMERIC(14,0) | no | `rembourse` | Σ installments retained on CLOSED payslips + manual settlement |
| disbursement_payment_id | UUID | yes | | payment "Prêts / avances sur salaire" |

Computed (list + footer totals): `total_due = round(amount × (1 + interest/100))`, `remaining = max(0, total_due − advance − repaid_amount)`, `progress = repaid / total_due`. Footer totals: Montant, Mensualité, Reste.

`pay_loan_installment` — Échéancier

| Column | Type | Notes |
|---|---|---|
| loan_id | UUID FK | |
| seq | SMALLINT | 1..n |
| period | CHAR(7) | |
| planned_amount | NUMERIC(14,0) | last one absorbs rounding |
| retained_amount | NUMERIC(14,0) | filled at period close |
| payslip_id | UUID null | |
| status | VARCHAR(10) | `PLANNED` Prévue · `RETAINED` Retenue · `SKIPPED` (no payslip that month → carried over) |

Generated on APPROVE; regenerated on edit while no installment is RETAINED.

### 8.3 `pay_period`

| Column | Type | Notes |
|---|---|---|
| period | CHAR(7) | `2026-11`; unique per company |
| year, month | SMALLINT | |
| start_date, end_date | DATE | from `period_first_day` |
| status | VARCHAR(8) | `OPEN` Ouverte · `CLOSED` Clôturée |
| closed_at, closed_by_id | | |
| accounting_entry_ref | VARCHAR(40) null | id returned by G-Accounting |

### 8.4 `pay_run` — a simulation execution

| Column | Type | Notes |
|---|---|---|
| period_id | UUID FK | |
| filters | JSONB | `{branch_id?, contract_type_id?, recompute_simulated: bool}` (UI "Lancer la simulation" sheet) |
| settings_snapshot | JSONB | hr_settings at run time |
| config_snapshot | JSONB | bases, allowances, deductions, scales + rule versions used |
| status | VARCHAR(10) | `QUEUED`, `RUNNING`, `DONE`, `FAILED` |
| progress | SMALLINT | 0–100, polled by UI (steps: Lecture des paramètres et barèmes → Chargement des contrats et éléments → Absences, congés, suspensions → Calcul des gains et assiettes → CNPS, IRPP, CAC, CFC, RAV, TDL → Prêts et retenues → Charges patronales → Écriture des bulletins) |
| step_label | VARCHAR(80) | current step text |
| payslips_created | INTEGER | "Simulation réussie · N bulletin(s) calculé(s)" |
| warnings | JSONB | e.g. inactive rule, missing CNPS number, salary below grid |
| error | TEXT null | |
| started_at / finished_at | TIMESTAMPTZ | |

### 8.5 `pay_payslip` — Bulletins (one row per contract per period)

| Column | Type | UI key | Notes |
|---|---|---|---|
| period_id | UUID FK | `period` | |
| run_id | UUID FK | | last run that computed it |
| contract_id | UUID FK | `contrat` | |
| person_id | UUID FK | `matricule` | denormalised |
| position_id, branch_id, department_id, grade_id, contract_type_id, category_id | UUID | `poste`, `agence`, `grade`, `typeContrat` | snapshot at computation (filters & report grouping) |
| pay_mode | VARCHAR(12) | `mode` | snapshot |
| bank_treasury_id / cash_treasury_id | UUID | | snapshot for payment generation |
| paid_days | NUMERIC(4,1) | `jours` | 30 − unpaid days |
| seniority_years | NUMERIC(5,2) | `anc` | |
| base_amount | NUMERIC(14,0) | `base` | prorated base salary line |
| allowances_amount | NUMERIC(14,0) | `avantages` | gross − base |
| gross | NUMERIC(14,0) | `brut` | |
| cnps_base | NUMERIC(14,0) | `salCnps` | capped |
| taxable_base | NUMERIC(14,0) | `salImp` | |
| irpp | NUMERIC(14,0) | `irpp` | for cumulative and DIPE |
| employee_deductions | NUMERIC(14,0) | `retenues` | |
| employer_charges | NUMERIC(14,0) | `charges` | |
| net | NUMERIC(14,0) | `net` | net à payer |
| employer_cost | NUMERIC(14,0) | | gross + charges (KPI "Coût employeur") |
| status | VARCHAR(10) | `statut` | `SIMULATED` Simulé · `VALIDATED` Validé · `CLOSED` Clôturé |
| settlement_status | VARCHAR(12) | `regle` | `UNPAID` Non · `IN_PROGRESS` En cours · `PAID` Oui (Réglé) |
| validated_at/by, closed_at/by | | | |
| unique | (period_id, contract_id) | | |

Indexes: `(period_id, status)`, `(person_id, period_id)`, `(period_id, branch_id)`.
Immutability: when CLOSED, a DB trigger rejects UPDATE except `settlement_status`.

### 8.6 `pay_payslip_line`

| Column | Type | Notes |
|---|---|---|
| payslip_id | UUID FK | |
| section | VARCHAR(10) | `GAIN`, `DEDUCTION`, `CHARGE` |
| code | VARCHAR(12) | allowance/deduction code (SALBASE, PRMANC, CNPS, PRET…) |
| label | VARCHAR(120) | as printed |
| base | NUMERIC(14,0) null | Base column |
| rate_label | VARCHAR(20) null | "4,2 %", "barème", "30 j" |
| rate | NUMERIC(7,4) null | |
| quantity | NUMERIC(8,2) null | |
| employee_amount | NUMERIC(14,0) | gain or retenue |
| employer_amount | NUMERIC(14,0) | part patronale (same row as deduction when the code has both) |
| source_type, source_id | | origin: contract_allowance, pay_item_assignment, leave_request, mission, loan, absence, suspension |
| rule_version | INTEGER null | |
| sort_order | SMALLINT | |
| taxable, cnps_subject | BOOLEAN | which bases the gain entered |

`pay_payslip_loan` — not needed: loan lines have `source_type='loan'`, and `pay_loan_installment.payslip_id` links back.

---

## 9. Tables — Payments, reports, notifications

### 9.1 `pay_payment` — Paiements

| Column | Type | Null | UI key | Rules |
|---|---|---|---|---|
| expense_type_id | UUID | no | `typeDepense` | |
| pay_mode | VARCHAR(12) | no | `mode` | |
| treasury_id | UUID | no | `tresor` | |
| beneficiary_kind | VARCHAR(10) | no | `beneficiaire` | `PERSON` Personnel · `PARTNER` Partenaire · `GROUP` Personnel (lot) |
| person_id | UUID | cond. | `personnel` | PERSON |
| partner_id | UUID | cond. | `partenaire` | PARTNER |
| reference | VARCHAR(30) | yes | `piece` (N° pièce) | auto `PC-NNNN` (cash) / `VIR-AAAA-NNN` (transfer) on validation if empty |
| payment_date | DATE | no | `date` | |
| amount | NUMERIC(14,0) | no | `montant` | > 0 |
| comments | TEXT | yes | `commentaires` | |
| period | CHAR(7) | yes | `period` | when generated from payroll |
| source_type, source_id | | yes | | leave / mission / training / loan / external_staff |
| status | VARCHAR(10) | no | `statut` | `DRAFT` Brouillon · `VALIDATED` Validé · `CANCELLED` Annulé |
| accounting_entry_ref | VARCHAR(40) | yes | | |

`pay_payment_payslip` — `(payment_id, payslip_id, amount)`; unique payslip_id among non-cancelled payments.

### 9.2 `rep_report_job`

| Column | Type | Notes |
|---|---|---|
| report | VARCHAR(20) | `ATTENDANCE`, `PAYROLL_BOOK`, `EXPENSES`, `STAFF_LIST`, `DIPE`, `PAYSLIPS_PDF` |
| params | JSONB | exactly the filter keys of the screen (§12.9) |
| format | VARCHAR(5) | `JSON` (preview), `CSV`, `XLSX`, `PDF`, `TXT` |
| status | VARCHAR(10) | QUEUED/RUNNING/DONE/FAILED |
| file_key | VARCHAR(255) null | S3 |
| row_count | INTEGER | |
| requested_by, requested_at, finished_at | | |

Small previews (< 2 000 rows) are synchronous; larger exports and PDF batches go through the job.

### 9.3 `rep_dipe_declaration`

| Column | Type | UI key |
|---|---|---|
| period_id | UUID | `mois` + `annee` |
| registration_code | VARCHAR(5) | `codeEnr` (C04) |
| dipe_number | VARCHAR(10) | `numDipe` |
| key1 | VARCHAR(2) | `cle1` |
| taxpayer_niu | VARCHAR(20) | `niu` |
| employer_number | VARCHAR(20) | `numEmp` |
| key2 | VARCHAR(2) | `cle2` |
| social_regime | VARCHAR(12) | `regime` — `GENERAL` Régime général · `AGRICULTURAL` Régime agricole · `DOMESTIC` Personnel domestique |
| days | SMALLINT | `jours` (30) |
| line_count | INTEGER | |
| totals | JSONB | brut, salCnps, IRPP, CAC, RAV, TDL, CFC |
| file_key | VARCHAR(255) | `{codeEnr}{numDipe}.txt` |
| status | VARCHAR(10) | `GENERATED`, `SUBMITTED` |
| generated_by/at | | |

Defaults pre-filled from `core_company` and `hr_settings`.

---

## 10. State machines

All transitions: `POST /api/hr/{resource}/{id}/{action}/` with optional `{"note": "...", ...}`. Bulk: `POST /api/hr/{resource}/bulk/{action}/ {"ids": [...]}` → returns `{done: [...], skipped: [{id, reason}]}` (UI toast "N élément(s) ignoré(s) : statut incompatible").

### 10.1 Person (`hr_person.status`)

| Action | UI label | From | To | Input | Side effects |
|---|---|---|---|---|---|
| `deactivate` | Désactiver | ACTIVE | INACTIVE | confirm | blocked if a contract is ACTIVE or SUSPENDED → `409` |
| `reactivate` | Réactiver | INACTIVE | ACTIVE | | |

### 10.2 Contract

| Action | UI label | From | To | Input | Side effects |
|---|---|---|---|---|---|
| `suspend` | Suspendre le contrat | ACTIVE | SUSPENDED | `note` (Motif, required) | excluded from next simulation |
| `resume` | Lever la suspension | SUSPENDED | ACTIVE | | |
| `stop` | Arrêter le contrat | ACTIVE, SUSPENDED | STOPPED | `stop_reason` (6 choices), `stopped_on` | final settlement computed (§11.10); pending loans flagged; future career moves cancelled |
| `reopen` | Invalider l'arrêt | STOPPED | ACTIVE | | only if no CLOSED period after `stopped_on` and no other non-stopped contract for the person |

### 10.3 External staff / Internship

| Action | Label | From | To |
|---|---|---|---|
| `start` | Démarrer / Démarrer le stage | PENDING | ACTIVE |
| `end` | Terminer / Terminer le stage | ACTIVE | ENDED |
| `reset` | Invalider | ACTIVE, ENDED | PENDING |

### 10.4 Leave request

| Action | Label | From | To | Input | Side effects |
|---|---|---|---|---|---|
| `approve` | Valider | PENDING | APPROVED | | if pay_mode PAYROLL ⇒ CONGE line in that period's payslip |
| `reject` | Rejeter | PENDING | REJECTED | `note` required | |
| `reset` | Invalider | APPROVED, REJECTED | PENDING | | blocked if pay_period CLOSED |
| `pay` | Marquer l'allocation payée | APPROVED | PAID | confirm | non-payroll mode ⇒ create `Payment(expense=LEAVE_ALLOWANCE, DRAFT)`; payroll mode ⇒ nothing extra |

### 10.5 Absence

| `validate` | Valider | ENTERED | VALIDATED |
|---|---|---|---|
| `reset` | Invalider | VALIDATED | ENTERED (blocked if period CLOSED) |

### 10.6 Suspension

| `lift` | Lever la suspension | ACTIVE | LIFTED |
|---|---|---|---|
| `reset` | Invalider | LIFTED | ACTIVE |

Only ACTIVE suspensions generate a payroll deduction.

### 10.7 Career move / Transfer

| Action | Label | From | To | Side effects |
|---|---|---|---|---|
| `apply` | Valider et appliquer | PENDING | APPLIED | snapshot contract fields into `previous_values`, write new values (or schedule on effective date) |
| `reset` | Invalider | APPLIED | PENDING | restore `previous_values` if no later move/transfer was applied (else `409`) |
| `cancel` | Annuler | PENDING | CANCELLED | |

### 10.8 Mission

| Action | Label | From | To | Side effects |
|---|---|---|---|---|
| `validate` | Valider | DRAFT | VALIDATED | |
| `reset` | Invalider | VALIDATED | DRAFT | |
| `pay` | Payer les frais | VALIDATED | PAID | non-payroll ⇒ `Payment(MISSION_FEES, DRAFT, reference=order_no)` |
| `cancel` | Annuler | DRAFT | CANCELLED | |

### 10.9 Training

| `start` | Démarrer | PLANNED | IN_PROGRESS |
|---|---|---|---|
| `finish` | Valider la fin | IN_PROGRESS | DONE |
| `reset` | Invalider | IN_PROGRESS, DONE | PLANNED |
| `cancel` | Annuler | PLANNED | CANCELLED |

### 10.10 Loan

| Action | Label | From | To | Side effects |
|---|---|---|---|---|
| `approve` | Valider | PENDING | APPROVED | generate installments; draft disbursement payment |
| `reject` | Rejeter | PENDING | REJECTED | |
| `reset` | Invalider | APPROVED, REJECTED | PENDING | blocked if an installment is RETAINED |
| `settle` | Solder | APPROVED | REPAID | `repaid_amount = total_due`; remaining installments SKIPPED |
| (auto) | | APPROVED | REPAID | when remaining = 0 at period close |

### 10.11 Payslip and period

```
SIMULATED ──validate──▶ VALIDATED ──close period──▶ CLOSED
    ▲                       │                          │
    └──────invalidate───────┘◀────reopen period───────┘
SIMULATED ──delete──▶ (removed)
```

| Action | Endpoint | Rule |
|---|---|---|
| simulate | `POST /payroll/periods/{p}/simulate/` | period OPEN; recomputes SIMULATED payslips matching filters; never touches VALIDATED |
| validate | `POST /payroll/payslips/bulk/validate/` | ids or `{period, filters}` (UI: no selection = whole filtered list) |
| invalidate | `…/bulk/invalidate/` | VALIDATED and `settlement_status = UNPAID` only |
| recompute (row) | `POST /payroll/payslips/{id}/recompute/` | SIMULATED only |
| delete | `…/bulk/delete/` | SIMULATED only |
| close | `POST /payroll/periods/{p}/close/` | 100 % of the period's payslips VALIDATED, else `409` "N bulletin(s) sont encore simulés" |
| reopen | `POST /payroll/periods/{p}/reopen/` | role ADMIN only; payslips → VALIDATED; loan retentions reversed; accounting entry reversed; blocked if any payslip PAID |

### 10.12 Payment

| `validate` | Valider | DRAFT | VALIDATED | linked payslips → PAID; accounting entry |
|---|---|---|---|---|
| `reset` | Invalider | VALIDATED | DRAFT | payslips → IN_PROGRESS; entry reversed |
| `cancel` | Annuler | DRAFT | CANCELLED | linked payslips → UNPAID |

---

## 11. Business rules and calculations

### 11.1 Matricule generation

```
if settings.matricule_mode == AUTO and not payload.matricule:
    with lock(sequence MATRICULE):
        n = settings.matricule_last + 1
        matricule = format.replace("{0000}", str(n).zfill(size))   # MAT{0000} → MAT0663
        settings.matricule_last = n
```
MANUAL mode: matricule required and unique. Changing the mode never renumbers existing persons. External staff `EXT{0000}`, interns `STG{0000}`, mission orders `OM-{YYYY}-{000}` use `core_number_sequence`.

### 11.2 Seniority

`seniority_years = (period_end − contract.hired_on) / 365.25` (UI shows 1 decimal, "2,5 ans").

### 11.3 Payroll engine — `compute_payslip(contract, period)`

Executed for every contract where `status = ACTIVE`, `start_date ≤ period.end_date`, `end_date is null or end_date ≥ period.start_date`, filtered by run filters, and with no existing payslip in VALIDATED/CLOSED.

**Step 1 — Context.** Load settings snapshot, salary bases, allowances, deductions, scales, rule versions.

**Step 2 — Paid days.**
```
unpaid_days  = Σ overlap_days(absence, period) for absences VALIDATED and paid = false
             + Σ suspension.days for suspensions ACTIVE with pay_period = period
             + days before contract start / after contract end inside the period (entry/exit prorata)
unpaid_days  = min(30, unpaid_days)
paid_days    = 30 − unpaid_days          # 30-day commercial month
ratio        = paid_days / 30
```

**Step 3 — Gains (lines section GAIN), in this order:**

| # | Code | Amount | Source |
|---|---|---|---|
| 1 | SALBASE | `round(base_salary × ratio)`; rate_label "{paid_days} j"; base = base_salary | contract |
| 2 | PRMANC | if seniority ≥ 2: `rate = 4 + floor((seniority − 2)/2) × 2` %; `round(base_salary × rate/100 × ratio)` | rule PRMANC (params seuil=2, taux=4, pas=2) |
| 3 | contract allowances | each `hr_contract_allowance`: `amount × ratio` if allowance.prorata else amount | contract |
| 4 | assignments | each `pay_item_assignment` PERMANENT or VARIABLE with period = current | Éléments de paie |
| 5 | CONGE | `leave_allowance(leave)` for leaves APPROVED/PAID with pay_mode PAYROLL and pay_period = current | Congés |
| 6 | MISSION | `fees` for missions VALIDATED/PAID with pay_mode PAYROLL and pay_period = current (non-taxable, non-CNPS) | Missions |
| 7 | MOIS13 | base_salary, if month = 12 and settings.thirteenth_month | Paramétrage |
| 8 | AUTO allowances | evaluate rule (e.g. AVTGNAT) | Réglementations |

`gross = Σ gains`; zero lines are not stored.

**Step 4 — Bases.** For each salary base: `base_amount(code) = min(Σ gain lines whose allowance ∈ base.items, base.ceiling or ∞)`.
`SALCNPS` ceiling = settings.cnps_ceiling (750 000).

**Step 5 — Employee deductions (section DEDUCTION), ordered by `sort_order`:**

| Code | Formula (default Cameroon configuration) |
|---|---|
| CNPS | `round(SALCNPS × 4.2 %)` |
| IRPP | if gross ≥ 62 000: `annual_net = SALIMP × 12 × (1 − 0.30) − CNPS × 12 − 500 000`; `IRPP = round(scale_IRPP(max(0, annual_net)) / 12)`; else 0 |
| CAC | `round(IRPP × 10 %)` (base = IRPP line) |
| CFC | `round(gross × 1 %)` |
| RAV | `scale_RAV_fixed(gross)` |
| TDL | `scale_TDL_fixed(base_salary)` |
| MUTUELLE | `round(SALBASE × 2 %)` when attributed (MANUAL deduction assigned) |
| PRET / LOYER / RATION | for each loan APPROVED, `to_repay`, `start_period ≤ period`, remaining > 0: `min(remaining, installment)` |
| ABSENCE (info) | unpaid days are already removed from SALBASE (ratio); no separate negative line. The payslip header shows "N j payés". |

`employee_deductions = Σ`; `net = gross − employee_deductions`. If `net < 0`, loan lines are reduced first (carry-over to next installment) and a warning is added to the run.

**Step 6 — Employer charges (section CHARGE):**

| Code | Formula |
|---|---|
| CNPS (PVID) | `round(SALCNPS × 4.2 %)` |
| CNPSPF | `round(SALCNPS × 7 %)` |
| CNPSAT | `round(SALCNPS × 1.75 %)` (risk group A; rate per company in deduction config) |
| CFC | `round(gross × 1.5 %)` |
| FNE | `round(gross × 1 %)` |

`employer_charges = Σ`; `employer_cost = gross + employer_charges`.
On the payslip, a deduction and a charge with the same code are printed on one row (Retenue + Part patronale columns).

**Step 6 bis — Generic evaluation** (what the code really does, the table above being the seeded configuration):
```
for d in deductions (sorted):
    base = base_amount(d.base) if d.base else (line(d.depends_on).amount if d.depends_on else 0)
    if d.rule:    amt = eval_rule(d.rule_version, ctx)
    elif d.scale: amt = d.scale.apply(base)
    else:         amt_emp = base × d.rate_employee/100 ; amt_pat = base × d.rate_employer/100
```

**Step 7 — Persist.** Upsert payslip (status SIMULATED, settlement UNPAID) and replace its lines in one transaction.

**Scale application:**
```
PROGRESSIVE: Σ over brackets b with x > b.low−1: (min(x, b.high) − (b.low − 1 if b.low > 0 else 0)) × b.rate/100
FIXED:       fixed_amount of the bracket where low ≤ x ≤ high (0 if none)
```
Seed IRPP brackets (annual): 0–2 000 000 @10 %, 2 000 001–3 000 000 @15 %, 3 000 001–5 000 000 @25 %, > 5 000 000 @35 %.

**Worked example (from the prototype, Directeur RH, Novembre 2026):** base 544 000, seniority 2.5 y → PRMANC 4 % = 21 760; INDTRANS 15 000; PRISQ 8 000; INDLOG 150 000 → gross 738 760. SALCNPS = 723 760 (INDTRANS excluded) → CNPS 30 398; IRPP 77 099; CAC 7 710; CFC 7 388; RAV 9 750; TDL 2 500 → deductions 134 845, net 603 915. Charges: 30 398 + 50 663 + 12 666 + 11 081 + 7 388 = 112 196. **Use as a unit-test fixture.**

### 11.4 Payroll run concurrency

- One running simulation per period: Redis lock `payroll:sim:{company}:{period}`; second request → `409 SIMULATION_RUNNING`.
- Simulation, validate, invalidate, delete and close take a `SELECT … FOR UPDATE` on `pay_period`.
- Simulation processes contracts in chunks of 200 inside short transactions and updates `pay_run.progress`.

### 11.5 Leaves

1. **Working days** `working_days(start, end)` = days in [start, end] excluding Sundays and dates covered by `hr_holiday` (Saturday counts as worked, per the default schedule).
2. **Annual entitlement** = `leave_days_per_month × 12 + scale_CONGE_fixed(seniority)` (majoration: 5–9 y +2 d, 10–14 y +4 d, ≥ 15 y +6 d).
3. **Taken** = Σ days of ANNUAL leaves APPROVED/PAID in the reference year (from `leave_ref_month`) + absences with `charged_to_leave`. **Balance** = entitlement − taken. Warning when requested > balance (annual leave only).
4. **Allowance** = `(base_salary + Σ contract allowances in SALCONGE) / 26 × days × leave_allowance_pct/100` (prototype formula). Target formula (legal): average of SALCONGE over the last 12 months / 26 × days — switch via setting `leave_allowance_method ∈ {CURRENT, AVERAGE_12M}`.
5. Maternity: 14 weeks (98 days); allowance paid by CNPS → no payroll gain; payslip shows 0 paid days unless company top-up configured.
6. Eligibility: no annual leave before `leave_enjoy_after_months` of service (warning).

### 11.6 Absences

- Choosing a permission pre-fills paid/justified and end date; `days` > permission days ⇒ warning.
- Payroll impact only when VALIDATED and `paid = false`: deduction through paid days (§11.3 step 2). Calculated box "Retenue au bulletin" = `round(base_salary / 30 × days)`.
- `charged_to_leave` ⇒ added to "Déjà pris" in leave balance.
- No overlap with an APPROVED leave of the same person.

### 11.7 Career moves and transfers

- Pre-fill on person selection: current position, grade, category, base salary, schedule.
- Validation: DEMOTION requires lower grade order; PROMOTION should have higher grade order or higher salary (warning otherwise); base salary ≥ category minimum (grid rule).
- Apply: write contract fields, keep `previous_values`; audit "Promotion appliquée : {poste}, {salaire} XAF".
- Payslips simulated after the effective date use the new values; if effective date is mid-month, v1 applies the new salary for the whole month (documented limitation; v2 prorata).

### 11.8 Loans

- `total_due = round(amount × (1 + interest/100))`; `installment = ceil((total_due − advance) / months)`.
- Warning when installment > `loan_max_ratio × base_salary` ("Mensualité trop élevée" vs "Conforme").
- Retention happens in payroll (§11.3 step 5); `repaid_amount` and installment status are updated **only at period close**; reopening reverses them.
- Remaining 0 at close ⇒ status REPAID automatically.

### 11.9 Rule expression language (Réglementations)

- Safe interpreter (e.g. `simpleeval` with whitelisted functions, or a small DSL). Never Python `eval`/`exec`.
- Available variables: `SALBASE`, `SALBRUT`, `SALIMP`, `SALCNPS`, `CNPS_SAL`, `ANCIENNETE` (years), `ENFANTS`, `JOURS_PAYES`, `MOIS`, `ANNEE`, `p.<param>` (from `params` string), function `bareme(code, x)`, `min`, `max`, `round`, `floor`, `ceil`, `if/else`, `return`.
- Time limit 50 ms per evaluation; result coerced to Decimal ≥ 0.
- The prototype stores JavaScript-like source; the backend accepts the same syntax subset (assignments with `const`, `if`, `return`, arithmetic) — the parser normalises it.

### 11.10 Final settlement (Arrêter le contrat)

On `stop`, compute a draft settlement (not a payslip yet; produced in the last period's run with flag `is_final`):

| Item | Rule |
|---|---|
| Salary prorata | paid days up to `stopped_on` |
| Unused leave | balance × daily rate (allowance formula) |
| Notice indemnity | per convention, configurable (v1: manual line) |
| Dismissal indemnity (`DISMISSAL`) | scale INDLIC on seniority: % of monthly SALRET per year (2–5 y 30 %, 6–10 y 35 %, 11–15 y 40 %, ≥ 16 y 45 %) |
| Retirement indemnity (`RETIREMENT`) | scale INDRET |
| Outstanding loans | remaining deducted from settlement (capped at net) |

Endpoint `GET /contracts/{id}/final-settlement` returns the breakdown.

### 11.11 HR alerts (daily job, also dashboard)

| Kind | Condition | Title |
|---|---|---|
| CONTRACT_END | ACTIVE contract with end_date, `0 ≤ end − today ≤ notif_contract_end_days` | Fin de contrat · NOM Prénom — "{type} se termine le {date}" |
| TRIAL_END | `0 ≤ trial_end − today ≤ notif_trial_end_days` | Fin de période d'essai |
| BIRTHDAY | next birthday within `notif_birthday_days` (dashboard shows up to 20 days) | Anniversaire |
| DOC_EXPIRY | id_card/passport/licence/attachment expires within `notif_doc_expiry_days` or already expired | CNI à renouveler — "Expire le {date}" |
| LEAVE_START | approved leave starts within `notif_leave_start_days` | Départ en congé |
| LEAVE_TO_VALIDATE | leave PENDING | Congé à valider — "{type} · {n} j à partir du {date}" |
| RETIREMENT | age reaches `retirement_age` within `notif_retirement_months` | Départ à la retraite — "{age} ans · âge légal {n} ans" |
| STEP_ADVANCE | every `step_delay_years` since hire/last move, within `notif_step_days` | Avancement d'échelon |

Sorted by `sort_key` (days until due; validations first).

### 11.12 Dashboard KPIs (`GET /api/hr/dashboard/?period=YYYY-MM`)

| KPI | Definition |
|---|---|
| Permanents | contracts ACTIVE whose type kind = PERMANENT |
| Temporaires | contracts ACTIVE, kind TEMPORARY |
| Stagiaires | internships ACTIVE |
| Sous-traitants | external staff ACTIVE |
| Masse salariale {year} | Σ gross of payslips VALIDATED or CLOSED in the year |
| Net à payer · {mois} | Σ net of payslips of the period (+ count) |
| Évolution | per month Jan→current: Σ gross, Σ net, flag `has_simulated` ("(simulé)") |
| Effectif par agence | count ACTIVE contracts per branch, sorted desc |
| Paiements | last 7 payments by date desc |
| Alertes | top alerts (§11.11) + total count |
| Subtitle | count ACTIVE contracts, period status (préparation/clôturée), alert count |

Cached 5 min in Redis; invalidated on period close/reopen and payment validation.

### 11.13 Attendance sheet codes (Fiche de présence)

Per person per day, first match wins: future date → blank; Sunday or holiday → `•`; approved/paid leave → `C`; absence → `J` (justified) or `A`; validated/paid mission → `M`; training → `F`; active suspension → `S`; otherwise `P`. Weekly mode: count of `P` per 7-day block. Totals: Présences, Absences (A + J). Respect `report_*` settings to hide categories.

---

## 12. REST API

### 12.1 Conventions

- Base path `/api/hr/` (config, people, events), `/api/payroll/`, `/api/reports/`. JSON, UTF-8.
- Auth: session cookie (same-origin SPA) or JWT (`Authorization: Bearer`). CSRF on unsafe methods for session auth.
- Company scoping: header `X-Company-Id` (or user default).
- List: `?search=&status=&ordering=field|-field&page=1&page_size=10` (sizes 5, 10, 25, 50; max 200). Response:
```json
{ "count": 46, "page": 1, "page_size": 10, "results": [ ... ],
  "facets": { "status": { "ACTIVE": 44, "SUSPENDED": 1, "STOPPED": 1 } },
  "totals": { "amount": 425000, "installment": 116500, "remaining": 299500 } }
```
  `facets` feed the segmented filter counters; `totals` feed table footers (Prêts, Paiements, Salaires).
- Every object returns `id`, `version`, business fields with both code and label (`status`, `status_label`), and `allowed_actions: ["approve","reject"]` computed server-side → the UI builds the ••• menu and bulk bar from it.
- Errors:
```json
{ "code": "VALIDATION_ERROR", "message": "Vérifiez les champs signalés",
  "fields": { "end_date": ["La date de fin précède la date de début"] } }
```
  Codes: `VALIDATION_ERROR` 400, `NOT_AUTHENTICATED` 401, `PERMISSION_DENIED` 403, `SYSTEM_RECORD` 403, `NOT_FOUND` 404, `INVALID_STATE` 409, `IN_USE` 409, `PERIOD_CLOSED` 409, `CONFLICT_VERSION` 409, `SIMULATION_RUNNING` 409, `UNPROCESSABLE` 422 (business rule), warnings returned in `warnings: []` with 200/201.
- Idempotency: `Idempotency-Key` header accepted on POST actions (simulate, generate payments, bulk).
- Generic sub-endpoints on every resource: `GET /{id}/history/` (audit timeline), `POST /{id}/duplicate/`, `POST /{id}/attachments/` (multipart: file, doc_type), `GET /{id}/attachments/`.
- Lookups for selects: `GET /api/hr/lookups/?names=branches,departments,positions,grades,categories,schedules,treasuries,partners,contract_types,allowances,deductions,bases,scales,rules,permissions,persons_active` (single round-trip, cached 60 s).
- Global search (⌘K): `GET /api/hr/search/?q=` → `{screens: [] (client-side), persons: [{matricule, name}], records: [...]}` using trigram index.

### 12.2 Configuration endpoints

| Screen | Endpoints | Extra |
|---|---|---|
| Paramétrage | `GET/PUT /api/hr/settings/` | `GET /settings/versions/` |
| Départements | CRUD `/api/hr/departments/` | `?tree=1` returns nested |
| Postes | CRUD `/api/hr/positions/` | |
| Trésorerie | CRUD `/api/hr/treasuries/` | `?kind=BANK|CASH` |
| Grades | CRUD `/api/hr/grades/` | default ordering `sort_order` |
| Partenaires | CRUD `/api/hr/partners/` | |
| Types de contrat | CRUD `/api/hr/contract-types/` | |
| Types de dépense | CRUD `/api/hr/expense-types/` | DELETE system → 403 |
| Assiettes | CRUD `/api/hr/salary-bases/` (items as `allowance_ids[]`) | no DELETE |
| Avantages | CRUD `/api/hr/allowances/` | `?kind=`; no DELETE (deactivate) |
| Retenues | CRUD `/api/hr/deductions/` | `?kind=`; no DELETE |
| Permissions | CRUD `/api/hr/leave-permissions/` | |
| Emploi du temps | CRUD `/api/hr/schedules/` | `GET/PUT /schedules/{id}/slots/` (body `{"Lundi": ["08h00-12h00","14h30-18h00","",""], …}`) → returns `weekly_total_hours` |
| Barèmes | CRUD `/api/hr/scales/` | `GET/PUT /scales/{id}/brackets/`, `POST /scales/{id}/test/ {"amount": 3500000}` |
| Réglementations | CRUD `/api/hr/rules/` | `POST /rules/{id}/test/ {"contract_id"?, "period"?}`, `GET /rules/{id}/versions/` |
| Jours non-ouvrables | CRUD `/api/hr/holidays/` | `?year=` |
| Grille | CRUD `/api/hr/salary-categories/` | |

### 12.3 People endpoints

| Endpoint | Notes |
|---|---|
| CRUD `/api/hr/persons/` | wizard posts the whole object at "Créer"; `POST /persons/validate-step/ {step, data}` optional per-step server validation (UI validates client-side) |
| `POST /persons/{id}/deactivate/`, `/reactivate/` | |
| `GET /persons/{id}/dossier/` | header (identity + current contract + status), overview cards, last 5 payslips |
| `GET /persons/{id}/timeline/` | merged events: contract audit, career moves, transfers, leaves, absences, missions, trainings, suspensions, hiring — sorted desc (Historique tab) |
| CRUD `/api/hr/persons/{id}/experiences/`, `/educations/`, `/children/` | inline add/remove in Dossier |
| `GET/POST /persons/{id}/documents/` | = attachments with person_id |
| CRUD `/api/hr/contracts/` | body includes `allowances: [{allowance_id, amount}]`; `POST /contracts/preview/` returns calc box; `?status=&branch=&position=&contract_type=&department=&grade=` |
| `POST /contracts/{id}/suspend|resume|stop|reopen/` | stop body `{stop_reason, stopped_on, note}` |
| `GET /contracts/{id}/final-settlement/` | |
| `GET /contracts/{id}/document.pdf` | generated contract (legacy "generer/type/CONTRAT") |
| CRUD `/api/hr/external-staff/` + `start|end|reset` | |
| CRUD `/api/hr/internships/` + `start|end|reset`; `GET /internships/{id}/certificate.pdf` | |

### 12.4 Event endpoints

| Endpoint | Actions | Helpers |
|---|---|---|
| `/api/hr/leaves/` | approve, reject, reset, pay | `GET /leaves/balance/?person=&date=`, `POST /leaves/preview/ {person, start, end, type}` → `{days, allowance, entitlement, taken, balance}` |
| `/api/hr/absences/` | validate, reset | `POST /absences/preview/` → `{deduction, leave_impact}` |
| `/api/hr/suspensions/` | lift, reset | |
| `/api/hr/career-moves/` | apply, reset, cancel | `GET /career-moves/prefill/?person=` |
| `/api/hr/transfers/` | apply, reset, cancel | |
| `/api/hr/missions/` | validate, reset, pay, cancel | `GET /missions/{id}/order.pdf` |
| `/api/hr/trainings/` | start, finish, reset, cancel | |

All support `bulk/{action}/` for actions without required input (approve, validate, reset, pay, lift, apply, start, finish) and `bulk/delete/`.

### 12.5 Payroll endpoints

| Endpoint | Purpose |
|---|---|
| `GET /api/payroll/periods/?year=` | period list with status |
| `GET /api/payroll/periods/{YYYY-MM}/summary/?type=&branch=&position=&contract_type=&settled=&search=` | KPI tiles: status, counts by status, gross, net, charges, employer cost |
| `POST /api/payroll/periods/{p}/simulate/` | body `{branch_id?, contract_type_id?, recompute_simulated: true}` → `202 {run_id}` |
| `GET /api/payroll/runs/{id}/` | `{status, progress, step_label, payslips_created, warnings}` (poll every 500 ms or WebSocket `ws/payroll/runs/{id}`) |
| `GET /api/payroll/payslips/?period=&type=GLOBAL|FINAL|SIMULATED&status=&branch=&position=&contract_type=&settled=&search=&page=` | "Paie globale / définitive / simulée" = all / VALIDATED+CLOSED / SIMULATED; response `totals` (base, allowances, gross, deductions, charges, net) |
| `GET /api/payroll/payslips/{id}/` | full payslip: header (company, NIU, CNPS employer, employee, matricule, CNPS no, position, category, branch, seniority, pay mode, paid days, status), lines by section, totals, YTD cumulatives (gross, IRPP), CNPS base, taxable base |
| `GET /api/payroll/payslips/{id}.pdf` | printable payslip |
| `POST /api/payroll/payslips/{id}/recompute/` | |
| `POST /api/payroll/payslips/bulk/validate|invalidate|delete/` | body `{ids}` or `{period, filters}` |
| `POST /api/payroll/periods/{p}/close/` · `/reopen/` | |
| CRUD `/api/payroll/pay-items/` | `?contract=&allowance=&kind=&period=` |
| `POST /api/payroll/pay-items/bulk/` | `{mode: "BY_PERSON"|"BY_ELEMENT", kind, period?, contract_id? , allowance_id?, upsert: [{contract_id, allowance_id, amount}], delete: [ids]}` |
| `GET /api/payroll/pay-items/available/?mode=&contract=&allowance=&kind=&period=&search=` | left list of the dual-list screen |
| CRUD `/api/payroll/loans/` + approve, reject, reset, settle | `POST /loans/preview/` → `{total_due, installment, max_installment, compliant}`; `GET /loans/{id}/schedule/` (Échéancier) |
| CRUD `/api/payroll/payments/` + validate, reset, cancel | `POST /payments/generate-from-payroll/ {period}` → one DRAFT payment per treasury (cash → main cash, transfer → employee's bank) from VALIDATED/CLOSED UNPAID payslips; payslips → IN_PROGRESS; `GET /payments/{id}/voucher.pdf` (Pièce de caisse / Ordre de virement) |
| `POST /api/payroll/payments/generate-external/ {period}` | periodic external staff & interns |

### 12.6 Request examples

#### 12.6.1 Bulk attribution (Éléments de paie, Par personnel, Variable)
```http
POST /api/payroll/pay-items/bulk/
{
  "mode": "BY_PERSON", "kind": "VARIABLE", "period": "2026-11",
  "contract_id": "6f1…",
  "upsert": [ {"allowance_code": "HS", "amount": 18500}, {"allowance_code": "PREND", "amount": 25000} ],
  "delete": ["a91…"]
}
→ 200 { "assigned": [...], "total": 43500 }
→ 409 PERIOD_CLOSED  "Clôturée · lecture seule"
```

#### 12.6.2 Simulation
```http
POST /api/payroll/periods/2026-11/simulate/
{ "branch_id": null, "contract_type_id": null, "recompute_simulated": true }
→ 202 { "run_id": "r-…" }
GET /api/payroll/runs/r-…/
→ { "status": "DONE", "progress": 100, "payslips_created": 46,
    "warnings": [ {"code": "MISSING_CNPS_NO", "person": "MAT0660"} ] }
```

#### 12.6.3 Contract creation
```http
POST /api/hr/contracts/
{ "person_id": "…", "contract_type": "CDI", "grade_id": "…", "hired_on": "2026-11-18",
  "start_date": "2026-11-18", "trial_end_date": "2027-02-17", "end_date": null,
  "is_retired": false, "leave_days_per_month": 1.5, "leave_allowance_pct": 100,
  "branch_id": "…", "department_id": "…", "position_id": "…", "schedule_id": "…",
  "pay_kind": "MONTHLY", "category_id": "…", "base_salary": 78350, "monthly_hours": 173.33,
  "pay_mode": "CASH", "cash_treasury_id": "…",
  "allowances": [ {"allowance_code": "INDTRANS", "amount": 15000} ] }
→ 201 { …, "summary": {"estimated_gross": 93350, "category_minimum": 78350, "grid_compliance": "Conforme"} }
```

#### 12.6.4 Workflow with input
```http
POST /api/hr/contracts/{id}/stop/
{ "stop_reason": "RESIGNATION", "stopped_on": "2026-11-30", "note": "Lettre reçue le 15/11" }
POST /api/hr/leaves/{id}/reject/   { "note": "Période de forte activité" }
```

### 12.7 Reports endpoints

| Screen | Endpoint | Params (UI keys) |
|---|---|---|
| Fiche de présence | `GET /api/reports/attendance/` | `contract_type`(typeContrat), `branch`(agence), `position`(poste), `department`(dep), `mode=DAY|WEEK`(affichage), `month`, `year` |
| Fiche de paie (livre de paie) | `GET /api/reports/payroll-book/` | `branch`, `position`, `grade`, `pay_mode`, `group_by=branch|position|pay_mode`(grouper), `status`, `month`, `year` (+ legacy range `from_period`,`to_period`, `retired`, `treasury`, `person`) |
| Fiche des dépenses | `GET /api/reports/expenses/` | `expense_type`(type), `pay_mode`, `treasury`(tresor), `status`, `date_from`(du), `date_to`(au) |
| Liste du personnel | `GET /api/reports/staff/` | `list=ALL|EMPLOYEES|EXTERNAL|INTERNS`(liste), `birth_country`(pays), `sex`, `marital_status`(civil) |
| Télé-déclaration | `POST /api/reports/dipe/` | `registration_code`, `dipe_number`, `key1`, `taxpayer_niu`, `employer_number`, `key2`, `social_regime`, `month`, `year`, `days` → preview + file |

Each accepts `format=json|csv|xlsx|pdf` (DIPE: `txt`). JSON shape: `{title, subtitle, generated_at, generated_by, columns:[…], groups:[{label, rows:[…], subtotal:{…}}], totals:{…}, legend?}`. CSV: `;` separator, UTF-8 BOM (Excel FR).

Payroll book columns: Matricule, Nom, Brut, CNPS, IRPP+CAC, Autres retenues, Net, Charges patronales; group subtotals + "Total général".

### 12.8 Dashboard & misc

`GET /api/hr/dashboard/?period=`, `GET /api/hr/alerts/?limit=`, `POST /api/hr/alerts/{id}/read/`.

---

## 13. Roles and permissions

### 13.1 Roles

| Role | Description |
|---|---|
| ADMIN | everything, incl. reopen period, settings, rules |
| DRH | all HR + approve leaves/moves + read payroll |
| HR_OFFICER (Gestionnaire RH) | create/edit HR records, cannot apply career moves or stop contracts |
| PAYROLL_OFFICER (Gestionnaire paie) | pay items, loans, simulate/validate payslips, close period, reports |
| TREASURER (Trésorier) | payments validate/invalidate, read payslips totals |
| AUDITOR (Lecteur) | read-only everything, exports |

### 13.2 Matrix (C create · R read · U update · D delete · A actions)

| Resource | ADMIN | DRH | HR_OFFICER | PAYROLL | TREASURER | AUDITOR |
|---|---|---|---|---|---|---|
| Settings, bases, allowances, deductions, scales, rules | CRUDA | R | R | RU (bases/scales) | R | R |
| Other configuration | CRUD | CRUD | R | R | R (treasuries RU) | R |
| Persons, contracts | CRUDA | CRUDA | CRU + suspend/resume | R | R (pay mode) | R |
| Leaves, absences, suspensions | CRUDA | CRUDA | CRU + validate absence | R | R | R |
| Career moves, transfers | CRUDA | CRUDA | CRU | R | — | R |
| Missions, trainings | CRUDA | CRUDA | CRU | R | A (pay) | R |
| Pay items, loans | CRUDA | R + approve loan | R | CRUDA | R | R |
| Payslips simulate/validate/invalidate/delete | A | R | — | A | R | R |
| Close period | A | — | — | A | — | — |
| Reopen period | A | — | — | — | — | — |
| Payments | CRUDA | R | — | CRU + generate | A (validate/reset/cancel) | R |
| Reports, DIPE | R | R | R (no payroll book) | R | R (expenses) | R |

Separation of duties: the user who validated payslips cannot validate the payment of the same period (configurable flag `sod_payroll_payment`).

### 13.3 Data scope

`core_user_branch_scope` restricts lists, reports and actions to selected agences. Salary amounts are masked (`null`) for roles without payroll read permission (HR_OFFICER sees contracts without `base_salary` unless granted `view_salary`).

---

## 14. Background jobs and integrations

### 14.1 Celery tasks

| Task | Trigger | Description |
|---|---|---|
| `payroll.simulate_period` | API | §11.3, progress updates |
| `payroll.close_period` | API (sync if < 500 payslips) | lock, loan retentions, accounting export |
| `hr_alerts.compute_daily` | beat 02:00 | §11.11, upsert notifications |
| `hr_events.apply_scheduled_moves` | beat 02:10 | apply career moves/transfers whose effective date = today |
| `hr_people.expire_contracts` | beat 02:20 | ACTIVE contracts past `end_date` → notification (not auto-stop) |
| `reports.build_export` | API | large CSV/XLSX/PDF |
| `core.scan_attachment` | upload | antivirus (ClamAV) |
| `accounting.push_outbox` | every minute | retries journal entries to G-Accounting |

### 14.2 G-Accounting integration (OHADA)

Written to `acc_outbox(event, payload JSONB, status, attempts, last_error)`; consumer posts to G-Accounting.

**Payroll closure entry (OD Salaires, one per period, by branch analytic code):**

| Account | Debit | Credit |
|---|---|---|
| 661x (per allowance `gl_charge1`) | Σ gains | |
| 664 (employer charges) | Σ charges | |
| 422 Personnel, rémunérations dues | | Σ net |
| 431 CNPS | | CNPS employee + employer |
| 447 État, impôts retenus (IRPP, CAC, CFC, RAV, TDL) | | Σ |
| 421 Personnel, avances et acomptes | | Σ loan retentions |
| 43x Mutuelle / partners | | Σ |

**Payment validation:** debit 422 (or 421 for loan disbursement, 6612/6251/633 for direct expenses), credit 52x/57x (treasury `gl_account`). Invalidate ⇒ reversal entry.

### 14.3 File generation

PDF via WeasyPrint from HTML templates (payslip, attestation, ordre de mission, voucher, contract, reports); stored in S3 with 7-day pre-signed URLs; payslip PDFs of CLOSED periods are archived permanently.

---

## 15. Reference data (seed)

Loaded by migration `0002_seed_reference` per new company.

| Table | Rows |
|---|---|
| contract types | CDI (Permanent), CDD (Temporaire, 12 mois, 1 fois), TEMP (3 mois, 2 fois), OCCAS (1 fois), SAISON (6 mois, aucun) |
| grades | 11 rows §6.6 |
| salary categories | 14 rows §6.3 |
| schedules | DEFAUT (40 h: Lun–Ven 08h00-12h00 / 14h30-18h00, Sam 09h30-12h00), ROUL (48 h, nuit, roulement chauffeurs) |
| permissions | 4 rows §6.13 |
| holidays (yearly) | 01-01 Jour de l'An, 02-11 Fête de la Jeunesse, 05-01 Fête du Travail, 05-20 Fête nationale, 08-15 Assomption, 12-25 Noël + movable (Vendredi saint, Ascension, Aïd el-Fitr, Aïd el-Kébir) entered yearly |
| expense types | 9 rows §6.9 |
| partners | CNPS, IMPOTS (Receveur du Centre des Impôts), MAD (Mise à disposition), SYND (Mutuelle Solidarité) |
| allowances | SALBASE (Auto), HS, PRMANC (Auto, rule PRMANC), PASSID, PCAISSE, POUTIL, PRISQ, PREND, INDTRANS (non imposable), INDLOG, INDVOIT (AVTGNAT), MISSION (non imposable), CONGE (Auto), MOIS13 |
| bases | SALBASE{SALBASE}; SALBRUT{all gains}; SALCNPS{SALBASE, PRMANC, PASSID, PCAISSE, PRISQ, PREND, INDLOG, HS, CONGE} plafond 750 000; SALIMP{SALBASE, PRMANC, PASSID, PCAISSE, POUTIL, PRISQ, PREND, INDLOG, INDVOIT, HS, CONGE, MOIS13}; SALRET{SALBASE, PRMANC}; SALCONGE{SALBASE, PRMANC, PASSID, PRISQ, INDLOG} |
| deductions | CNPS 4.2/4.2 on SALCNPS; CNPSPF 0/7; CNPSAT 0/1.75; IRPP rule IRPP on SALIMP; CAC 10 % of IRPP; CFC 1/1.5 on SALBRUT; FNE 0/1 on SALBRUT; RAV scale on SALBRUT; TDL scale on SALBASE; PRET, LOYER (loans); MUTUELLE 2 % SALBASE (manual) |
| scales | IRPP (progressive), RAV (12 fixed brackets: 0 / 750 / 1 950 / 3 250 / 4 550 / 5 850 / 7 150 / 8 450 / 9 750 / 11 050 / 12 350 / 13 000), TDL (10 fixed brackets: 0 / 250 / 500 / 750 / 1 000 / 1 250 / 1 500 / 2 000 / 2 250 / 2 500), INDLIC, CONGE, MUTUELLE |
| rules | IRPP, AVTGNAT (logement 15 %, véhicule 10 %), PRMANC |

All rates and brackets must be validated against the Loi de finances and CNPS circulars of the year before go-live (see §16.4).

---

## 16. Non-functional requirements, migration, testing, open points

### 16.1 Performance

| Operation | Target |
|---|---|
| List endpoints (10–50 rows) | p95 < 300 ms |
| Payslip detail | < 200 ms |
| Simulation 1 000 contracts | < 60 s |
| Dashboard (cached) | < 150 ms |
| Payroll book 1 000 rows (JSON) | < 2 s |

Indexes beyond those listed: every FK; `(company_id, status)` on transactional tables; `(contract_id, start_date)` on leaves/absences/missions/trainings; `(company_id, period)` on pay items; `pg_trgm` on person names and matricule.

### 16.2 Security

- HTTPS only, HSTS; secure, HttpOnly, SameSite=Lax cookies.
- Field-level encryption (pgcrypto or app-level Fernet) for `id_card_no`, `passport_no`, `bank_account`, `cnps_no`.
- Attachments: private S3 bucket, pre-signed URLs (5 min), MIME sniffing, 10 MB limit, ClamAV.
- Rate limiting on auth and exports. Audit log is append-only (DB role without UPDATE/DELETE).
- Personal data retention: payroll records 10 years (OHADA accounting retention), HR file 5 years after departure (to confirm with legal).

### 16.3 Backups & environments

Daily PostgreSQL base backup + WAL archiving (PITR 14 days), S3 versioning. Environments: dev, staging (`staging.` subdomain, anonymised data), production. Migrations with zero-downtime pattern; CI (GitHub Actions): lint, mypy, pytest, migrations check, OpenAPI diff.

### 16.4 Migration from G-HR&Payroll V 2.0.5

| Legacy screen / route | Target table | Notes |
|---|---|---|
| `salaire/parametrage` | hr_settings | |
| `salaire/services` | hr_department | parent hierarchy kept |
| `salaire/postes` | hr_position | category text "I-A (32 746)" → category FK |
| `salaire/tresors` | hr_treasury | many cash desks per agency |
| `salaire/grades`, `partenaires`, `typecont`, `prestations` | hr_grade, hr_partner, hr_contract_type, hr_expense_type | |
| `salaire/assiettes`, `elements`, `retenus`, `baremes`, `reglementations` | bases, allowances, deductions, scales + brackets ("Plages de calcul": Plage 1, Plage 2, Coefficient, Indice), rules (code source re-written in the new DSL) | |
| `salaire/permissions`, `plannings` (+ Horaires) | leave permissions, schedules + slots | |
| `salaire/personnels` (+ Expériences, Études, Enfants, Documents) | hr_person + sub-tables + attachments | ~650 persons |
| `salaire/contrats` | hr_contract + allowances | status mapping; "Conge" column 1.5 → leave_days_per_month |
| `salaire/consultants`, `stages` | external staff, internships | |
| `conges`, `absences`, `suspensions`, `journo`, `promotions`, `transferts`, `missions`, `formations` | event tables | |
| `attributions`, `deductions` (Prêts/Avances), `salaires`, `payments` | pay items, loans, payslips (CLOSED, imported as history without lines when detail unavailable), payments | |

Approach: read-only extraction scripts, staging import, reconciliation report per period (Σ gross/net by month must match legacy within 1 XAF), parallel run for one month before cut-over.
Note: the 648 simulated (not closed) November 2026 payslips created on the legacy system during analysis must be excluded or deleted before import.

### 16.5 Testing

- Unit: scale application (every bracket boundary), each deduction, PRMANC steps, leave working days with holidays, loan schedules and rounding, matricule generator, rule sandbox (timeouts, forbidden calls).
- Fixture test: worked example §11.3 must produce exactly gross 738 760 / deductions 134 845 / net 603 915 / charges 112 196.
- State machine tests: every allowed and forbidden transition per resource.
- Period lock tests: every write endpoint returns `PERIOD_CLOSED` on closed data.
- API contract tests from OpenAPI (drf-spectacular) shared with the front-end.
- Load test: simulation of 2 000 contracts.

### 16.6 Open points to confirm with the business

1. Exact 2027 rates: IRPP brackets and abatement, CNPS ceiling, AT risk group per company, CFC/FNE, RAV/TDL tables.
2. Leave allowance formula: current salary vs 12-month average (§11.5.4).
3. Mid-month promotions: full-month vs prorata.
4. 13th month policy and whether it is subject to CNPS.
5. Overtime: quantity-based calculation (hours × hourly rate × majoration) vs amount entry — UI currently enters amounts.
6. DIPE official layout for the target year (Appendix C is a working layout).
7. Whether external staff payments create accounting entries in G-Accounting (637) automatically.
8. Notice period and conventional indemnities per sector (transport convention).

---

## Appendix A — Screen → API → Tables matrix

| Menu | Screen (UI) | Main endpoints | Tables |
|---|---|---|---|
| Tableau de bord | Vue d'ensemble | `/hr/dashboard/`, `/hr/alerts/` | contract, internship, external_staff, payslip, payment, notification |
| Configuration | Paramétrage | `/hr/settings/` | hr_settings, hr_settings_version |
| | Départements | `/hr/departments/` | hr_department |
| | Postes | `/hr/positions/` | hr_position, hr_salary_category |
| | Trésorerie | `/hr/treasuries/` | hr_treasury |
| | Grades | `/hr/grades/` | hr_grade |
| | Partenaires | `/hr/partners/` | hr_partner |
| | Types de contrat | `/hr/contract-types/` | hr_contract_type |
| | Types de dépense | `/hr/expense-types/` | hr_expense_type |
| | Assiettes de salaire | `/hr/salary-bases/` | hr_salary_base, hr_salary_base_item |
| | Avantages de salaire | `/hr/allowances/` | hr_allowance |
| | Retenues sur salaire | `/hr/deductions/` | hr_deduction |
| | Permissions | `/hr/leave-permissions/` | hr_leave_permission |
| | Emploi du temps (+ Horaires) | `/hr/schedules/`, `/slots/` | hr_work_schedule, hr_work_schedule_slot |
| | Barèmes (+ Plages, Tester) | `/hr/scales/`, `/brackets/`, `/test/` | hr_scale, hr_scale_bracket |
| | Réglementations (+ Tester) | `/hr/rules/`, `/test/` | hr_rule, hr_rule_version |
| Gestion des RH | Personnel | `/hr/persons/` | hr_person |
| | Dossier salarié | `/persons/{id}/dossier|timeline|experiences|educations|children|documents/` | person sub-tables, core_attachment, core_audit_log, payslip |
| | Personnel employé | `/hr/contracts/` | hr_contract, hr_contract_allowance |
| | Personnel extérieur | `/hr/external-staff/` | hr_external_staff |
| | Stagiaires | `/hr/internships/` | hr_internship |
| | Congés | `/hr/leaves/` | hr_leave_request, pay_payment |
| | Absences | `/hr/absences/` | hr_absence |
| | Suspensions | `/hr/suspensions/` | hr_suspension |
| | Jours non-ouvrables | `/hr/holidays/` | hr_holiday |
| | Promotions | `/hr/career-moves/` | hr_career_move, hr_contract |
| | Transferts | `/hr/transfers/` | hr_transfer, hr_contract |
| | Missions | `/hr/missions/` | hr_mission, pay_payment |
| | Formations | `/hr/trainings/` | hr_training |
| Gestion de la Paie | Éléments de paie | `/payroll/pay-items/` (+ bulk, available) | pay_item_assignment |
| | Prêts / Avances (+ Échéancier) | `/payroll/loans/` | pay_loan, pay_loan_installment |
| | Salaires (+ Bulletin) | `/payroll/periods/…`, `/payroll/payslips/…`, `/payroll/runs/…` | pay_period, pay_run, pay_payslip, pay_payslip_line |
| | Paiements | `/payroll/payments/` | pay_payment, pay_payment_payslip |
| Rapports | Fiche de présence | `/reports/attendance/` | contract, absence, leave, mission, training, suspension, holiday |
| | Fiche de paie | `/reports/payroll-book/` | payslip, payslip_line |
| | Fiche des dépenses | `/reports/expenses/` | payment |
| | Liste du personnel | `/reports/staff/` | person, contract, external_staff, internship |
| | Télé-déclaration | `/reports/dipe/` | payslip, rep_dipe_declaration |

## Appendix B — Validation messages

Returned verbatim (French) so the UI can display them under the field or in the toast.

| Code | Message |
|---|---|
| REQUIRED | Ce champ est requis |
| END_BEFORE_START | La date de fin précède la date de début |
| CODE_EXISTS | Ce code existe déjà |
| CONTRACT_EXISTS | Cette personne a déjà un contrat en cours |
| END_REQUIRED_TEMP | Obligatoire pour un contrat temporaire |
| BELOW_GRID | Salaire inférieur au minimum de la catégorie ({min} XAF) |
| MAT_SIZE | Taille du numéro : entre 3 et 8 |
| SCHEDULE_FORMAT | Format attendu : 08h00-12h00 |
| AMOUNT_POSITIVE | Chaque montant doit être supérieur à 0 |
| LOAN_TOO_HIGH (warning) | Mensualité trop élevée |
| LEAVE_BALANCE (warning) | Solde de congé insuffisant ({balance} j) |
| OVERLAP | Chevauche une autre période déjà enregistrée pour cette personne |
| PERIOD_CLOSED | Période clôturée · lecture seule |
| CLOSE_BLOCKED | Clôture impossible : {n} bulletin(s) sont encore simulés |
| NOTHING_TO_VALIDATE | Aucun bulletin simulé à valider |
| NOTHING_TO_INVALIDATE | Aucun bulletin validé non réglé |
| NOTHING_TO_PAY | Aucun bulletin validé et non réglé pour {mois} {année} |
| ONLY_SIMULATED_DELETE | Seuls les bulletins simulés sont supprimables |
| CERT_UNAVAILABLE | L'attestation n'est disponible qu'au statut « Terminé » |
| INVALID_STATE | Statut incompatible avec cette action |
| SYSTEM_RECORD | Suppression non autorisée |
| IN_USE | Élément utilisé par {n} enregistrement(s) |
| RULE_SYNTAX | Erreur dans le code source, ligne {l} : {detail} |
| FILE_TOO_LARGE | Fichier trop volumineux (10 Mo max) |
| FILE_TYPE | Formats acceptés : PDF, JPG, PNG |

Success toasts the UI shows after API success (for reference): Créé · {label}, Enregistré, Supprimé, {Action} · {label}, Simulation réussie · {n} bulletin(s) calculé(s), {n} bulletin(s) validé(s), Période clôturée, Clôture annulée, {n} paiement(s) générés, Éléments de paie enregistrés, Paramètres enregistrés, Horaires enregistrés, Barème enregistré, Document joint, État généré.

## Appendix C — DIPE file layout

Working fixed-width layout (one line per employee, ASCII, CRLF), matching the prototype preview. **Confirm against the official DGI/CNPS specification of the year.**

| # | Field | Length | Format | Source |
|---|---|---|---|---|
| 1 | Code enregistrement | 3 | A | `registration_code` (C04) |
| 2 | N° employeur | 10 | A, digits only | `employer_number` |
| 3 | Clé | 1 | A | `key2` |
| 4 | Régime | 1 | A | first letter of social regime |
| 5 | Année | 4 | N | |
| 6 | Mois | 2 | N | |
| 7 | N° CNPS salarié | 10 | A, digits | person.cnps_no |
| 8 | Nom et prénom | 30 | A, uppercase, padded | |
| 9 | Jours | 2 | N | payslip.paid_days |
| 10 | Salaire brut | 10 | N | gross |
| 11 | Base cotisable CNPS | 10 | N | cnps_base |
| 12 | Base imposable | 10 | N | taxable_base |
| 13 | IRPP | 8 | N | |
| 14 | CAC | 7 | N | |
| 15 | RAV | 6 | N | |
| 16 | TDL | 6 | N | |
| 17 | CFC | 7 | N | employee part |
| 18 | N° de ligne | 4 | N | sequence |

N = right-aligned zero-padded; A = left-aligned space-padded. Source payslips: CLOSED (or VALIDATED) of the period. Control: Σ lines = period totals shown in the preview (Salariés, Brut, IRPP, CAC, Base CNPS, RAV, TDL, CFC).
