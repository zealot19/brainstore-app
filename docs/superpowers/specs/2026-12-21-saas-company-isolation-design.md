# SaaS company URLs, provisioning and database isolation

21 December 2026 · Design proposal · Not implemented or approved yet

## Requested outcome

One hosted platform serves independent companies at URLs such as:

- `https://domain/platform/` — General Administrator console.
- `https://domain/amour-mezam/` — Amour Mezam login and business modules.
- `https://domain/moghamo/` — MOGHAMO login and business modules.

The General Administrator creates a company, selects its country preset and modules/offer, provisions its isolated database, appoints its Company Administrator and hands over a private invitation. The Company Administrator configures that company's operation and normal employee roles. Each company can be exported directly as a complete independent database, with its files and restore metadata.

The user's standing instruction to commit and push substantial checkpoints remains in force. This document proposes the implementation boundary; it does not authorise overwriting current databases or upgrading a shared demonstration server.

## Current implementation and implications

- `config/settings/base.py` configures one default database. Company separation currently relies on company/branch filters.
- `core.Company` and `core.CompanySettings` already hold company identity and regional fields. The existing institution console creates another company and initial superuser in that same database; it does not provision a separate database.
- `iam.User` requires company ownership. Username/email uniqueness is currently global to that database. Company superuser and explicitly granted platform operator are already distinct concepts, but neither currently provides company URL/database routing.
- `core.middleware.RequestContextMiddleware` derives company from the authenticated user. SaaS must resolve the URL/company/database before session/authentication queries.
- Two hundred `transaction.atomic` uses and two `on_commit` uses occur across 67 application files. An ORM router alone does not select a transaction's connection. Direct `connection`/raw SQL paths, background workers and commands must also receive the correct database context.
- Some JavaScript links and notifications use absolute root paths. These, redirects, printed document URLs, media, reset links and replication endpoints must retain the company prefix.
- Cameroon defaults already appear in core and module seed data. HR seeds explicitly require checking against current finance law; some defaults are transport-sector choices rather than universal country rules.

## Architecture choices

### Recommended: central directory plus one physical database per company

Keep the Django application/codebase. Add a central control database holding the tenant directory, General Administrator, provisioning/export jobs, offer/module availability and platform audit. Each company has its own PostgreSQL database and database role in production. Local development uses separate SQLite files to exercise the same boundary; this is not production PostgreSQL concurrency evidence.

Shared web workers use an explicit request/task-local tenant context and Django database routing. Transactions, callbacks, direct connections, storage and caches use that same context. Tenant models do not silently fall back to the control database. Central-only records always use the control alias. No cross-database foreign keys are introduced: directory references to a tenant company/owner are UUID values with explicit validation.

The control database can retain the existing application's technical platform account/company records needed by current authentication, but contains no customer's operational records. Every company database contains its local company identity, users/profiles/sessions/MFA, settings, business records, documents, audit, local jobs and synchronization state. Module catalogues/migration metadata are installed in each tenant database as required by their local foreign keys.

Alternative: a dedicated application worker/container per company behind the same URL gateway. This naturally preserves today's single-database transaction assumptions and adds process isolation, at a higher per-company memory/deployment cost. It remains a possible deployment mode; the first proposal uses shared workers with explicitly tested routing/transactions to avoid requiring one always-on worker per customer.

A shared database with filters or separate schemas is not the proposed solution: the user explicitly wants separate company databases and direct independent export.

## URL and access rules

- A public, normalized company slug is generated from its name and checked for uniqueness/reserved routes. Display-name changes do not rename a database. Internal database/file names use generated IDs, never untrusted company-name text.
- Company login, password reset/invitation, MFA, AJAX, documents, downloads, redirects and sync endpoints remain beneath `/<company-slug>/`.
- Unknown, inactive or failed-provisioning slugs receive a controlled response before tenant authentication/business queries. No company picker or arbitrary database alias from user input determines routing.
- Each company has separately scoped session/CSRF cookies and cache keys. Logging into two companies in separate tabs must not mix identities, drafts or financial actions. Reusing the same username/email in different company databases is supported.
- The existing standalone deployment remains a separate compatible mode during transition. In SaaS mode unprefixed business routes do not bypass tenant resolution.
- Use async-safe context, reset it on success/error, and cover concurrent requests, streaming downloads, worker retries and management commands. Database objects from one context must never be silently saved into another.

## Three account categories and handover

### General Administrator

One designated active platform owner, protected by MFA, manages company creation, status, country-pack availability, initial Company Administrator handover, module/offer allocation and complete exports. Platform authority cannot be granted by a Company Administrator or tenant profile editor. Recovery and owner replacement are explicit audited operator procedures.

Open policy question sent to the user: should this account have unrestricted access to each company's business screens, or manage companies/exports with entry only through an explicit audited support session? Proposed default is the latter. Such a support session must be intentional, time-bounded, visibly identified and attributable to the real platform actor in both audit contexts; it must not silently impersonate an employee.

### Company Administrator

