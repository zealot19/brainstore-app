# SaaS and agency installation implementation status

Updated: 21 December 2026. Feature branch: `codex/saas-agency-installer-20261221`.

## Database foundation checkpoint

Implemented an explicit company database context, ORM router, transaction and
connection helpers, task-local audit identity, and central tenant directory.
Existing services now select the transaction connection through the same scope
as their ORM queries. The directory uses scalar company/owner UUID references.

`SAAS_ENABLED` defaults to false. Existing standalone installations continue to
use their default database. Enabling SaaS requires the subsequent provisioning,
request routing and storage checkpoints; this foundation alone is not a SaaS
deployment and must not be enabled on an existing production instance.

Focused checks cover separate database commits/rollbacks, existing numbering,
commit callbacks, concurrent async identity, rejected foreign model instances,
missing company contexts and control/operational separation. At this checkpoint
28 focused checks pass and Django reports no migration drift. The full legacy
compatibility suite is running; its result will be recorded in the next update.
An independent migration-enabled check is also running.

The pre-change baseline was 706 passed and four PostgreSQL-only checks skipped
(710 total). This is not evidence of PostgreSQL contention or Windows behavior.

## Remaining delivery

Company URL/session isolation; country onboarding; General Administrator and
company-owner handover; private files; export/migration tooling; agency pairing
and initial bootstrap; automatic synchronization and offline authority; runtime
services; actual Windows installer build and acceptance; end-user/QA procedures.

No existing demonstration/company database has been migrated or replaced. No
Windows installer has been built by this checkpoint.
