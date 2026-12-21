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

## Cameroon configuration checkpoint

The versioned Cameroon pack supplies XAF, Africa/Douala, French by default,
English availability, +237 and nine national digits. Company phone settings are
editable in regional settings. Applying the same pack preserves overrides and
existing payroll rule versions. Existing records are not rewritten on adoption.
New company country-mode HR seeds omit driver rotation and a mutual scheme;
those remain deliberate company choices. Payroll reference values require review
and the HR settings page displays that requirement.

Shared contact rules cover common forms (including HR phone1/phone2), import
preview/execution, customer/ticket entry and baggage/parcel registration. Invalid
new numbers return field errors; unchanged historical numbers survive unrelated
edits. International contacts accept their explicit international prefix.
Older company-settings submissions preserve omitted new phone settings.

30 country/core configuration checks pass. The broader country, core, HR,
import, ticket and courier selection passed 146 checks before the final HTTP
error-handling additions; a fresh complete suite is running for this checkpoint.
The migration-enabled country setup check passed and Django reports no drift.

## Remaining delivery

General Administrator country-selection/provisioning interface; General Administrator and
company-owner handover; private files; export/migration tooling; agency pairing
and initial bootstrap; automatic synchronization and offline authority; runtime
services; actual Windows installer build and acceptance; end-user/QA procedures.

No existing demonstration/company database has been migrated or replaced. No
Windows installer has been built by this checkpoint.