Exactly one designated active Company Administrator/owner per company. They administer local users, branches, module roles, document layouts and permitted company settings. They cannot create other tenant databases, inspect the control database, assign General Administrator rights or obtain another company's export.

Ownership transfer replaces the owner atomically and invalidates obsolete privileged sessions. It does not leave the company ownerless or create two active owners. Ordinary managers can still receive granular HR/accounting/transport permissions without becoming additional Company Administrators. Existing multiple-superuser situations require an explicit owner-selection step in migration.

### Normal users

Individual accounts remain in their own company database with the existing module/function/action and branch/owner/treasury/journal restrictions. Having a company-prefixed URL does not replace those internal permissions.

### Provisioning/handover sequence

1. General Administrator enters display/legal names, unique slug, country (Cameroon selected by default), module/offer choice and owner contact.
2. Review shows the company URL and exact defaults/profile version before submission.
3. A durable provisioning job reserves the slug, creates database/role/private storage, migrates the schema, applies the selected country/module reference pack and creates the single initial Company Administrator.
4. Retries resume the same job/company identity without duplicate databases or owners. Failures remain non-active and expose a clear repair/retry state; they never claim success while only partly provisioned.
5. After invariant checks succeed, activate the company. Give the General Administrator its URL and an expiring one-use invitation; email it through configured delivery or offer a controlled copy-link handover. Do not display/store a reusable default password for every customer.
6. The owner sets their password, completes MFA, checks the setup summary and adds local staff/branches. Company-specific legal identifiers, real bank details and opening balances are entered by that company; no fictional business data is generated.

The web process does not receive unrestricted database-creation authority. A narrowly configured provisioning worker performs database/role creation. Existing signed module entitlement checks remain intact; selecting an offer does not invent a licence or bypass verification.

## Selectable Cameroon configuration pack

Cameroon (`CM`) is the selected country at creation. The form displays a preview rather than a country label with no effect. Country packs are versioned and applied idempotently; the applied version and overrides are recorded.

| Setting family | Cameroon initial behaviour |
|---|---|
| Telephone | Country dialling code `+237`, regular national number length 9. Accept formatted national or international input and normalize consistently. Do not require the mobile prefix for legitimate fixed-line contacts. Provider-specific mobile validation remains separate. Foreign contacts can specify their actual country. |
| Currency | XAF local currency, appropriate integer-franc presentation/rounding policy and local-rate identity. |
| Locale | Africa/Douala, day/month/year display, French initial interface/documents with English selectable. |
| Legal identity | Cameroon-oriented NIU/RCCM/CNPS/VAT fields and applicable validation; actual identifiers remain company-entered, not fabricated. |
| Accounting | Approved SYSCOHADA-oriented reference chart/journals/mappings and numbering defaults for enabled modules. No invented opening journal/balances. |
| Commerce | Versioned country-specific tax/reference defaults for enabled modules, document wording, units and numbering; separate company/sector decisions remain configurable. |
| HR/payroll | Versioned, sourced effective-date tax/social references for enabled modules, with clear distinction between national parameters and sector/collective-agreement rules. Reconcile existing seed data against approved current sources before labelling it ready for real payroll. |
| Documents/transport | Applicable locale/currency/telephone presentation and starter layouts; company routes/fares/vehicles/staff/printers are configured during owner onboarding. |

Selecting another country must not silently load Cameroon tax data under its name. Only complete published packs are selectable for automatic setup; additional countries can be added through the General Administrator's country-pack management. Reapplying/changing a pack cannot overwrite modified company decisions or recalculate posted historical records. Sensitive currency/country changes after transactions require controlled migration and effective-dated configuration.

The nine-digit national number and `+237` country code are supported by the ART communication published by ITU. The 2024 ART national-plan publication is also identified below; it should be checked during implementation. No current tax/payroll rate is asserted merely because a legacy seed contains it.

## Database, file and export boundaries

- Database connection configuration/credentials are server-controlled and never selected by arbitrary request parameters. Company database roles have access only to their own database.
- Uploads, generated documents, imports, backups and audit attachments use a private company storage root/bucket prefix, including paths that currently omit company IDs. File downloads still enforce local user/object scope. There is no public cross-tenant media-root shortcut.
- Workers/schedulers enumerate the directory explicitly and execute jobs within one company's context/transaction. Queue IDs, cache keys, logs and correlation IDs retain tenant attribution. Credentials are never included in diagnostics.
- A General Administrator (and an owner when explicitly allowed by policy) selects **Export company** and receives a durable job/status and an authorized download.
- Export contains a native complete company database dump/snapshot, its files, schema/application/country-pack versions and checksum manifest. It does not require filtering hundreds of shared tables by company.
- PostgreSQL exports use a consistent native snapshot/dump; SQLite development exports use the backup API rather than copying a live file. Files and database evidence are reconciled under a consistent capture policy.
- Company-specific decryption/recovery material is handled through a protected per-company recovery process; platform-wide signing/database credentials and other companies' keys are never bundled. A database dump alone is not claimed to include file bytes or external service credentials automatically.
- Verify each package by restoring into a clean isolated destination, comparing IDs, posted originals, audit, stock, payroll, balances and file bytes, and proving that it contains exactly one company. Existing portability inspection remains distinct from this full-company backup/export.

