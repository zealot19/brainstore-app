# Brainstore Administration — Backend & Database Specification

**Module:** Administration (BrainStore Post Modern ERP — platform module shared by G-Accounting, G-HR & Payroll, G-Business, G-Booking)
**Front-end it serves:** `Administration-Build-Reference/index.html` (20 screens, 6 menus)
**Target stack:** Django 5 · Django REST Framework · PostgreSQL 16 · Celery + Redis · S3-compatible storage · django-fsm · WeasyPrint · Jinja2 (sandboxed)
**Version:** 1.0 — 18 Nov 2026
**Companion document:** `BACKEND-DATABASE-SPEC.md` (G-HR & Payroll). Tables prefixed `core_` are **shared** with it; this document is their authoritative definition.
**Status:** Proposal, to be validated with the business (see §16.5)

---

## Table of contents

1. [Scope and principles](#1-scope-and-principles)
2. [Architecture](#2-architecture)
3. [Global conventions](#3-global-conventions)
4. [Data model overview](#4-data-model-overview)
5. [Tables — Company & configuration](#5-tables--company--configuration)
6. [Tables — Security (users, profiles, privileges, sessions)](#6-tables--security)
7. [Tables — Modules, licences, backups, import/export](#7-tables--modules-licences-backups-importexport)
8. [Tables — Mail](#8-tables--mail)
9. [Tables — Surveillance (triggers, audit, replication)](#9-tables--surveillance)
10. [Tables — Personal space (messages, tasks, contacts, preferences)](#10-tables--personal-space)
11. [State machines](#11-state-machines)
12. [Business rules and algorithms](#12-business-rules-and-algorithms)
13. [REST API](#13-rest-api)
14. [Authorisation model](#14-authorisation-model)
15. [Background jobs and integrations](#15-background-jobs-and-integrations)
16. [Seed data, non-functional requirements, migration, testing, open points](#16-seed-data-non-functional-requirements-migration-testing-open-points)
17. [Appendix A — Screen → API → Tables matrix](#appendix-a--screen--api--tables-matrix)
18. [Appendix B — Validation and error messages](#appendix-b--validation-and-error-messages)
19. [Appendix C — Privilege catalogue format](#appendix-c--privilege-catalogue-format)
20. [Appendix D — Template variables](#appendix-d--template-variables)

---

## 1. Scope and principles

### 1.1 What the backend must support

| Menu | Screens (front-end) | Legacy V 2.0.5 equivalent |
|---|---|---|
| Tableau de bord | Santé de la plateforme (KPIs, activity chart, maintenance, recent activity, modules & licences) | Sidebar "Statut / Espace" gauge + buttons *Vider la cache / Vider les logs / Vider les Brouillons* |
| Configuration | Paramétrage · Devises · Agences · Modèles de documents (+ Éditer le fichier, Aperçu) | `standard/parametrage`, `devise`, `agence`, `modele` |
| Sécurité | Profils (+ Privilèges) · Utilisateurs (+ droits effectifs, réinitialisation, activité) · Modules (+ Configuration, Licence, Désinstaller, Installer/MAJ) · Sauvegardes (+ Importer, Télécharger, Restaurer) · Import / Export (+ Importer un fichier, Exporter, Modèle CSV) | `profiluser`, `utilisateur`, `module`, `sauvegarde`, `routine` |
| Client de messagerie | Serveurs (+ Tester) · Comptes e-mail (+ Tester) | `serveurmail`, `comptemail` |
| Surveillance | Déclencheurs · Historique · Réplication | `listener`, `tracking {panel: table}`, `tracking {panel: form}` |
| Espace personnel | Mon profil · Messagerie · Calendrier · Carnet d'adresses | Header: `profil`, `messages`, `taches`, `adresses` |
| Global | Screen lock with countdown, ⌘K search, notifications bell, audit "Historique" of every record, attachments | Header: "Verrouiller l'écran" timer, "Rechercher un contact", notifications |

### 1.2 Principles

1. **Administration is the platform.** Authentication, authorisation, company identity, branches, document templates, audit, backups and mail are services consumed by every other module. Their APIs are stable contracts.
2. **Deny by default.** A user can do nothing unless a privilege grants it (or the user is super-administrator). Every endpoint of every module declares the privilege it needs.
3. **Catalogue-driven permissions.** Modules declare their functions and privileges in a manifest at install time; profiles reference the catalogue, never free text.
4. **Everything sensitive is audited**, append-only, and security events are always recorded regardless of triggers.
5. **Secrets never leave the server.** Passwords are hashed; mail passwords, licence keys and replication secrets are encrypted; the API never returns them.
6. **Destructive operations are guarded:** typed confirmation (module name), automatic safety backup, maintenance mode.
7. **Multi-company, multi-site.** Every row carries `company_id`; replicated rows also carry `origin_site_id`.

---

## 2. Architecture

### 2.1 Django apps

| App | Responsibility | Main models |
|---|---|---|
| `core` | Company, settings, branches, currencies, number sequences, attachments, notifications | `Company`, `CompanySettings`, `Branch`, `Currency`, `ExchangeRate`, `Attachment`, `Notification`, `NumberSequence` |
| `iam` (identity & access) | Users, profiles, catalogue, privileges, sessions, password policy, screen lock | `User`, `Profile`, `ModuleCatalog`, `FunctionCatalog`, `PrivilegeCatalog`, `ProfileModule`, `ProfileFunction`, `ProfilePrivilege`, `UserProfile`, `UserBranch`, `UserSession`, `PasswordHistory`, `LoginAttempt` |
| `platform` | Installed modules, licences, updates, backups, maintenance | `InstalledModule`, `ModuleUpdateJob`, `Backup`, `MaintenanceRun` |
| `templates` | Document templates and rendering | `DocumentTemplate`, `DocumentTemplateVersion` |
| `dataio` | Import/export routines and jobs | `ImportRoutine`, `ImportRoutineField`, `ImportJob`, `ExportJob` |
| `mail` | Mail servers, accounts, message cache, internal messages | `MailServer`, `MailAccount`, `MailMessage`, `MailAttachment`, `InternalMessage`, `InternalRecipient` |
| `audit` | Triggers, audit events | `AuditTrigger`, `AuditEvent` |
| `replication` | Sites, outbound/inbound queues, batches, conflicts | `Site`, `ReplicationQueue`, `ReplicationBatch`, `ReplicationConflict` |
| `workspace` | Personal preferences, tasks, contacts | `UserPreference`, `Task`, `Contact` |

### 2.2 Runtime

```
SPA (Angular / Next.js) ─HTTPS─▶ Django + DRF (stateless, gunicorn)
                                   ├─▶ PostgreSQL 16 (one schema per module: admin, hr, acc, biz, bus)
                                   ├─▶ Redis (cache, privilege cache, sessions index, locks, Celery broker)
                                   ├─▶ S3 (attachments, backups, templates assets, import/export files)
                                   ├─▶ IMAP / SMTP servers (mail accounts)
                                   └─▶ Central replication API (HTTPS + HMAC)
Celery workers: backups, restores, module updates, imports/exports, mail sync, replication, maintenance, alerts
Celery beat: scheduled backups, mail polling (5 min), replication (15 min), licence & quota checks (daily), audit partition rotation (monthly)
```

### 2.3 Cross-module contracts exposed by Administration

| Contract | Consumer usage |
|---|---|
| `iam.require(priv_code)` DRF permission class | every endpoint of every module |
| `iam.current_user()`, `iam.allowed_branches(user)` | row-level filtering by branch |
| `templates.render(doc_type, context, branch, user) → PDF bytes` | payslips, tickets, invoices, attestations… |
| `audit.emit(module, action, function, object, params, response)` | tracked actions (if a trigger is active) |
| `replication.enqueue(op)` | write operations on replicated tables |
| `mail.send(to, subject, body, attachments, account=None)` | payslip mailing, alerts, password resets |
| `core.next_number(key)` | matricules, document numbers |
| `core.notify(user|profile, kind, title, body, link)` | notification bell |

---

## 3. Global conventions

### 3.1 Common columns

Every business table: `id UUID PK`, `company_id UUID NOT NULL`, `created_at`, `created_by_id`, `updated_at`, `updated_by_id`, `version INTEGER` (optimistic locking; stale `PATCH` → `409 CONFLICT_VERSION`). Replicated tables add `origin_site_id`, `origin_seq BIGINT`.

### 3.2 Types

| Concept | PostgreSQL |
|---|---|
| Identifiers | `UUID` |
| Codes | `VARCHAR(n)` + uniqueness per company |
| Enums | `VARCHAR(30)` + `CHECK` (stable uppercase codes; French labels returned as `*_label`) |
| Money | `NUMERIC(14,0)` XAF; exchange rates `NUMERIC(18,6)` |
| Sizes | `BIGINT` bytes (UI shows Mo with one decimal, comma separator) |
| Timestamps | `TIMESTAMPTZ` UTC; business display Africa/Douala |
| Secrets | `BYTEA` encrypted (Fernet key from KMS / env), column suffix `_enc` |

### 3.3 Deletion policy

| Kind | Rule |
|---|---|
| Users | never hard-deleted once they logged in or authored data → `deactivate`; the built-in `admin` account is undeletable |
| Profiles | deletable only if no user holds them; otherwise `deactivate` |
| Branches | not deletable → `close` |
| Local currency | not deletable |
| Templates | deletable if no other template uses it as header/footer and not the last template of a `doc_type` used by an installed module |
| Modules | uninstall (guarded), never delete rows of `InstalledModule` (kept with `status = UNINSTALLED`) |
| Backups | deletable except the last successful backup of each module and backups under legal hold |
| Audit events | never via the application |
| Personal data (contacts, tasks, messages) | owner can delete |

### 3.4 Audit

All writes in this module are audited in `audit_event` with `module = ADMIN` regardless of triggers (security relevance). The per-record "Historique" timeline in the detail sheets reads `audit_event` filtered by `object_type/object_id`.

---

## 4. Data model overview

```mermaid
erDiagram
  COMPANY ||--|| COMPANY_SETTINGS : has
  COMPANY ||--o{ BRANCH : has
  COMPANY ||--o{ CURRENCY : uses
  CURRENCY ||--o{ EXCHANGE_RATE : history
  INSTALLED_MODULE ||--o{ FUNCTION_CATALOG : declares
  FUNCTION_CATALOG ||--o{ PRIVILEGE_CATALOG : declares
  PROFILE ||--o{ PROFILE_MODULE : grants
  PROFILE ||--o{ PROFILE_FUNCTION : grants
  PROFILE ||--o{ PROFILE_PRIVILEGE : grants
  USER }o--o{ PROFILE : holds
  USER }o--o{ BRANCH : "works in"
  USER ||--o{ USER_SESSION : opens
  USER ||--o{ PASSWORD_HISTORY : keeps
  USER ||--o{ MAIL_ACCOUNT : owns
  MAIL_SERVER ||--o{ MAIL_ACCOUNT : hosts
  MAIL_ACCOUNT ||--o{ MAIL_MESSAGE : caches
  USER ||--o{ INTERNAL_MESSAGE : sends
  USER ||--o{ TASK : plans
  USER ||--o{ CONTACT : owns
  DOCUMENT_TEMPLATE }o--o| DOCUMENT_TEMPLATE : "header/footer"
  DOCUMENT_TEMPLATE }o--o| BRANCH : "specific to"
  DOCUMENT_TEMPLATE }o--o{ USER : "restricted to"
  INSTALLED_MODULE ||--o{ BACKUP : "backed up"
  INSTALLED_MODULE ||--o{ IMPORT_ROUTINE : owns
  IMPORT_ROUTINE ||--o{ IMPORT_ROUTINE_FIELD : maps
  IMPORT_ROUTINE ||--o{ IMPORT_JOB : runs
  AUDIT_TRIGGER ||--o{ AUDIT_EVENT : produces
  USER ||--o{ AUDIT_EVENT : performs
  SITE ||--o{ REPLICATION_QUEUE : emits
  SITE ||--o{ REPLICATION_BATCH : exchanges
```

---

## 5. Tables — Company & configuration

### 5.1 `core_company`

| Column | Type | Notes |
|---|---|---|
| id | UUID | PK |
| code | VARCHAR(20) | tenant code |
| is_active | BOOLEAN | |

(Identity fields live in `core_company_settings` so they are versioned.)

### 5.2 `core_company_settings` — Paramétrage (1 row per company)

| Column | Type | Null | UI key | Section | Rules |
|---|---|---|---|---|---|
| company_id | UUID | no | | | unique |
| name | VARCHAR(120) | no | `nom` | Entreprise | |
| short_name | VARCHAR(20) | yes | `sigle` | Entreprise | |
| legal_name | VARCHAR(150) | no | `raisonSociale` | Entreprise | printed on documents |
| business_activity | VARCHAR(150) | yes | `activite` | Entreprise | |
| share_capital | NUMERIC(16,0) | yes | `capital` | Entreprise | ≥ 0 |
| rccm | VARCHAR(40) | yes | `rccm` | Entreprise | Registre du commerce |
| niu | VARCHAR(20) | yes | `niu` | Entreprise | 14 alphanumeric chars (DGI) |
| local_currency_code | CHAR(3) | no | `deviseLocale` | Entreprise | locked once accounting entries exist |
| phone | VARCHAR(20) | yes | `telephone` | Coordonnées | |
| fax | VARCHAR(20) | yes | `fax` | Coordonnées | |
| email | VARCHAR(120) | yes | `email` | Coordonnées | |
| website | VARCHAR(120) | yes | `siteWeb` | Coordonnées | |
| po_box | VARCHAR(40) | yes | `bp` | Coordonnées | Boîte postale |
| address | VARCHAR(200) | yes | `adresse` | Coordonnées | |
| city | VARCHAR(60) | yes | `ville` | Coordonnées | |
| country_code | CHAR(2) | no | `pays` | Coordonnées | default CM |
| logo_attachment_id | UUID | yes | | | used by `{{entreprise.logo}}` |
| lock_after_minutes | SMALLINT | no | `lockMinutes` | Sécurité des sessions | default 30 (legacy hard-coded countdown) ; 0 = disabled |
| password_min_length | SMALLINT | no | `pwdMin` | Sécurité | default 8, min 8 |
| password_expiry_days | SMALLINT | no | `pwdExpireDays` | Sécurité | 0 = never |
| max_failed_logins | SMALLINT | no | `maxEchecs` | Sécurité | default 5 → account LOCKED |
| max_concurrent_sessions | SMALLINT | no | `sessionMax` | Sécurité | default 3; oldest closed when exceeded |
| default_language | VARCHAR(5) | no | `langue` | Régionalisation | `fr-FR`, `en-GB` |
| timezone | VARCHAR(40) | no | `fuseau` | Régionalisation | `Africa/Douala` |
| date_format | VARCHAR(12) | no | `formatDate` | Régionalisation | `DD/MM/YYYY` |
| replication_server_name | VARCHAR(60) | yes | `replServeur` | Réplication | display name of this site, e.g. "Bafoussam(2)" |
| replication_url | VARCHAR(200) | yes | `replAdresse` | Réplication | central API base URL |
| replication_site_code | VARCHAR(40) | yes | `replIdentifiant` | Réplication | this site's identifier |
| replication_secret_enc | BYTEA | yes | (not shown) | Réplication | HMAC secret |
| storage_quota_mb | INTEGER | no | `espaceTotal` | | licence quota (1 000 Mo in legacy) |

`core_company_settings_version(settings_id, data JSONB, user_id, at)` on every save.

### 5.3 `core_currency` + `core_exchange_rate` — Devises

`core_currency`

| Column | Type | UI key | Rules |
|---|---|---|---|
| code | CHAR(3) | `symbole` | ISO 4217; unique per company; uppercase |
| name | VARCHAR(60) | `nom` | |
| symbol | VARCHAR(5) | | display symbol (€, $, FCFA) |
| is_local | BOOLEAN | `locale` | exactly one true per company (partial unique index); rate forced to 1; not deletable |
| is_active | BOOLEAN | | |

`core_exchange_rate`

| Column | Type | UI key | Rules |
|---|---|---|---|
| currency_id | UUID FK | | |
| rate | NUMERIC(18,6) | `taux` | > 0; value of 1 unit in local currency (LIVRE STERLING 900, DOLLAR 550, EURO 655.957) |
| valid_from | TIMESTAMPTZ | | each edit of the rate inserts a new row; current rate = latest `valid_from ≤ now` |
| source | VARCHAR(20) | | `MANUAL`, `BEAC` (future feed) |

API returns the current rate as `taux`; history at `/currencies/{id}/rates/`.

### 5.4 `core_branch` — Agences (shared with G-HR, G-Booking…)

| Column | Type | Null | UI key | Rules |
|---|---|---|---|---|
| code | VARCHAR(12) | no | `cigle` | unique, uppercase |
| name | VARCHAR(80) | no | `nom` | |
| country_code | CHAR(2) | no | `pays` | |
| city | VARCHAR(60) | no | `ville` | |
| phone | VARCHAR(20) | yes | `telephone` | |
| email | VARCHAR(120) | yes | `email` | |
| address | TEXT | yes | `adresse` | |
| status | VARCHAR(10) | no | `statut` | `ACTIVE` Active / `INACTIVE` Inactive |
| site_id | UUID | yes | | replication site hosting this branch |
| analytic_code | VARCHAR(20) | yes | | accounting split |

Computed in list: `user_count` (users whose allowed branches include it).
Creation limited by licence: `count(ACTIVE branches) ≤ licence.max_branches` → `409 LICENCE_LIMIT`.

### 5.5 `tpl_document_template` — Modèles de documents

Wizard: Document · Mise en page · Accès.

| Column | Type | Null | UI key | Rules |
|---|---|---|---|---|
| branch_id | UUID | yes | `agence` | null = all branches ("Toutes les agences") |
| module_code | VARCHAR(20) | no | `module` | installed module |
| doc_type | VARCHAR(30) | no | `type` | must exist in the module manifest's `document_types` (e.g. ADMIN: ENTETE, PIED; HRPAYROLL: BULLETIN, PAYMENT, CONTRAT, ATTESTATION, ORDREMISSION; BOOKING: BUSCOLFISC, BUSLISTECOLISAGE, BUSLISTESESSION, BUSTRATRESOR, BUSCTRLVOY, BUSBAGTCK, BUSMANIFEST, BUSRESFISC, BUSALLTRESOR, BUSRESTCK, BUSANALYSE; BUSINESS: FACTURE, DEVIS, BONLIVRAISON, RECU; ACCOUNTING: JOURNAL, BALANCE, GRANDLIVRE) |
| label | VARCHAR(120) | no | `libelle` | |
| copied_from_id | UUID | yes | `depuis` | "Créer à partir de": source copied at creation |
| header_template_id | UUID | yes | `entete` | FK self, doc_type ENTETE |
| footer_template_id | UUID | yes | `pied` | FK self, doc_type PIED |
| params | TEXT | yes | `parametres` | `key=value;…` — orientation (portrait/paysage), marges (mm), police, copies, papier |
| width_px | INTEGER | no | `largeur` | > 0 (96 px = 2.54 cm) |
| height_px | INTEGER | no | `longueur` | > 0 |
| source | TEXT | no | `source` (Éditer le fichier) | Jinja2 HTML, sandboxed |
| current_version | INTEGER | no | | |
| is_active | BOOLEAN | no | | |

`tpl_document_template_user` (M2M) — `utilisateurs`: empty = everybody.
`tpl_document_template_version(template_id, version, source, params, user_id, at)` — every save of the file.

**Resolution rule** (`templates.render(doc_type, …)`): candidates = active templates of `doc_type`; filter those whose user list is empty or contains the user; prefer `branch_id = current branch` over `branch_id IS NULL`; then most recently updated.

### 5.6 `core_attachment`, `core_notification`, `core_number_sequence`

As defined in the HR specification §5.5–5.7 (shared). Additional `core_notification.kind` values for Administration: `LICENCE_EXPIRY`, `QUOTA_ALERT`, `BACKUP_FAILED`, `ACCOUNT_LOCKED`, `REPLICATION_ERROR`, `MAIL_SERVER_DOWN`, `TASK_DUE`, `NEW_MESSAGE`.

---

## 6. Tables — Security

### 6.1 `iam_user` — Utilisateurs

Wizard: Identité · Contacts · Accès.

| Column | Type | Null | UI key | Step | Rules |
|---|---|---|---|---|---|
| title | VARCHAR(5) | no | `civilite` | 1 | `MR` M. / `MRS` Mme |
| last_name | VARCHAR(60) | no | `nom` | 1 | uppercase |
| first_name | VARCHAR(80) | yes | `prenom` | 1 | |
| employee_no | VARCHAR(20) | no | `matricule` | 1 | auto `USE{000}` if empty; unique; may equal an HR person matricule (link `person_id`) |
| person_id | UUID | yes | | | FK `hr_person` when the user is an employee |
| job_title | VARCHAR(80) | yes | `fonction` | 1 | |
| birth_date | DATE | yes | `dateNaissance` | 1 | |
| birth_place | VARCHAR(60) | yes | `lieu` | 1 | |
| work_email | VARCHAR(120) | no | `emailPro` | 2 | unique; used for password reset |
| work_phone | VARCHAR(20) | yes | `telPro` | 2 | |
| personal_email | VARCHAR(120) | yes | `emailPerso` | 2 | |
| personal_phone | VARCHAR(20) | yes | `telPerso` | 2 | |
| address | TEXT | yes | `adresse` | 2 | |
| is_superuser | BOOLEAN | no | `superAdmin` | 3 | only a superuser can grant it; ≥ 1 active superuser at all times |
| username | VARCHAR(30) | no | `login` | 3 | `^[a-z0-9._-]{3,30}$`, unique (case-insensitive) |
| password | VARCHAR(255) | no | `motDePasse` | 3 | Argon2id hash; write-only; empty on create ⇒ activation link e-mailed, `must_change_password = true` |
| must_change_password | BOOLEAN | no | | | forced change at next login |
| password_changed_at | TIMESTAMPTZ | yes | | | expiry check |
| default_branch_id | UUID | no | `agence` | 3 | ∈ allowed branches (auto-added) |
| status | VARCHAR(10) | no | `statut` | — | `ACTIVE` Actif · `LOCKED` Verrouillé · `INACTIVE` Inactif |
| lock_reason | TEXT | yes | (dialog "Motif du verrouillage") | | |
| failed_logins | SMALLINT | no | `echecs` | | reset on success/unlock |
| last_login_at | TIMESTAMPTZ | yes | `derniereConnexion` | | |
| language | VARCHAR(5) | no | `langue` | | preference |
| preferred_module | VARCHAR(20) | yes | `modulePrefere` | | opened after login ("Module Préféré") |
| email_signature | TEXT | yes | `signature` | | |
| avatar_attachment_id | UUID | yes | | | |

`iam_user_profile` (M2M) — `profils`; `iam_user_branch` (M2M) — `agences`.
List columns: Matricule, Nom et prénom (+ fonction, "Super admin" chip), Identifiant, Profils, Agence, Dernière connexion, Statut. Filter: statut (counts).

### 6.2 `iam_profile` — Profils

| Column | Type | UI key | Rules |
|---|---|---|---|
| name | VARCHAR(60) | `nom` | unique, uppercase |
| description | TEXT | `description` | |
| status | VARCHAR(10) | `statut` | `ACTIVE` Actif / `INACTIVE` Inactif — inactive profiles grant nothing |

List computed: `modules` (names), `user_count`.

### 6.3 Catalogue — `iam_module_catalog`, `iam_function_catalog`, `iam_privilege_catalog`

Filled from each module's manifest at install/update (never edited by users).

| Table | Columns |
|---|---|
| `iam_module_catalog` | `code` (ADMIN, ACCOUNTING, HRPAYROLL, BUSINESS, BOOKING), `name`, `sort_order` |
| `iam_function_catalog` | `module_code`, `code` (e.g. `salaires`), `label` (Salaires), `menu_path`, `sort_order`, `is_active` |
| `iam_privilege_catalog` | `function_id`, `code` (e.g. `validate`), `label` (Valider), `is_read` (Consulter = read), `sort_order` |

Full privilege code: `{MODULE}.{function}.{privilege}` → `HRPAYROLL.salaires.validate`.

### 6.4 Grants — `iam_profile_module`, `iam_profile_function`, `iam_profile_privilege`

| Table | Columns | Rule |
|---|---|---|
| `iam_profile_module` | profile_id, module_code | level 1 ("Editer les Modules") |
| `iam_profile_function` | profile_id, function_id | level 2; requires the module grant (FK check in service) |
| `iam_profile_privilege` | profile_id, privilege_id | level 3; requires the function grant |

Removing a module cascades its functions and privileges; removing a function cascades its privileges (service-level, in one transaction). The UI editor submits the whole tree at once (§13.4).

### 6.5 Sessions & login security

`iam_user_session`

| Column | Type | Notes |
|---|---|---|
| user_id | UUID | |
| session_key_hash | CHAR(64) | |
| created_at, last_seen_at | TIMESTAMPTZ | |
| ip | INET | |
| user_agent | VARCHAR(255) | displayed "Chrome · macOS" |
| city | VARCHAR(60) null | GeoIP |
| branch_id | UUID | branch chosen at login |
| locked_at | TIMESTAMPTZ null | screen lock state |
| ended_at, end_reason | | `LOGOUT`, `EXPIRED`, `KILLED_BY_USER`, `KILLED_BY_ADMIN`, `PASSWORD_CHANGED`, `ACCOUNT_DISABLED`, `MAX_SESSIONS` |

`iam_password_history(user_id, hash, created_at)` — last 5 kept.
`iam_login_attempt(username, ip, at, success, reason)` — rate limiting and lock counting (retention 90 days).
`iam_password_reset_token(user_id, token_hash, expires_at, used_at)` — 24 h validity.

---

## 7. Tables — Modules, licences, backups, import/export

### 7.1 `platform_installed_module` — Modules

| Column | Type | UI key | Rules |
|---|---|---|---|
| code | VARCHAR(20) | `code` | ADMIN, ACCOUNTING, HRPAYROLL, BUSINESS, BOOKING |
| name | VARCHAR(60) | `nom` | |
| version | VARCHAR(20) | `version` | semver |
| installed_at | TIMESTAMPTZ | `install` | |
| updated_at | TIMESTAMPTZ | `maj` | |
| status | VARCHAR(12) | | `ACTIVE`, `READ_ONLY` (licence expired), `MAINTENANCE` (update/restore running), `UNINSTALLED` |
| is_system | BOOLEAN | `system` | ADMIN = true → cannot uninstall |
| licence_key_enc | BYTEA | (dialog "Saisir un nouveau code") | encrypted |
| licence_expires_on | DATE null | `licence` | null = permanent; UI "ACTIVE ( 2674 jour(s))" |
| licence_max_users | INTEGER null | | |
| licence_max_branches | INTEGER null | | |
| backup_data_every | VARCHAR(10) | `saveData` | `NEVER` Jamais · `DAILY` · `1W` Après 1 semaine · `2W` · `3W` · `1M` Après 1 mois · `2M` |
| backup_files_every | VARCHAR(10) | `saveFiles` | same enum |
| quota_max_mb | INTEGER | `quotaMax` | > 0 |
| quota_alert_mb | INTEGER | `quotaAlert` | 0 < alert < max |
| storage_used_bytes | BIGINT | | recomputed nightly |
| manifest | JSONB | | functions, privileges, document types, routines, triggers, schema |

`platform_module_update_job(module_code, package_key, from_version, to_version, status, step_label, progress, pre_backup_id, log TEXT, started_at, finished_at, user_id)` — steps shown in UI: Vérification de la signature → Sauvegarde automatique avant mise à jour → Copie des fichiers → Migrations de la base de données → Mise à jour du catalogue des fonctions et privilèges → Nettoyage du cache.

### 7.2 `platform_backup` — Sauvegardes

| Column | Type | UI key | Rules |
|---|---|---|---|
| module_code | VARCHAR(20) | `module` | |
| kind | VARCHAR(6) | `type` | `DATA` Données (DB schema dump) / `FILES` Fichiers (S3 prefix archive) |
| module_version | VARCHAR(20) | `version` | version at backup time |
| size_bytes | BIGINT | `taille` | |
| origin | VARCHAR(14) | `origine` | `MANUAL` Manuelle · `SCHEDULED` Automatique · `PRE_UPDATE` · `PRE_RESTORE` Avant restauration · `IMPORTED` Importée |
| status | VARCHAR(10) | `statut` | `RUNNING` En cours · `DONE` Terminée · `FAILED` Échouée · (`RESTORED` flag via `restored_at`) |
| file_key | VARCHAR(255) | | S3 key `backups/{company}/{module}/{ts}.bsk` |
| checksum_sha256 | CHAR(64) | | |
| encryption_key_id | VARCHAR(40) | | KMS key used |
| started_at / finished_at | TIMESTAMPTZ | `date` | |
| error | TEXT | | e.g. "espace disque insuffisant" |
| restored_at, restored_by_id | | | |
| legal_hold | BOOLEAN | | excluded from retention purge |

Archive format `.bsk` = tar.zst containing `manifest.json` (company, module, version, kind, created_at, checksum of payload) + payload (`pg_dump -Fc` of module schema or files tar), encrypted AES-256-GCM, signed (HMAC-SHA256).

### 7.3 Import / Export — `dataio_import_routine`, `dataio_import_routine_field`, `dataio_import_job`, `dataio_export_job`

`dataio_import_routine` (wizard: Routine · Correspondance)

| Column | Type | UI key | Rules |
|---|---|---|---|
| module_code | VARCHAR(20) | `module` | |
| label | VARCHAR(120) | `libelle` | |
| main_table | VARCHAR(60) | `table` | must be declared importable in the module manifest |
| parent_tables | VARCHAR(200) | `parents` | comma list; used to resolve foreign keys by natural key (e.g. matricule → person) |
| child_tables | VARCHAR(200) | `enfants` | comma list; nested rows |
| headers | TEXT | `entetes` | ordered CSV header list (legacy example: Matricule,Nom,Prenom,Sexe,Datenaiss,… 23 columns) |
| defaults | TEXT | `defauts` | `table.field=value,…`; allowed values: constants, `now()`, `current_user`, `current_branch` |
| last_run_at | TIMESTAMPTZ | `derniere` | |

`dataio_import_routine_field` — `champs` (mapping lines)

| Column | Type | UI key |
|---|---|---|
| routine_id | UUID | |
| position | SMALLINT | |
| source_column | VARCHAR(60) | `colonne` |
| target_field | VARCHAR(120) | `champ` (`table.field`, validated against the manifest field list) |
| transform | VARCHAR(40) null | `date:DD/MM/YYYY`, `upper`, `map:M=MASCULIN,F=FEMININ`, `lookup:hr_person.matricule` |
| is_ignored | BOOLEAN | explicit ignore |

`dataio_import_job`

| Column | Type | Notes |
|---|---|---|
| routine_id | UUID | |
| file_key | VARCHAR(255) | uploaded CSV/XLSX |
| mode | VARCHAR(12) | `VALID_ONLY` (Importer les lignes valides seulement) / `ALL_OR_NOTHING` (Tout ou rien) |
| status | VARCHAR(12) | `UPLOADED` → `VALIDATED` (preview) → `RUNNING` → `DONE` / `FAILED` / `CANCELLED` |
| rows_total, rows_ok, rows_error | INTEGER | |
| preview | JSONB | first 10 rows + per-row errors (`[{line: 5, field: "Nom", message: "… est obligatoire"}]`) |
| report_key | VARCHAR(255) | CSV of rejected rows with reason, kept 90 days |
| pre_backup_id | UUID null | automatic backup when rows_total > 1 000 |

`dataio_export_job(routine_id, filters JSONB, status, file_key, rows, at, user_id)`.

---

## 8. Tables — Mail

### 8.1 `mail_server` — Serveurs (wizard: Réception · Envoi)

| Column | Type | UI key | Rules |
|---|---|---|---|
| name | VARCHAR(120) | `designation` | |
| in_protocol | VARCHAR(5) | `protocole` | `IMAP` / `POP` |
| in_host | VARCHAR(120) | `serveurIn` | |
| in_port | INTEGER | `portIn` | 1–65535; defaults IMAP 993 / POP 995 |
| in_certificate | VARCHAR(12) | `certificat` | `VALID` Certificat valide · `UNVERIFIED` Certificat non validé (accept self-signed) · `NONE` Aucun certificat (plain) |
| out_kind | VARCHAR(10) | `typeOut` | `SMTP` Serveur SMTP · `PHP_MAIL` Fonction mail · `SENDMAIL` |
| out_host | VARCHAR(120) | `serveurOut` | required if SMTP |
| out_port | INTEGER | `portOut` | required if SMTP; 465 / 587 / 25 |
| out_secure | BOOLEAN | `securisee` | Activée = TLS (465 implicit, 587 STARTTLS) |
| status | VARCHAR(10) | `statut` | `UNTESTED` Non testé · `OK` Connecté · `ERROR` Erreur |
| last_test_at, last_error | | | |

### 8.2 `mail_account` — Comptes e-mail

| Column | Type | UI key | Rules |
|---|---|---|---|
| user_id | UUID | `utilisateur` | null for the system account |
| server_id | UUID | `serveur` | |
| email | VARCHAR(120) | `email` | unique per company |
| login | VARCHAR(120) | `login` | default = email |
| password_enc | BYTEA | `motDePasse` | write-only; empty on update = unchanged |
| is_active | BOOLEAN | `actif` → `statut` Actif/Inactif | |
| is_system | BOOLEAN | | no-reply sender for automatic mails |
| last_sync_at, last_uid | | | IMAP incremental sync |

### 8.3 Message cache — `mail_message`, `mail_attachment`

| Column | Type | Notes |
|---|---|---|
| account_id | UUID | |
| folder | VARCHAR(20) | `INBOX` Réception · `SENT` Envoyés · `DRAFTS` Brouillons |
| uid | BIGINT | IMAP UID (unique per account+folder) |
| message_id | VARCHAR(255) | RFC 5322 |
| from_addr, to_addrs, cc_addrs, bcc_addrs | TEXT | |
| subject | VARCHAR(255) | |
| sent_at | TIMESTAMPTZ | |
| seen | BOOLEAN | UI bold/dot when false |
| has_attachments | BOOLEAN | |
| snippet | VARCHAR(200) | list preview |
| body_key | VARCHAR(255) | S3 (raw MIME) — fetched on open |

`mail_attachment(message_id, file_name, mime, size, file_key)`.

### 8.4 Internal messaging — `mail_internal_message`, `mail_internal_recipient`

| Table | Columns |
|---|---|
| `mail_internal_message` | sender_id, subject, body, sent_at, attachments (M2M core_attachment), is_draft |
| `mail_internal_recipient` | message_id, user_id, kind (`TO`, `CC`), read_at, deleted_at |

Folder "Messages internes" = union of received and sent internal messages.

---

## 9. Tables — Surveillance

### 9.1 `audit_trigger` — Déclencheurs

| Column | Type | UI key | Rules |
|---|---|---|---|
| module_code | VARCHAR(20) | `module` | |
| action | VARCHAR(40) | `action` | screen/controller code (salaires, payments, colis, openclose…) — must exist in the module manifest |
| functions | VARCHAR(20)[] | `fonctions` | subset of: create, edit, delete, valid, invalid, lock, unlock, attrib, simulation, open, close, update, deliver, cancel, login, restore, suspend, stop |
| label | VARCHAR(120) | `libelle` | "Traçage des salaires" |
| replication | VARCHAR(6) | `replication` | `NONE` Non · `SEND` Envoi · `RECEIVE` Réception · `BOTH` Envoi/Réception |
| message_template | TEXT | `template` | `{utilisateur} {fonction} {action} {id} {date}` — feeds notifications |
| status | VARCHAR(10) | `statut` | ACTIVE / INACTIVE |
| unique | (company_id, module_code, action) | | |

Cached in Redis (`audit:triggers:{company}`), invalidated on change.

### 9.2 `audit_event` — Historique

Partitioned by month (`PARTITION BY RANGE (at)`), append-only (DB role has INSERT/SELECT only).

| Column | Type | UI column | Notes |
|---|---|---|---|
| id | BIGINT identity | ID système | displayed long id |
| at | TIMESTAMPTZ | Date | |
| site_id | UUID | Serveur | "Bafoussam(2)" = site name + number |
| user_id | UUID null | Utilisateur | null for system jobs |
| username | VARCHAR(30) | | denormalised |
| module_code | VARCHAR(20) | Module | |
| action | VARCHAR(40) | Action | |
| function | VARCHAR(20) | Fonction | |
| trigger_id | UUID null | Libellé | null for always-on security events |
| label | VARCHAR(120) | Libellé | |
| object_type, object_id | VARCHAR(60), UUID | | for record timelines |
| status | VARCHAR(8) | Statut ✓ / ⊘ | `SUCCESS` Succès / `ERROR` Erreur |
| replication_out | VARCHAR(10) | Envoi | `NONE` —, `PENDING` En attente, `SENT` Envoyé, `FAILED` |
| replication_in | VARCHAR(10) | Réception | `NONE`, `RECEIVED` Reçu |
| file_key | VARCHAR(255) null | Fichier | attached evidence (e.g. generated PDF) |
| request_id | UUID | | correlation id |
| url | VARCHAR(255) | URL requête | |
| user_agent | VARCHAR(255) | Navigateur | |
| ip | INET | | |
| params | JSONB | Paramètres | sanitised (§12.8) |
| response | JSONB | Réponse | truncated to 16 KB |
| queries | TEXT | Requêtes | SQL statements (dev/diagnostic level only; disabled in production by default — see §16.5) |
| diff | JSONB | | field diff for edits |

Indexes: `(company_id, at DESC)`, `(company_id, user_id, at DESC)`, `(company_id, module_code, action, at DESC)`, `(object_type, object_id, at DESC)`, `(status) WHERE status = 'ERROR'`.

### 9.3 Replication — `repl_site`, `repl_queue`, `repl_batch`, `repl_conflict`

`repl_site`

| Column | Type | Notes |
|---|---|---|
| code | VARCHAR(40) | `replIdentifiant` |
| name | VARCHAR(60) | `replServeur` "Bafoussam(2)" |
| number | SMALLINT | the "(2)" |
| url | VARCHAR(200) | central only |
| is_central | BOOLEAN | |
| status | VARCHAR(12) | `CONNECTED` Connecté / `DISCONNECTED` Déconnecté / `ERROR` |
| last_sync_at | TIMESTAMPTZ | "Dernière synchronisation" |

`repl_queue` (outbound, "Progression : N requêtes")

| Column | Type | Notes |
|---|---|---|
| seq | BIGINT identity | per site, strictly increasing |
| origin_site_id | UUID | |
| table_name | VARCHAR(60) | |
| op | VARCHAR(6) | INSERT / UPDATE / DELETE |
| pk | UUID | |
| payload | JSONB | full row after change (or pk for delete) |
| version | INTEGER | row version for conflict detection |
| audit_event_id | BIGINT | |
| status | VARCHAR(8) | `PENDING`, `SENT`, `ERROR` |
| attempts | SMALLINT | |
| last_error | TEXT | |

`repl_batch` — journal "Derniers lots": `direction` (`SEND` Envoi / `RECEIVE` Réception), `batch_uuid` (idempotency), `started_at`, `finished_at`, `ops_count`, `ops_ok`, `ops_error`, `status` (`SUCCESS` Succès / `PARTIAL` Partiel · N erreurs / `FAILED`).
`repl_conflict` — `batch_id`, `table_name`, `pk`, `local_version`, `remote_version`, `resolution` (`REMOTE_WINS`, `LOCAL_WINS`, `MANUAL`), `details JSONB`, `resolved_by`, `resolved_at`.

---

## 10. Tables — Personal space

### 10.1 `ws_user_preference`

Merged in `iam_user` (`language`, `preferred_module`, `email_signature`) + `ws_user_preference(user_id, key, value JSONB)` for UI preferences (theme, sidebar collapsed, page sizes, last filters) — "Préférences" button of the legacy profile.

### 10.2 `ws_task` — Calendrier / tâches

| Column | Type | UI key | Rules |
|---|---|---|---|
| user_id | UUID | | owner |
| title | VARCHAR(160) | `titre` | required |
| priority | SMALLINT | `priorite` | 1 Très basse · 2 Basse · 3 Normale · 4 Haute · 5 Très haute |
| due_date | DATE | `date` | |
| due_time | TIME | `heure` | |
| description | TEXT | `description` | |
| status | VARCHAR(8) | `statut` | `TODO` À faire / `DONE` Validée |
| done_at | TIMESTAMPTZ | | |
| is_template | BOOLEAN | `predefinie` | "Tâches prédéfinies" |
| reminder_sent_at | TIMESTAMPTZ | | |

### 10.3 `ws_contact` — Carnet d'adresses

| Column | Type | UI key | Rules |
|---|---|---|---|
| owner_id | UUID | `proprietaire` | |
| scope | VARCHAR(8) | `portee` | `PUBLIC` Publique (visible to company) / `PRIVATE` Privée (owner only) |
| last_name | VARCHAR(60) | `nom` | required, uppercase |
| first_name | VARCHAR(80) | `prenom` | |
| personal_email | VARCHAR(120) | `emailPerso` | |
| personal_phone | VARCHAR(20) | `telPerso` | |
| company_name | VARCHAR(120) | `entreprise` | |
| job_title | VARCHAR(80) | `fonction` | |
| work_email | VARCHAR(120) | `emailPro` | |
| work_phone | VARCHAR(20) | `telPro` | |
| check | at least one of the 4 contact fields not null | | "Renseignez au moins un e-mail ou un téléphone" |

Trigram index on names/company for the header "Rechercher un contact" and ⌘K.

---

## 11. State machines

All transitions: `POST /api/admin/{resource}/{id}/{action}/` (+ `bulk/{action}/` with `{ids}` → `{done, skipped:[{id, reason}]}`). Each writes an `audit_event`.

### 11.1 User

| Action | UI label | From | To | Input | Side effects |
|---|---|---|---|---|---|
| `lock` | Verrouiller le compte | ACTIVE | LOCKED | `note` required | all sessions ended (`KILLED_BY_ADMIN`) |
| (auto) | | ACTIVE | LOCKED | | after `max_failed_logins` failures; notification `ACCOUNT_LOCKED` to admins |
| `unlock` | Déverrouiller | LOCKED | ACTIVE | | `failed_logins = 0` |
| `deactivate` | Désactiver | ACTIVE, LOCKED | INACTIVE | confirm | sessions ended; mail account deactivated; blocked if last active superuser |
| `reactivate` | Réactiver | INACTIVE | ACTIVE | | licence `max_users` checked |
| `reset_password` | Réinitialiser le mot de passe | ACTIVE | ACTIVE | confirm | token mailed (24 h), sessions ended, `must_change_password` |

### 11.2 Profile

| `deactivate` | Désactiver | ACTIVE | INACTIVE | privilege cache of holders invalidated |
|---|---|---|---|---|
| `reactivate` | Réactiver | INACTIVE | ACTIVE | |

### 11.3 Branch

| `close` | Fermer l'agence | ACTIVE | INACTIVE | users whose only branch is this one get a warning list; logins on this branch refused |
|---|---|---|---|---|
| `open` | Rouvrir | INACTIVE | ACTIVE | licence branch limit checked |

### 11.4 Mail account / Trigger

| `deactivate` / `activate` | ACTIVE ⇄ INACTIVE |
|---|---|

### 11.5 Backup

```
(create) ─▶ RUNNING ─▶ DONE ─(restore)─▶ DONE (restored_at set; a PRE_RESTORE backup is created first)
                 └──▶ FAILED
```

### 11.6 Module

```
ACTIVE ─(update)─▶ MAINTENANCE ─▶ ACTIVE (new version)        ─(licence expired)─▶ READ_ONLY ─(renew)─▶ ACTIVE
ACTIVE ─(restore)─▶ MAINTENANCE ─▶ ACTIVE
ACTIVE ─(uninstall)─▶ UNINSTALLED   (not for ADMIN)
```

### 11.7 Import job

`UPLOADED → VALIDATED → RUNNING → DONE | FAILED`, `UPLOADED|VALIDATED → CANCELLED`.

### 11.8 Task

`TODO → DONE` (Valider); `DONE → TODO` (Rouvrir).

### 11.9 Replication batch

`RUNNING → SUCCESS | PARTIAL | FAILED`; failed operations stay `ERROR` in `repl_queue` and are retried with exponential backoff (max 10 attempts, then notification `REPLICATION_ERROR`).

---

## 12. Business rules and algorithms

### 12.1 Authentication

1. `POST /api/auth/login {username, password, branch_code?}`.
2. Reject if user INACTIVE (`ACCOUNT_DISABLED`) or LOCKED (`ACCOUNT_LOCKED`) — same generic message for unknown user to avoid enumeration ("Identifiant ou mot de passe incorrect").
3. Wrong password ⇒ `failed_logins += 1`; at `max_failed_logins` ⇒ LOCKED + notification.
4. Branch: requested branch must be in allowed branches and ACTIVE; default = `default_branch_id`.
5. Session created; if active sessions > `max_concurrent_sessions` the oldest is ended (`MAX_SESSIONS`).
6. Password expired (`password_changed_at + expiry_days < today`) or `must_change_password` ⇒ response `200 {status: "PASSWORD_CHANGE_REQUIRED"}`; only `/api/me/password/` allowed until changed.
7. Licence: module READ_ONLY ⇒ write privileges of that module ignored for the session.
8. Rate limit: 10 attempts / 15 min per IP + username.
9. Security events always audited: `login`, `login_failed`, `logout`, `lock`, `unlock`, `password_change`, `password_reset`, `privileges_change`.

### 12.2 Screen lock ("Verrouiller l'écran")

- Front-end countdown = `lock_after_minutes`, reset on user activity; at 0 or on click the UI calls `POST /api/me/session/lock/`.
- Server sets `iam_user_session.locked_at`; every API call except `POST /api/me/session/unlock/ {password}` returns `423 SESSION_LOCKED`.
- Unlock verifies the password (counts toward failed logins).
- Server-side safety: a session idle for `lock_after_minutes` (no API call) is considered locked even if the client did not call lock.

### 12.3 Authorisation (privilege evaluation)

```
effective(user) =
  if user.is_superuser: ALL
  else ⋃ over active profiles p of user:
         { m.f.v | (p,m) ∈ profile_module ∧ (p,f) ∈ profile_function ∧ f.module=m
                   ∧ (p,v) ∈ profile_privilege ∧ v.function=f }
has_priv(user, "HRPAYROLL.salaires.validate") = code ∈ effective(user) ∧ module not READ_ONLY (for write privileges)
```

- Cached in Redis `iam:priv:{user_id}` (set of codes) for 10 min; invalidated on: profile grant change, profile status change, user profiles change, user superuser flag change, module licence change.
- Branch scope: list endpoints of other modules filter by `branch_id ∈ allowed_branches(user)` unless the user holds `{MODULE}.*.all_branches` (catalogue privilege "Toutes les agences").
- Menu building: `GET /api/me/menu/` returns modules → functions the user can at least read, used to render the sidebar of every module.
- "Voir les droits effectifs" = `GET /api/admin/users/{id}/effective-privileges/` grouped by module and function.

### 12.4 Users

- Username lowercase unique; work email unique.
- Matricule auto `USE{000}` via `core_number_sequence('USER')`.
- Creating without password ⇒ activation e-mail with set-password link (24 h).
- Default branch auto-added to allowed branches; at least one allowed branch.
- At least one active superuser must remain (checked on deactivate, lock, superuser flag removal).
- Licence `max_users` counts ACTIVE + LOCKED users.
- Linking to HR: if `employee_no` matches an `hr_person.matricule`, propose the link; on HR contract STOPPED, a notification suggests deactivating the user.

### 12.5 Profiles & privileges editor

- Save payload is the full tree (§13.4). Server computes the diff, rejects privileges whose function is not granted or functions whose module is not granted (`400 GRANT_HIERARCHY`), writes an audit event with the diff ("+HRPAYROLL.salaires.validate, −…").
- "Copier depuis un profil" = client copies the tree of another profile; server endpoint `POST /profiles/{id}/copy-from/{source_id}/` also available.
- Checking a function in the UI pre-selects its read privileges (Consulter / Voir…).

### 12.6 Modules, licences and updates

- Package: `.zip` containing `manifest.json`, code bundle, migrations, signature `manifest.sig` (Ed25519, publisher key embedded in Administration).
- Install/update: verify signature → check `to_version > installed version` and dependency constraints (`requires: {ADMIN: ">=2.0.5"}`) → `PRE_UPDATE` backup → module status MAINTENANCE → apply migrations in a transaction → sync catalogue (new functions/privileges are **not** granted to any profile except ADMINISTRATEUR) → document types → routines and triggers seeds → status ACTIVE → cache flush. Any failure ⇒ automatic restore of the pre-update backup.
- Licence key `XXXX-XXXX-XXXX-XXXX` decodes (signed payload) to `{company, module, expires_on, max_users, max_branches}`; invalid signature ⇒ `400 LICENCE_INVALID`; mismatching company/module ⇒ `400 LICENCE_MISMATCH`.
- Daily job: licence ≤ 30 days ⇒ notification; expired ⇒ module READ_ONLY.
- Uninstall: not ADMIN; requires a DONE backup of the module < 24 h; typed module name; data schema renamed `{schema}_archived_{date}` (not dropped); catalogue functions disabled; profiles grants kept but inactive.

### 12.7 Backups & restore

- One RUNNING backup per module (Redis lock).
- Scheduled per `backup_*_every` at 02:00 local, staggered by module.
- Retention: keep last 30 per module & kind + first backup of each month for 12 months + legal hold; purge job daily. Never delete the last DONE backup of a module.
- Restore preconditions: backup DONE; `module_version = installed version` (else `409 VERSION_MISMATCH`, propose update); typed module name; user privilege `ADMIN.sauvegardes.restore`.
- Restore process: PRE_RESTORE backup → module MAINTENANCE (other modules keep working; API of that module returns `503 MODULE_MAINTENANCE`) → `pg_restore --clean` into the module schema / S3 prefix restore → re-run integrity checks → ACTIVE → notification to all users of the module.
- Import of a `.bsk`: verify signature and checksum, company must match, stored as `IMPORTED`.
- Storage quotas: module usage > `quota_alert_mb` ⇒ notification `QUOTA_ALERT`; > `quota_max_mb` ⇒ uploads for that module refused (`507 QUOTA_EXCEEDED`).

### 12.8 Audit (triggers & events)

- `audit.emit()` is called by the service layer after each successful (or failed) business action. If an ACTIVE trigger matches `(module, action)` and `function ∈ trigger.functions`, an `audit_event` is stored; security and Administration events are always stored.
- If trigger.replication ∈ {SEND, BOTH} and the operation changed replicated tables, the queue entries are linked (`replication_out = PENDING`).
- Sanitisation: keys matching `/password|secret|token|licence|iban|rib|cni|card/i` are replaced by `"***"` in `params`/`response`; bodies > 16 KB truncated.
- SQL capture (`queries`) only when `settings.audit_capture_sql = true` (off in production).
- Retention: 24 months online (monthly partitions), then exported to S3 (Parquet) and partition dropped.

### 12.9 Replication

- Outbound: each write on a replicated table (declared in module manifests) inserts `repl_queue` in the same DB transaction (outbox pattern).
- Export ("Exporter"): send PENDING ops in `seq` order, batches of 500, `batch_uuid` for idempotency; central acknowledges per op; ack ⇒ SENT; error ⇒ ERROR with message.
- Import ("Importer"): pull ops for this site since `last_received_seq` per origin site; apply in order inside a transaction per batch.
- Conflict: `remote.version` ≤ `local.version` and local row changed since last sync ⇒ conflict. Default resolution last-writer-wins by `updated_at`; business locks override: closed payslips, validated payments, closed cash sessions are never overwritten (`LOCAL_WINS` + conflict record).
- "Tester la connexion" = `GET {central}/api/replication/ping` with HMAC signature; updates `repl_site.status` and latency.
- Automatic sync every 15 min when connected; manual buttons always available to users with `ADMIN.replication.*`.

### 12.10 Document templates

- Sandboxed Jinja2 (`SandboxedEnvironment`), autoescape on; no filesystem/network access; `{{contenu}}` injected as pre-rendered safe HTML by the calling module.
- Variables catalogue in Appendix D; unknown variables render as highlighted placeholders in preview (UI) and as empty strings in production with a warning in logs.
- Header/footer composition: final HTML = header.source + template.source + footer.source within the page box (`width_px × height_px`, params margins/orientation).
- Saving the file creates a version; "Restaurer la version enregistrée" in the editor reverts the textarea to the last saved version (client); `POST /templates/{id}/versions/{v}/restore/` restores older versions.
- Preview endpoint renders with company data and sample `contenu` per doc_type.

### 12.11 Import engine

1. Upload file (CSV `;` or `,` autodetected, UTF-8 / Windows-1252 autodetected, XLSX first sheet).
2. Header check: file headers must equal routine `headers` (order-insensitive, case-insensitive, accents-insensitive); missing ⇒ error; extra ⇒ ignored with warning.
3. Row validation uses the **target module serializers** (same rules as the screens: required fields, formats, uniqueness, FK lookups by natural key via `parent_tables`).
4. Preview: first 10 rows + full error list.
5. Run: `ALL_OR_NOTHING` ⇒ single transaction, abort on first error; `VALID_ONLY` ⇒ savepoint per row; defaults applied; audit event per job (not per row) with counts.
6. Report CSV of rejected rows. Export uses the same mapping in reverse.

### 12.12 Mail

- Test server: connect + authenticate IMAP/POP with the first active account of that server and SMTP `NOOP`/`EHLO`; timeout 10 s; store status.
- Sync: every 5 min per active account, IMAP IDLE optional; only headers + snippet cached; body fetched on open; messages stay on server.
- Send: from selected account; internal message bypasses SMTP; attachments ≤ 10 MB total; signature appended from user preference; sent copy appended to IMAP "Sent".
- System account used by `mail.send()` for automatic mails; bounce handling logs `MAIL_BOUNCE` notification.

### 12.13 Maintenance (dashboard)

| Action | Effect | Privilege |
|---|---|---|
| Vider le cache | Redis flush of company keys (privileges, lookups, dashboards, templates) | `ADMIN.maintenance.clear_cache` |
| Vider les logs | delete technical log files (application/server logs) older than 7 days, report freed size; **does not touch `audit_event`** | `ADMIN.maintenance.clear_logs` |
| Vider les brouillons | delete autosaved form drafts (`core_draft`) older than 30 days and mail drafts older than 90 days | `ADMIN.maintenance.clear_drafts` |

`platform_maintenance_run(kind, freed_bytes, items, user_id, at)` keeps history. `core_draft(user_id, screen, object_id, data JSONB, updated_at)` stores unsent forms (all modules).

### 12.14 Dashboard (`GET /api/admin/dashboard/`)

| Item | Definition |
|---|---|
| Utilisateurs actifs | count ACTIVE / total |
| Comptes verrouillés | count LOCKED |
| Profils | count ACTIVE / total |
| Modules | count installed (not UNINSTALLED), licences status |
| Dernière sauvegarde | latest DONE backup (date, module, kind) |
| Espace disque | Σ storage of modules + backups + attachments vs company quota; % used |
| Subtitle | active users · modules · locked accounts · errors in last 24 h |
| Activité 14 jours | per day: count of audit events, count with status ERROR |
| Activité récente | last 7 audit events |
| Modules & licences | per module: version, days remaining (null = permanent) |
| Maintenance | current cache size, log size, drafts count |

Cached 2 min.

---

## 13. REST API

### 13.1 Conventions

Same as the HR specification §12.1: JSON, cursor-free pagination (`page`, `page_size` 5/10/25/50, max 200), `search`, `ordering`, `facets` (status counters), `allowed_actions` per object, error envelope `{code, message, fields}`, `Idempotency-Key` on long actions, `version` for optimistic locking, `/{id}/history/` and `/{id}/duplicate/` on every resource. Base paths: `/api/auth/`, `/api/me/`, `/api/admin/`.

Additional status codes: `423 SESSION_LOCKED`, `503 MODULE_MAINTENANCE`, `507 QUOTA_EXCEEDED`.

### 13.2 Auth & self

| Method & path | Purpose |
|---|---|
| `POST /api/auth/login` | §12.1 → `{user, branch, menu, must_change_password}` |
| `POST /api/auth/logout` | end current session |
| `POST /api/auth/password-reset/request {email}` | always 202 (no enumeration) |
| `POST /api/auth/password-reset/confirm {token, password}` | |
| `POST /api/auth/branch {branch_code}` | switch working branch |
| `GET /api/me/` · `PATCH /api/me/` | profile card, preferences (language, preferred_module, signature, theme) |
| `GET /api/me/menu/` | modules/functions visible to the user (sidebar) |
| `GET /api/me/privileges/` | codes list (front-end guards) |
| `POST /api/me/password/ {old, new}` | §12.1 rules; ends other sessions |
| `GET /api/me/sessions/` · `DELETE /api/me/sessions/others/` | "Sessions ouvertes" / "Fermer les autres sessions" |
| `POST /api/me/session/lock/` · `POST /api/me/session/unlock/ {password}` | screen lock |
| `GET /api/me/counters/` | unread mails, pending tasks, contacts (profile tiles, header badges) |

### 13.3 Configuration

| Endpoint | Notes |
|---|---|
| `GET/PUT /api/admin/settings/` | `GET /settings/versions/` |
| `POST /api/admin/settings/logo/` | multipart |
| CRUD `/api/admin/currencies/` | `GET /currencies/{id}/rates/`; DELETE local → 403 |
| CRUD `/api/admin/branches/` + `close`, `open` | DELETE → 403 (use close) |
| CRUD `/api/admin/templates/` | `?module=&doc_type=&branch=`; `GET /templates/doc-types/?module=` (wizard select); `GET/PUT /templates/{id}/source/`; `GET /templates/{id}/versions/`; `POST /templates/{id}/versions/{v}/restore/`; `POST /templates/{id}/preview/ {source?}` → HTML; `GET /templates/{id}/preview.pdf`; `GET /templates/variables/?module=` |

### 13.4 Security

| Endpoint | Notes |
|---|---|
| CRUD `/api/admin/profiles/` + `deactivate`, `reactivate` | DELETE → 409 IN_USE if held |
| `GET /api/admin/profiles/{id}/privileges/` | tree `{modules:[codes], functions:{MODULE:[fn codes]}, privileges:{"MODULE/fn":[priv codes]}}` (exact shape used by the UI editor) |
| `PUT /api/admin/profiles/{id}/privileges/` | full tree; returns `{diff:{added:[], removed:[]}}` |
| `POST /api/admin/profiles/{id}/copy-from/{source}/` | |
| `GET /api/admin/catalog/` | modules → functions → privileges (labels, codes, `is_read`) |
| CRUD `/api/admin/users/` | body `profiles: [names|ids]`, `branches: [codes]`; `password` write-only |
| `POST /api/admin/users/{id}/lock|unlock|deactivate|reactivate|reset-password/` | |
| `GET /api/admin/users/{id}/effective-privileges/` | |
| `GET /api/admin/users/{id}/sessions/` · `DELETE /api/admin/users/{id}/sessions/` | force logout |
| `GET /api/admin/modules/` | cards data |
| `PATCH /api/admin/modules/{code}/config/` | `backup_data_every, backup_files_every, quota_max_mb, quota_alert_mb` |
| `POST /api/admin/modules/{code}/licence/ {key}` | |
| `POST /api/admin/modules/install/` (multipart package) → `202 {job_id}`; `GET /api/admin/module-jobs/{id}/` | progress |
| `POST /api/admin/modules/{code}/uninstall/ {confirm_name}` | |
| `GET /api/admin/modules/{code}/catalog/` | "Détail" |
| `GET /api/admin/backups/?module=&status=` | |
| `POST /api/admin/backups/ {module, kind}` → `202` | "Nouvelle sauvegarde" |
| `POST /api/admin/backups/import/` (multipart .bsk) | "Importer" |
| `GET /api/admin/backups/{id}/download/` → pre-signed URL (5 min) | |
| `POST /api/admin/backups/{id}/restore/ {confirm_name}` → `202 {job_id}` | |
| `DELETE /api/admin/backups/{id}/` | §3.3 |
| CRUD `/api/admin/import-routines/` | body includes `fields: [{source_column, target_field, transform, is_ignored}]`; `GET /import-routines/targets/?module=` lists importable tables and fields |
| `GET /api/admin/import-routines/{id}/template.csv` | "Télécharger le modèle CSV" |
| `POST /api/admin/import-routines/{id}/jobs/` (multipart file) → job with preview | |
| `POST /api/admin/import-jobs/{id}/run/ {mode}` · `POST …/cancel/` · `GET /api/admin/import-jobs/{id}/` · `GET …/report.csv` | |
| `POST /api/admin/import-routines/{id}/export/ {filters}` → `202 {job_id}` | |

### 13.5 Mail

| Endpoint | Notes |
|---|---|
| CRUD `/api/admin/mail-servers/` + `POST /{id}/test/` | |
| CRUD `/api/admin/mail-accounts/` + `activate`, `deactivate`, `POST /{id}/test/` | |
| `GET /api/me/mail/folders/` | counts per folder |
| `GET /api/me/mail/messages/?folder=&search=&page=` | |
| `GET /api/me/mail/messages/{id}/` | body, attachments (marks seen) |
| `POST /api/me/mail/messages/` | send `{account_id, internal, to[], cc[], bcc[], subject, body, attachment_ids[]}` |
| `POST /api/me/mail/drafts/` · `DELETE /api/me/mail/messages/{id}/` | |
| `GET /api/me/mail/messages/{id}/attachments/{aid}/` | |

### 13.6 Surveillance

| Endpoint | Notes |
|---|---|
| CRUD `/api/admin/audit-triggers/` + `activate`, `deactivate` | `GET /audit-triggers/actions/?module=` (manifest actions & functions for the form) |
| `GET /api/admin/audit-events/?from=&to=&module=&user=&status=&action=&search=&page=` | list (no payloads) |
| `GET /api/admin/audit-events/{id}/` | full detail: url, user_agent, params, response, queries, diff |
| `POST /api/admin/audit-events/export/ {filters}` → CSV job | |
| `GET /api/admin/replication/` | site params, status, pending count, last sync, last 20 batches |
| `POST /api/admin/replication/test/` | |
| `POST /api/admin/replication/push/` · `POST /api/admin/replication/pull/` → `202 {batch_id}` | progress via `GET /api/admin/replication/batches/{id}/` |
| `GET /api/admin/replication/conflicts/` · `POST /conflicts/{id}/resolve/ {resolution}` | |

### 13.7 Personal space

| Endpoint | Notes |
|---|---|
| CRUD `/api/me/tasks/?from=&to=&status=&template=` + `POST /{id}/done/`, `/{id}/reopen/` | month view queries by date range |
| CRUD `/api/me/contacts/?scope=PUBLIC|PRIVATE|ALL&search=` | public contacts editable by owner or `ADMIN.contacts.manage` |

### 13.8 Dashboard & maintenance

`GET /api/admin/dashboard/`, `POST /api/admin/maintenance/cache/`, `POST /api/admin/maintenance/logs/`, `POST /api/admin/maintenance/drafts/` → `{freed_bytes, items}`.

### 13.9 Example payloads

#### Privileges tree
```json
PUT /api/admin/profiles/7c1…/privileges/
{
  "modules": ["HRPAYROLL"],
  "functions": { "HRPAYROLL": ["salaires", "paiements"] },
  "privileges": {
    "HRPAYROLL/salaires": ["read", "simulate", "validate", "payslip"],
    "HRPAYROLL/paiements": ["read", "validate"]
  }
}
→ 200 { "diff": { "added": ["HRPAYROLL.paiements.validate"], "removed": [] } }
```

#### Create user
```json
POST /api/admin/users/
{ "title": "MRS", "last_name": "EYENGA", "first_name": "Prisca", "employee_no": "",
  "job_title": "Chargée RH", "work_email": "peyenga@transport-express.cm",
  "is_superuser": false, "username": "peyenga", "password": "",
  "profiles": ["DRH"], "default_branch": "SIEGE", "branches": ["SIEGE"] }
→ 201 { "id": "…", "employee_no": "USE015", "status": "ACTIVE", "activation_mail_sent": true }
```

#### Import job
```json
POST /api/admin/import-routines/{id}/jobs/   (multipart file)
→ 201 { "id": "…", "status": "VALIDATED", "rows_total": 6, "rows_ok": 4, "rows_error": 2,
        "preview": { "rows": [[…]], "errors": [ {"line": 6, "field": "Nom", "message": "« Nom » est obligatoire"},
                                                 {"line": 5, "field": "Datenaiss", "message": "date invalide (31/02/1990)"} ] } }
POST /api/admin/import-jobs/{id}/run/ { "mode": "VALID_ONLY" } → 202
```

---

## 14. Authorisation model

### 14.1 Administration catalogue (privileges required by this module's endpoints)

| Function (code) | Privileges (code → label) |
|---|---|
| `parametrage` Paramétrage | read Consulter · create Créer · edit Modifier |
| `devises` Devises | read · create · edit · delete · export · print |
| `agences` Agences | read · create · edit · delete (close/open) · export · print |
| `modeles` Modèles de documents | read · create · edit · delete · export · print · edit_file Éditer le fichier |
| `profils` Profils | read · create · edit · delete · export · print · edit_privileges Éditer les privilèges |
| `utilisateurs` Utilisateurs | read · create · edit · delete · export · print · reset_password · lock_unlock |
| `modules` Modules | read · install Installer / mettre à jour · licence Renouveler la licence · uninstall · configure |
| `sauvegardes` Sauvegardes | read · create · import · restore · download · delete |
| `routines` Import / Export | read · create · edit · delete · export · print · import · export_data |
| `messagerie` Messagerie | read · create · edit · delete · test |
| `declencheurs` Déclencheurs | read · create · edit · delete · export · print |
| `historique` Historique | read · export |
| `replication` Réplication | read · connect · push · pull |
| `maintenance` Maintenance | clear_cache · clear_logs · clear_drafts |

Personal space endpoints (`/api/me/…`) need only authentication.

### 14.2 Special rules

- Granting `is_superuser` or editing privileges of the ADMINISTRATEUR profile requires `is_superuser`.
- A user cannot remove their own `profils.edit_privileges` / `utilisateurs.edit` (lock-out protection).
- Branch-scoped admins (optional flag `ADMIN.utilisateurs.branch_scope`) manage only users whose allowed branches ⊆ their own.

---

## 15. Background jobs and integrations

| Task | Trigger | Description |
|---|---|---|
| `platform.run_backup(module, kind, origin)` | API / beat | dump → encrypt → S3 → checksum; updates status; failure ⇒ `BACKUP_FAILED` notification |
| `platform.restore_backup(id)` | API | §12.7 |
| `platform.install_package(job)` | API | §12.6 |
| `platform.scheduled_backups` | beat 02:00 | per module policy |
| `platform.retention_purge` | beat 03:30 | §12.7 |
| `platform.licence_and_quota_check` | beat 06:00 | notifications, READ_ONLY switch |
| `dataio.run_import(job)` / `dataio.run_export(job)` | API | |
| `mail.sync_account(id)` | beat every 5 min | |
| `mail.send_queue` | on demand | retries with backoff |
| `replication.push` / `replication.pull` | beat 15 min + API | |
| `audit.rotate_partitions` | beat monthly | create next partition, archive > 24 months |
| `workspace.task_reminders` | beat every 5 min | `TASK_DUE` notifications |
| `iam.expire_sessions` | beat every 5 min | idle sessions → locked / ended |
| `iam.password_expiry_notice` | beat daily | 7 days before expiry |

Integrations: SMTP/IMAP; S3; KMS for secrets; central replication API; ClamAV for uploads; GeoIP (optional) for session city; G-Accounting uses `core_currency` / `core_exchange_rate`.

---

## 16. Seed data, non-functional requirements, migration, testing, open points

### 16.1 Seed

| Data | Content |
|---|---|
| Company settings | Transport Express Cameroun SA, sigle TEC, Douala, XAF, NIU, RCCM, contacts; security defaults (30 min lock, 8 chars, 90 days, 5 failures, 3 sessions) |
| Currencies | XAF (local, 1), EUR 655.957, USD 550, GBP 900, NGN 0.38 |
| Branches | SIEGE Siège social, DLA Douala, YDE Yaoundé, BTA Bertoua, BTRI Batouri, GRB Garoua-Boulaï, BAF Bafoussam, NGD Ngaoundéré, BETARE Bétaré-Oya, MANPANG Mampang |
| Modules | ADMIN 2.0.5 (permanent), ACCOUNTING 1.0.6, HRPAYROLL 2.0.5, BUSINESS 2.0.5, BOOKING 2.0.4 + their manifests (catalogue) |
| Profiles | ADMINISTRATEUR, DRH, DAF, COMPTABLE, GUICHET, CAISSIER AGENCE, CHEF D'AGENCE, CHEF DE PISTE, SERVICE TECHNIQUE, COURRIER (RÉCEPTION), COURRIER (ENVOI), CHEF COURRIER, INFORMATICIEN (inactive), ASSISTANCE (inactive) |
| Users | `admin` (superuser) + migrated accounts |
| Templates | ENTETE / PIED standards + module templates (18 in the prototype list: BUSCOLFISC…, PAYMENT, BULLETIN, CONTRAT, FACTURE, JOURNAL) |
| Routines | the 11 legacy routines (Importer les véhicules, le timesheet, les contrats, les routines, le personnel, les services, les postes, les caisses, les banques, les fournisseurs, le plan comptable) |
| Triggers | the 16 legacy listeners (HR: payments, salaires, deductions, attributions, transferts, suspensions, promotions, missions, conges, contrats; BOOKING: openclose, colis, reservations; ACCOUNTING: ecritures; ADMIN: utilisateurs, sauvegardes) |
| Mail | one server (IMAP 993 / SMTP 465 TLS), system account no-reply |

### 16.2 Performance

| Operation | Target |
|---|---|
| Privilege check | < 1 ms (Redis set) |
| Login | p95 < 400 ms (Argon2 tuned ~200 ms) |
| Audit list (filters, 15 rows) on 10 M events | p95 < 500 ms (partition pruning + indexes) |
| Dashboard | < 200 ms cached |
| Backup 500 MB schema | < 5 min |
| Import 10 000 rows | < 2 min |

### 16.3 Security

- OWASP ASVS L2 target. HTTPS/HSTS; secure cookies (HttpOnly, SameSite=Lax) or short-lived JWT + refresh rotation.
- Argon2id passwords; password history 5; breached-password check (k-anonymity API, optional).
- Optional TOTP 2FA for superusers and ADMIN privileges (recommended, see open points).
- Secrets encrypted with KMS-managed key; key rotation supported (`*_enc` re-encryption job).
- Uploads: MIME sniffing, size limits, antivirus, private bucket, pre-signed URLs.
- Template sandbox; no `<script>` / event handlers in rendered PDFs.
- Audit append-only at DB privilege level; separate DB role for the app (no DDL in production except migrations role).

### 16.4 Migration from V 2.0.5

| Legacy route / table | Target |
|---|---|
| `standard/parametrage` | `core_company_settings` |
| `standard/devise` | `core_currency` + one `core_exchange_rate` per currency |
| `standard/agence` | `core_branch` (cigle may be empty in legacy → generate from name; flag for review) |
| `standard/modele` | `tpl_document_template` (+ files converted to Jinja2 syntax; placeholders mapping table) |
| `standard/profiluser` + privileges ("Editer les Modules / Fonctions / Privileges") | `iam_profile` + grants, mapping legacy function/privilege ids (e.g. `15196617061823686` Bagages) to catalogue codes |
| `standard/utilisateur` | `iam_user` (passwords cannot be migrated if hashed with an incompatible algorithm ⇒ `must_change_password` + activation mail) |
| `standard/module` | `platform_installed_module` (versions, dates, licences) |
| `standard/sauvegarde` | not migrated (legacy table empty); first full backup taken after go-live |
| `standard/routine` (`sal_personnels.*` mappings) | `dataio_import_routine` + fields, target fields renamed to the new schema |
| `standard/serveurmail`, `comptemail` | `mail_server`, `mail_account` (passwords re-entered) |
| `standard/listener` | `audit_trigger` |
| `standard/tracking` | `audit_event` (historical rows imported into archived partitions, read-only) |
| profil / messages / taches / adresses | `iam_user` prefs, `mail_internal_message`, `ws_task`, `ws_contact` |

Reconciliation: counts per table; every legacy user can log in (or received an activation mail); privileges comparison report per profile (legacy vs new effective codes).

### 16.5 Testing

- Unit: privilege evaluation (hierarchy, inactive profile, superuser, READ_ONLY module), password policy, lock-out, session limits, screen lock (423), licence decoding, template resolution order, sanitisation of audit payloads, import validation and modes, conflict resolution rules.
- Integration: backup → restore round-trip on a module schema; module update with failing migration ⇒ automatic rollback; IMAP/SMTP test against a local GreenMail container; replication push/pull between two test sites.
- Security tests: privilege escalation attempts (edit own grants, grant superuser), IDOR on `/api/me/*`, template injection, CSV injection in exports (`=`, `+`, `-`, `@` prefixed cells escaped).
- E2E (Playwright) on the build-reference flows: create user → assign profile → login as user → menu shows only granted functions.

### 16.6 Open points

1. 2FA: mandatory for superusers? for all users of ADMIN functions?
2. SQL capture in Historique (`queries`) — keep in production for diagnosis (performance and data-exposure cost) or only on demand?
3. Branch creation: managed by the client or only by the publisher through the licence?
4. Replication: is the central server the BrainStore cloud or a client server? Conflict policy per table to be validated per module.
5. Backup storage: on-premises disk (legacy quota 1 000 Mo) vs S3-compatible object storage with separate quota.
6. Retention durations (audit 24 months, backups 30 + 12 monthly, import reports 90 days) to confirm with the client's legal obligations.
7. Licence key format and publisher signing process (who issues keys, offline activation).
8. Internal messaging vs a future chat module: keep in Administration?

---

## Appendix A — Screen → API → Tables matrix

| Menu | Screen | Main endpoints | Tables |
|---|---|---|---|
| Tableau de bord | Santé de la plateforme | `/admin/dashboard/`, `/admin/maintenance/*` | iam_user, iam_profile, platform_installed_module, platform_backup, audit_event, platform_maintenance_run, core_draft |
| Configuration | Paramétrage | `/admin/settings/` | core_company_settings (+ version) |
| | Devises | `/admin/currencies/` | core_currency, core_exchange_rate |
| | Agences | `/admin/branches/` | core_branch |
| | Modèles de documents (+ éditeur, aperçu) | `/admin/templates/…` | tpl_document_template (+ user, version) |
| Sécurité | Profils (+ Privilèges) | `/admin/profiles/…`, `/admin/catalog/` | iam_profile, iam_profile_module/function/privilege, iam_*_catalog |
| | Utilisateurs | `/admin/users/…` | iam_user, iam_user_profile, iam_user_branch, iam_user_session, iam_password_history |
| | Modules | `/admin/modules/…`, `/admin/module-jobs/…` | platform_installed_module, platform_module_update_job |
| | Sauvegardes | `/admin/backups/…` | platform_backup |
| | Import / Export | `/admin/import-routines/…`, `/admin/import-jobs/…` | dataio_import_routine (+ field), dataio_import_job, dataio_export_job |
| Client de messagerie | Serveurs | `/admin/mail-servers/` | mail_server |
| | Comptes e-mail | `/admin/mail-accounts/` | mail_account |
| Surveillance | Déclencheurs | `/admin/audit-triggers/` | audit_trigger |
| | Historique | `/admin/audit-events/` | audit_event |
| | Réplication | `/admin/replication/…` | repl_site, repl_queue, repl_batch, repl_conflict |
| Espace personnel | Mon profil | `/me/`, `/me/password/`, `/me/sessions/`, `/me/counters/` | iam_user, iam_user_session, ws_user_preference |
| | Messagerie | `/me/mail/…` | mail_message, mail_attachment, mail_internal_message, mail_internal_recipient |
| | Calendrier | `/me/tasks/` | ws_task |
| | Carnet d'adresses | `/me/contacts/` | ws_contact |
| Global | Verrouillage, ⌘K, notifications | `/me/session/lock|unlock/`, `/admin/search/`, `/me/notifications/` | iam_user_session, core_notification |

## Appendix B — Validation and error messages

| Code | Message (FR, displayed as is) |
|---|---|
| REQUIRED | Ce champ est requis |
| CODE_EXISTS | Ce code existe déjà |
| CURRENCY_EXISTS | Cette devise existe déjà |
| BRANCH_EXISTS | Ce sigle existe déjà |
| RATE_POSITIVE | Le taux doit être supérieur à 0 |
| LOCAL_CURRENCY_LOCKED | La devise locale ne peut plus être changée : des écritures existent |
| USERNAME_FORMAT | 3 à 30 caractères : a-z, 0-9, . _ - |
| USERNAME_EXISTS | Cet identifiant existe déjà |
| EMAIL_EXISTS | Cette adresse e-mail est déjà utilisée |
| PASSWORD_TOO_SHORT | Au moins {n} caractères |
| PASSWORD_REUSED | Ce mot de passe a déjà été utilisé récemment |
| PASSWORD_CONFIRM | La confirmation ne correspond pas |
| PASSWORD_WRONG | Mot de passe actuel incorrect |
| LOGIN_FAILED | Identifiant ou mot de passe incorrect |
| ACCOUNT_LOCKED | Compte verrouillé. Contactez votre administrateur. |
| ACCOUNT_DISABLED | Compte désactivé |
| SESSION_LOCKED | Session verrouillée. Saisissez votre mot de passe pour reprendre. |
| LAST_SUPERUSER | Au moins un super administrateur actif est requis |
| GRANT_HIERARCHY | Un privilège exige que sa fonction et son module soient cochés |
| PROFILE_IN_USE | Profil attribué à {n} utilisateur(s) : désactivez-le plutôt |
| LICENCE_INVALID | Code invalide : format XXXX-XXXX-XXXX-XXXX |
| LICENCE_MISMATCH | Ce code ne correspond pas à ce module ou à cette société |
| LICENCE_LIMIT | Limite de la licence atteinte ({n}) |
| PACKAGE_SIGNATURE | Paquet non signé ou signature invalide |
| PACKAGE_VERSION | La version du paquet doit être supérieure à la version installée |
| BACKUP_RUNNING | Une sauvegarde est déjà en cours pour ce module |
| BACKUP_REQUIRED | Aucune sauvegarde de moins de 24 h pour ce module. Lancez une sauvegarde d'abord. |
| VERSION_MISMATCH | La sauvegarde est en version {a}, le module est en {b} |
| CONFIRM_NAME | Nom du module incorrect |
| SYSTEM_MODULE | Le module Administration ne peut pas être désinstallé |
| QUOTA_ALERT_ORDER | Le quota d'alerte doit être inférieur au quota max |
| QUOTA_EXCEEDED | Quota de stockage du module atteint |
| IMPORT_HEADERS | En-têtes du fichier différents de la routine : {missing} |
| IMPORT_ROW_REQUIRED | Ligne {l} : « {field} » est obligatoire |
| IMPORT_ROW_DATE | Ligne {l} : date invalide ({value}) |
| MAPPING_FIELD | Champ cible inconnu : {field} |
| TRIGGER_FUNCTIONS | Cochez au moins une fonction |
| CONTACT_CHANNEL | Renseignez au moins un e-mail ou un téléphone |
| MAIL_RECIPIENT | Indiquez au moins un destinataire |
| MAIL_CONNECT | Connexion impossible : {detail} |
| TASK_TITLE | Le titre est requis |
| TEMPLATE_SYNTAX | Erreur dans le modèle, ligne {l} : {detail} |
| MODULE_MAINTENANCE | Module en maintenance, réessayez dans quelques minutes |

## Appendix C — Privilege catalogue format

Each module ships `manifest.json`:

```json
{
  "code": "HRPAYROLL", "name": "G-HR & Payroll", "version": "2.0.5",
  "requires": { "ADMIN": ">=2.0.5" },
  "functions": [
    { "code": "salaires", "label": "Salaires", "menu": "Gestion de la Paie",
      "privileges": [
        { "code": "read", "label": "Consulter", "is_read": true },
        { "code": "simulate", "label": "Lancer la simulation" },
        { "code": "validate", "label": "Valider" },
        { "code": "invalidate", "label": "Invalider" },
        { "code": "close", "label": "Clôturer" },
        { "code": "reopen", "label": "Annuler la clôture" },
        { "code": "delete", "label": "Supprimer" },
        { "code": "payslip", "label": "Bulletin de paie" } ] }
  ],
  "document_types": ["BULLETIN", "PAYMENT", "CONTRAT", "ATTESTATION", "ORDREMISSION"],
  "audit_actions": { "salaires": ["create", "edit", "lock", "unlock"], "payments": ["simulation", "create", "edit", "delete", "valid", "invalid"] },
  "replicated_tables": ["hr_person", "hr_contract", "pay_payment"],
  "importable_tables": { "hr_person": ["matricule", "last_name", "first_name", "sex", "birth_date", "…"] },
  "seed_routines": ["Importer le personnel", "Importer les contrats", "…"],
  "seed_triggers": [ { "action": "salaires", "functions": ["create", "edit", "lock", "unlock"], "label": "Traçage des salaires" } ]
}
```

Catalogue sync is idempotent (upsert by codes); removed functions/privileges are flagged `is_active = false` (grants kept for audit, ignored at evaluation).

## Appendix D — Template variables

| Variable | Source |
|---|---|
| `{{entreprise.nom}}` | settings.legal_name |
| `{{entreprise.sigle}}` | settings.short_name |
| `{{entreprise.adresse}}` | settings.address, city |
| `{{entreprise.telephone}}` | settings.phone |
| `{{entreprise.niu}}` | settings.niu |
| `{{entreprise.rccm}}` | settings.rccm |
| `{{entreprise.siteweb}}` | settings.website |
| `{{entreprise.logo}}` | pre-signed URL / data URI of the logo |
| `{{agence.nom}}`, `{{agence.adresse}}`, `{{agence.telephone}}` | current or document branch |
| `{{utilisateur.nom}}` | user printing the document |
| `{{date}}`, `{{heure}}` | render time (Africa/Douala) |
| `{{contenu}}` | HTML body provided by the calling module |
| module-specific | declared per `doc_type` in the manifest (e.g. BULLETIN: `{{salarie.nom}}`, `{{periode}}`, `{{lignes}}`, `{{net}}`) |

Filters available: `money` (XAF, spaces), `date('DD/MM/YYYY')`, `upper`, `default('—')`, `qr` (QR code image for tickets).
