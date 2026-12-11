# Reference adoption implementation plan

> **For agentic workers:** Use superpowers:executing-plans; independent subsystem tasks use superpowers:dispatching-parallel-agents. Track actual evidence here and in the progress ledger.

**Goal:** Resolve every item in Project report.md by selecting the stronger existing behavior, implementing missing reference capabilities, and prioritizing per-workstation printing and the approved single-form entry layouts.

**Architecture:** Extend the existing Django ERP and its company/agency-scoped services. Adopt the reference's interaction and local print protocol while retaining atomic payments, authorization, seat concurrency controls, auditing, and signed module licensing. Do not replace the application with the Angular reference.

**Tech stack:** Django, Python, existing browser JavaScript/CSS, SQLite/PostgreSQL, openpyxl; local Python print helper with Chrome/Edge PDF rendering and Windows SumatraPDF or CUPS.

**Spec:** ../../../../Project report.md; ../specs/2026-12-10-transport-single-forms-design.md; user's 11 December instruction delegates approach selection and implementation.

## Global constraints

- Inspect reference implementation at /Users/zealot/Desktop/brainstore/new_erp/ERP-master read-only.
- Preserve existing records and financial invariants; additive migrations, compatibility defaults, no production-data cleanup.
- No reference credentials in code or reports; no real print job or external funds/SMS without specific authorization.
- Existing global/agency authorization applies to every new endpoint and foreign-key choice.
- Keep browser fallback for printing; server success must never mean a payment is retried after a printing failure.
- Work in the supplied workspace; the nested erp repository has an unborn main while the parent repository tracks its source. Do not commit the user's entire untracked nested tree or silently omit it from a new worktree.
- Root owns shared config/urls.py, ui/registry.py, manifest integration and report ledger. Agents supply integration requirements and avoid those shared files.

## Review focus

- Duplicate printing after ambiguous network failure: job identifiers and explicit fallback/reprint behavior.
- Cross-company and cross-agency record selection: scoped choices and lookups.
- Existing money totals, retention, refunds, and counting snapshots after configurable rules change.
- Effective dates, zero values, partial quantities and concurrent handovers.
- Form state preservation when dependent route/trip/seat choices change.

## Task 1: Workstation printing and document controls (root)

Files: apps/documents/{printing.py,views.py,urls.py,models.py,forms.py,migrations,tests}; apps/ui/static/ui/{printing.js,app.css}; tools/print-helper; document templates and existing print action consumers.

Interfaces: browser GET /printers and POST /print {job_id,printer,html}; canonical authorized document rendering returns printable HTML and document code. Browser preferences map document codes to printer names locally, scoped by company. Print failures do not replay transactions.

- [x] Write and run failing tests for authorized document resolution, paper settings, local-agent origin/input handling, and idempotent print jobs.
- [x] Implement workstation configuration, bounded agent calls, local helper, download/setup documentation, and browser fallback.
- [x] Connect ticket, baggage, parcel, manifest, treasury and report print actions to the shared router.
- [x] Add form-based ticket and shared document appearance/signature/paper settings, keeping advanced templates.
- [x] Run document/helper tests and verify UI in browser at desktop/mobile widths.

## Task 2: Fleet configuration (fleet agent)

Files: apps/fleet only; integration notes for root. Covers F01–F15, T09.

Interfaces: retain legacy Vehicle.brand/kind/fuel and document/crew role compatibility; introduce company-scoped catalogs and richer fields, resolve driver status through configurable crew type without breaking existing departure guards. Expose CRUD editors, not model-only fields.

- [x] Inspect reference fleet models/forms/services and choose stronger existing rules.
- [x] Write meaningful failing tests for company scoping, catalogs, richer vehicle validation, driver classification and document expiry.
- [x] Implement catalogs, parking, intervention types/records, vehicle specifications/values/revenue shares, crew agency/type, and configurable documents/warning horizon with migrations.
- [x] Run focused tests and report public interfaces, root wiring, and unresolved items.

## Task 3: Transport configuration and rules (configuration agent)

