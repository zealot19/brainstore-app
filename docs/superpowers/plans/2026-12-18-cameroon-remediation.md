# Cameroon Readiness Remediation Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Close the confirmed implementation gaps in the Cameroon requirements assessment and supply reproducible acceptance tools for operational criteria.

**Architecture:** Keep the Django service/template architecture. Introduce explicit security boundaries at replication and privileged sessions, immutable posted accounting corrections, effective-dated rules and durable recovery/payment state. Fail closed where credentials or deployment guarantees are absent.

**Tech Stack:** Django 6, SQLite/PostgreSQL, Python cryptography, existing vanilla JavaScript and FR/EN catalog.

**Spec:** `docs/superpowers/specs/2026-12-18-cameroon-requirements.md` (unchanged snapshot of the user-owned local requirements file); technical findings in `erp/docs/cameroon-requirements-assessment-2026-12-18.md`.

## Global Constraints

- Each confirmed payment has one financial effect; provider timeout is not payment failure.
- Preserve original validated accounting entries and linked corrections.
- Company/branch restrictions apply to replicas and exports as well as UI screens.
- Central recovery targets: RTO four hours, RPO fifteen minutes; do not certify infrastructure by a unit test.
- FR/EN, XAF, powered branch continuity, stable UUIDs and no destructive live-data migration.
- User authorizes fixes and commit/push at considerable checkpoints. Proceed inline; preserve unrelated local work.

## Review Focus

- Revoked/unknown peers, forged tenant/FK/media/origin fields and tombstones must not escape a replica's scope (Task 1).
- Role escalation, password-reset flow, expired challenge, OTP replay and lost authenticator must not bypass MFA (Task 2).
- Existing validated records, import batches and repeat corrections must retain original evidence (Task 3).
- Restores must preserve audit history/unsent work; a timer is not proof of RPO (Task 4).
- Replayed callbacks, timeouts, future rates and repeated imports must not repost money or alter history (Tasks 5–7).

---

### Task 1: Per-peer replication security

**Files:** `apps/sync/models.py`, new `security.py`, `views.py`, `services.py`, `snapshot.py`, migrations, provisioning command, tests and deployment guide (all under `erp/`).
**Interfaces:** `authenticate_peer(request) -> SyncPeer|None`; `authorize_entry(peer,entry,writing=False)`; `scoped_snapshot(peer)`. Token identifies one company, branch and node; explicit readable/writable entity lists; master-owned models never writable. Revocation/expiry are server-side.
- [ ] Write and run failing tenant, branch, FK, master-authority, revoked-token, M2M/tombstone and cursor tests; include former diagnostic repros with denial expectations.
- [ ] Add hashed peer credentials, explicit scope policy, bounded requests and provisioning/revocation. Remove shared-token fallback from HTTP endpoints. Validate existing and proposed rows, including related ownership, before writes/media.
- [ ] Scope snapshot/pull/jobs/presence; preserve cursor progress across filtered records and safe retry behavior. Bound outbound push by company/direction.
- [ ] Run sync/security tests, migration checks, document credential cutover; commit and push.

### Task 2: Privileged MFA

**Files:** new `erp/apps/iam/mfa.py`, MFA model/migration, views/URLs/templates, authentication/session middleware, locale and tests.
**Interfaces:** privilege-aware `requires_mfa(user)` and session assurance enforced after password authentication; encrypted authenticator secret, hashed single-use recovery codes; offline TOTP.
- [ ] Write failing enrolment, challenge, replay, lockout, recovery-code and role-elevation/session tests.
- [ ] Implement authenticator enrolment with verification, expiring password-verified challenge, replay-safe TOTP and recovery flow; enforce privileged access; do not treat password reset as MFA recovery.
- [ ] Verify FR/EN forms and session/logout/lock/password flows; commit and push.

### Task 3: Immutable validated accounting

**Files:** `erp/apps/accounting/{models,services,forms,screens}.py`, tests and locale; audit services as needed.
**Interfaces:** posted-entry correction creates a linked reversal/replacement; existing validated entry never reopens for editing.
- [ ] Write failing validated-edit/invalidation/import-batch/repeated-correction tests.
- [ ] Replace mutable posted-entry paths with explicit linked corrections, retained reasons and audit evidence; keep draft edits and closing-system workflows controlled.
- [ ] Run accounting/closing/payment regressions; commit and push.

### Task 4: Recovery, audit and monitoring

**Files:** backup/audit services, schedule choices, tests, operational commands and deployment configuration/docs.
**Interfaces:** fifteen-minute scheduling option; checked recovery manifests; complete audit preservation; readiness/health diagnostics that expose missing encryption/PITR/off-host configuration without claiming certification.
- [ ] Write failing backup cadence/audit retention/restore safety/monitoring tests.
- [ ] Implement cadence, audit-inclusive recovery/export and deployment checks; provide concrete encrypted storage/PITR/off-host restore instructions and timed drill tooling.
- [ ] Verify isolated restore and monitoring; document physical infrastructure checks still required; commit and push.

### Task 5: Provider-backed Mobile Money lifecycle

**Files:** dedicated payment provider/service models, adapters, configuration/forms, callbacks/status jobs, tests and docs.
**Interfaces:** stable payment intent/reference; pending/succeeded/failed/reversed state; provider verification controls final posting; all posting/reversal transitions idempotent.
- [ ] Write failing timeout, duplicate notification, status verification and reversal tests against simulated provider boundaries.
- [ ] Implement selected provider adapter(s) using verified current official API contracts, protected credentials and reconciliation; never mark mock provider results as real confirmation.
- [ ] Test lifecycle/UI; mark live credentials/provider certification as deployment prerequisites; commit and push.

### Task 6: Effective-dated rule configuration

**Files:** HR/payroll rule models/services/forms/engine, migrations, tests, FR/EN docs.
**Interfaces:** company-scoped non-overlapping future-dated versions selected by payroll period; preserved historical snapshots.
- [ ] Write failing future-effective, overlap, cross-company and historical recalculation tests.
- [ ] Implement scheduling through authorized forms without changing historical calculations; verify payroll regressions; commit and push.

### Task 7: Portability, branch resilience and usability

**Files:** data export/import services, branch-scoped bundles, receipt/sale recovery status and draft UI; acceptance commands/tests/docs.
**Interfaces:** documented bundle with stable IDs, attachments and audit links; import replay-safe; interrupted sale lookup and branch queue/freshness visible.
- [ ] Write failing export authorization, double-import, attachment link, draft/retry and stock conflict tests.
- [ ] Implement bounded/safe bundles and recovery/status UI; preserve both conflicting stock attempts and require review rather than silently acknowledging an ignored write.
- [ ] Verify business/sync suites and browser; commit and push.

### Task 8: Acceptance evidence and whole-change review

**Files:** acceptance benchmark/drill scripts, deployment/readiness docs and updated requirements matrix.
**Interfaces:** measured results distinguish automated component checks from provider/hardware/human/production trials.
- [ ] Supply repeatable weak-network/peak-load/branch drill scripts and evidence templates; document local support/cost/privacy sign-offs.
- [ ] Run appropriate complete regressions and independent whole-change review, resolve serious findings, commit/push evidence and report exact remaining operational blockers.
