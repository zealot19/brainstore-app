# App improvements implementation plan

> Execute the user's “Go on” authorization directly. Use test-driven-development and independent parallel work with disjoint file ownership. Preserve all existing changes and live records; no staging, commits, pushes or live migrations.

**Goal:** Deliver working improvements in all six roadmap areas: financial reliability, usability, traceability, operational recovery, business visibility and maintainability.

**Architecture:** Extend the existing Django services and server-rendered screens. Use database transactions/constraints and durable database jobs rather than introducing a frontend rewrite or an external queue dependency.

**Spec:** The six-priority roadmap accepted by the user in this conversation; existing audit ledger and module build references remain binding for current financial policy.

## Constraints and decisions

- Work in place, preserve uncommitted work, and never alter the live database or send real mail/SMS while verifying.
- Keep French source labels and English locale support. Respect company/branch permissions on all new pages and actions.
- Reproduce integrity defects before fixing. Add behavior tests for new workflows, including tenant isolation and replay/failure paths.
- PostgreSQL testing uses a disposable cluster and explicit test settings, never existing databases.
- A dedicated local Git repository and CI configuration may be prepared; do not stage, commit or publish.
- Integrate all work, run the full suite once changes settle, then run migration/system checks and an independent review.

## Tasks

- [x] Financial reliability: serialize shared treasury/stock mutations, reject stale closing/refund actions, and prevent repeated submissions at money-creation boundaries. Verify PostgreSQL contention with real independent connections.
- [x] Business visibility and traceability: accessible aged receivables/payables with explicit as-of dates; invoice-to-payment/treasury/accounting links; bank statement import and explicit matching/reopening without posting money or inventing accounting policy.
- [x] Operational recovery: durable background jobs with explicit handlers, claim/retry/backoff/failure history and permission-protected visibility; provide scheduling and backup-restoration verification guidance.
- [x] Usability: consistent form/error/disabled states, responsive financial screens, French/English labels and keyboard/accessibility behavior. Verify browser rendering where tooling permits.
- [x] Maintainability: dedicated repository ignore rules, reproducible SQLite/PostgreSQL test settings, CI migration/system/test checks and concise operational documentation.
- [x] Integration: verify migrations, locale additions, permissions and cross-feature behavior; run all tests and record concrete results/limitations.

## Ownership

- Root: treasury/ticketing/accounting financial services, Business payments/stock service safeguards, core idempotency helper if needed, PostgreSQL/test/CI configuration and integration ledger.
- Business worker: Business reports/views/URLs/models/templates and reconciliation-specific services/migration/tests. Do not edit Business payments.py, stock.py, documents.py, common UI or locale catalog.
- Operations worker: platform job model/services/commands/screens/URLs/templates/migration/tests and operational documentation. Do not edit treasury/SMS/mail service internals or common UI/catalog.
- Interface worker: common UI JavaScript/CSS/templates, translation catalog, focused UI tests and browser checks. Do not edit financial service internals or other workers' templates/models.

Workers record their red/green commands and changed files and return any required integration points or catalog strings. No worker runs the full suite independently; root runs it once integrated.

## Verification results

Full SQLite suite: 352 passed, four PostgreSQL-only skips. Full PostgreSQL suite: 356 passed. After those runs, two additional regressions reproduced backup filename collisions; the fix passed the affected platform suite on SQLite (23 passed, one PostgreSQL-only skip) and PostgreSQL (24 passed), including actual encrypted restore. Focused PostgreSQL integrity/queue run: 19 passed. Lock-order/payment-key regression run: seven passed, including real opposing-year edits and a foreign-key contention case. Node UI tests: 12 passed. Locale/UI focused run: 54 passed. System and migration drift checks pass. Independent review findings were reproduced and fixed. See `docs/app-improvements.md` for evidence, rollout requirements and verification limits. No live database migrations or workers were started.