## Existing-company migration

Do not delete or automatically repartition the current database in place.

1. Inventory every company and model/FK/M2M/file ownership path; flag unknown or shared operational data explicitly. Record owners, modules, IDs, queues and independent balances.
2. Take a verified native source database/media/key backup. Prepare separate destination databases and a dry-run migration report for each company.
3. Copy only the selected company's records and necessary reference/catalogue rows, preserving UUIDs, posted evidence, audit, user ownership and file bytes. Handle actual global catalogues and legacy unscoped records through explicit rules; never guess ownership.
4. Reconcile source/destination record/file digests, trial balance, cash, stock, payroll snapshots and unsynced work. Test independent login and same-username separation.
5. During an approved company cutover window, stop or capture writes, perform final reconciliation and activate its prefixed URL. Retain the source/rollback path; prevent split-brain writes.
6. No production/shared-demo cutover happens until the migration report is concrete and approved. New isolated tenant databases can be built and tested without disturbing current company data.

Company creation spans a control database and tenant database, so it is a staged recoverable workflow, not an imaginary cross-database atomic transaction.

## Acceptance gates

- Create Amour Mezam and MOGHAMO from General Administrator UI; both become usable at their own prefixes without server code edits.
- Prove databases are physically distinct and contain exactly one operational company each. Removing a company filter in an intentionally isolated regression must still never reveal another company's database records.
- Independent company cookies/MFA/users, including duplicate usernames/emails; normal role/branch restrictions; sole-owner handover and revocation; no platform privilege escalation.
- Concurrent A/B reads, writes, failed transactions, callbacks, exports and worker jobs never share a database/cache/file/actor context. Required rollback protects the actual company database, not just the control connection.
- Cameroon selection populates the displayed configuration and phone rules across forms/imports/contacts/tickets/HR; all enabled modules receive their intended country/reference setup without demo data.
- Every navigation, notification, AJAX/session action, document, reset/invitation and sync route retains its company prefix; no root-route/media fallback.
- Complete a real role-separated workflow in all five modules for both companies; reconcile money/stock/payroll/accounting, including corrections, provider state and retries.
- Export A directly; restore and verify A including files/history while B continues normally. General Administrator/company owner authorization and audit are verified.
- Provisioning interruption/retry, suspended/unavailable/migrating company, slug conflicts, backup failure and recovery have explicit safe outcomes.
- Extend the QA handoff with SaaS/onboarding/country/database/export cases and run current full regressions plus genuine multi-database/PostgreSQL tests. Existing 706 historical passes do not certify this new architecture.

## Agency-local operation — clarified requirement

The user explicitly requires installable local agency instances that continue offline and synchronize to the correct online company database when internet returns. This is part of the SaaS scope, not an optional browser cache. See the [agency installation and synchronization proposal](2026-12-21-agency-offline-installation-design.md) for the recommended one-server-per-agency topology, Company Administrator pairing, scoped bootstrap, local authority, offline limits, installer delivery and export-completeness rules.

## Delivery sequence after design approval

1. Tenant directory and explicit request/task/database/transaction context, with concurrency/isolation tests.
2. Company URL routing plus isolated sessions/authentication/media/caches and prefixed client navigation.
3. General Administrator console, recoverable database provisioning and sole-company-owner invitation/handover.
4. Versioned selectable Cameroon pack and consistent configurable phone validation/reference seeding.
5. Full-company native export/restore verification and migration dry-run tooling.
6. Whole-platform role journeys, independent review, SaaS QA additions, operating guide and separate tested preview; commit/push substantial checkpoints throughout.

## Source references

- Current project: `erp/config/settings/base.py`, `erp/config/urls.py`, `erp/apps/core/middleware.py`, `erp/apps/core/context.py`, `erp/apps/plateforme/services/institutions.py`, `erp/apps/iam/models.py`, `erp/apps/hr/seeds.py`.
- [Django 6.0 multiple databases](https://docs.djangoproject.com/en/6.0/topics/db/multi-db/): routers, connection ownership, migration scope and cross-database relation limits.
- [Django 6.0 transactions](https://docs.djangoproject.com/en/6.0/topics/db/transactions/): database-specific atomic/on-commit behaviour.
- [ITU publication of ART's Cameroon numbering plan](https://www.itu.int/dms_pub/itu-t/oth/02/02/T02020000240001PDFE.pdf): `+237` and nine-digit regular national numbers; excludes using historic carrier allocation as a permanently exhaustive validator.
- [ART national numbering-plan publication](https://www.art.cm/fr/content/plan-national-de-num%C3%A9rotation-0), published 27 May 2024: current authoritative national-plan source to verify during implementation.

## Open decision

General Administrator business-data access policy: explicit audited support entry (proposed) versus unrestricted entry (user choice pending). All other implementation choices above are proposals for review, not claims that these changes already exist.