Files: apps/transport, apps/trips and ticketing loyalty services/models only; do not modify ticketing sale views/templates or shared registry/urls/manifest. Covers T01–T08,T10–T11 and applicable F13 revenue rule integration.

Interfaces: retain existing schedule/fare/loyalty defaults; new catalogs and effective-dated rules must be consumed by generation/sale services. Coordinate parcel-type fields with courier owner before naming them.

- [x] Inspect reference time slots, voyage types, loyalty, fares, consignment types and settings implementation.
- [x] Write/run failing tests for date boundaries, rule selection, limits, currency and automatic transition behavior.
- [x] Implement named time bands, dated plans, voyage types, dated loyalty rules, fare currency/date editor, bilingual parcel type limits, ticket expiry and transition-delay settings with migration compatibility.
- [x] Run focused tests and report interfaces and root wiring.

## Task 4: Treasury, delivery and reports (treasury agent)

Files: apps/treasury, apps/stats, apps/courier models/services/views/templates except registration form/templates/screens. Covers C01–C12,T12–T13,A01–A04. Do not edit shared registry/urls/manifest.

Interfaces: cash counting uses configured denomination/value snapshots; refunds retain current default policies when no override exists. Partial handover locks parcel and records individual handovers/payments without double collection. Root owns courier entry forms.

- [x] Inspect reference scheduling, denominations, payment methods, refund policies, pickup/livraison and report generation source.
- [x] Write/run failing tests for session overlaps, refund bounds, immutable counting, partial delivery reconciliation and authorized exports.
- [x] Implement scheduling/titles, catalogs/payment policies, register journal/negative-balance controls, unified refund lookup, delivery queue, partial handovers, report launcher/XLSX/PDF printable output, agency/month production and annual charts.
- [x] Run focused tests, communicate interfaces affecting root or configuration agent, and list root wiring.

## Task 5: Single-form ticket, baggage and parcel entry (root)

Files: apps/ticketing/views.py,templates/ticketing/sale.html; apps/courier/screens.py and registration template; shared CSS/UI handling only where needed.

Interfaces: existing sell/register services remain authoritative. One complete form per transaction; all parcel sections visible; searchable trip/passenger/seat selection; preserve entered client state across dependent selection changes. Submit once, then print via Task 1.

- [x] Verify registration service validation and existing tests before UI changes.
- [x] Implement approved full-page ticket form and centered single-form baggage/parcel modals with weight and payment sections.
- [x] Exercise dependent choices, missing session, validation recovery, duplicate submit, reservations and successful synthetic transaction printing without hardware output.

## Task 6: Administration choices and integration (root)

Files: core/plateforme administration models/forms/views/templates, global routes/navigation/manifests, Project report.md.

- [x] Compare A05–A07 with existing company scoping and signed licensing. Implement missing institution metadata and an actual authorized institution/package management path; preserve signed licenses as the access authority.
- [x] Treat subscriptions/domains/feature flags as unverified reference candidates until source inspection establishes working behavior; record a reasoned choice for each.
- [x] Integrate every agent's routes, screens and privileges; update manifest/catalog provisioning for existing installations.
- [x] Record each report ID's keep/adopt/combine decision, changed files and evidence, without marking unfinished work complete.

## Task 7: Verification and review (root)

- [x] Run migration drift checks, Django system checks, focused regression tests and complete pytest suite; identify baseline failures separately.
- [x] Run standalone helper and browser JavaScript tests, desktop/mobile workflows, and inspect screenshots.
- [x] Obtain fresh code review, fix material findings, rerun relevant checks and update the ledger.
- [x] Report implemented outcomes, exact test results, and genuine hardware/platform limitations.

Completion evidence: [verification report](../../reference-adoption-checks/README.md), [per-ID decisions](../../reference-adoption-checks/decisions.md), and [progress ledger](2026-12-11-reference-adoption-progress.md). Physical-printer and PostgreSQL contention limitations are explicitly retained; checked tasks indicate implementation/available verification, not hardware certification.
