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
28 focused foundation checks pass and Django reports no migration drift.
The complete compatibility run collected 731 cases: 727 passed and four
PostgreSQL-only checks skipped. The migration-enabled directory check passed.

The pre-change baseline was 706 passed and four PostgreSQL-only checks skipped
(710 total). This is not evidence of PostgreSQL contention or Windows behavior.

## Company URL and session checkpoint

Company resolution now precedes sessions/authentication. Ready directory entries
must point to a configured, matching physical database. Unknown, suspended and
misconfigured companies cannot fall back to the control database. Cookies and
shared caches use company-specific namespaces; browser cookies have the company
path. Navigation, reset links, MFA return destinations, lock/unlock, notifications
and legacy action redirects retain the company URL. Streaming iteration restores
the selected scope for each chunk and resets it before returning to the caller.
The control URL configuration contains authentication and platform routes only.

44 focused tenancy checks pass, including actual login/logout into two company
databases using the same username and cross-company CSRF rejection. A fresh
150-case IAM/UI compatibility run passes, along with 30 JavaScript checks.
Company provisioning and the platform administration interface are still pending.
This checkpoint does not enable SaaS on the existing demo.

## Remaining delivery

Country onboarding; General Administrator and
company-owner handover; private files; export/migration tooling; agency pairing
and initial bootstrap; automatic synchronization and offline authority; runtime
services; actual Windows installer build and acceptance; end-user/QA procedures.

No existing demonstration/company database has been migrated or replaced. No
Windows installer has been built by this checkpoint.
