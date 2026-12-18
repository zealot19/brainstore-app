# Requirements assessment verification

Date: 18 December 2026. Application revision: `f22fd00`.

## Scope

Read all twenty NFR criteria and T01–T18 from the supplied local requirements file. Compared source code, configuration, deployment/operations notes and existing test coverage. Ran the relevant regression tests in an isolated in-memory SQLite database using temporary media/backups. No application fix or production mutation was performed.

The assessment is [here](../cameroon-requirements-assessment-2026-12-18.md).

## Regression command

From `erp/`:

```sh
.venv/bin/pytest apps/sync/tests apps/iam/tests/test_security.py apps/plateforme/tests/test_backup_archives.py apps/plateforme/tests/test_background_jobs.py apps/plateforme/tests/test_platform.py apps/audit/tests apps/accounting/tests apps/business/tests/test_request_idempotency.py apps/business/tests/test_payment_replays.py apps/business/tests/test_stock_boundaries.py apps/business/tests/test_visibility_hardening.py apps/payroll/tests/test_payment_replays.py apps/ui/tests/test_i18n.py --no-migrations -q
```

Result: **128 passed, 3 skipped, no failures**. The skipped tests require PostgreSQL. See `results.json` for the captured result. Historical migrations were skipped for this regression run. This checks the current model schema and application behaviors, not production migration safety or PostgreSQL locking/concurrency.

## Diagnostic gap probes

```sh
.venv/bin/pytest -c pytest.ini docs/cameroon-requirements-checks/probes.py --no-migrations -q
```

The two probes **assert the observed insecure behavior** to make the findings reproducible:

- An authenticated shared peer snapshot includes both fictitious companies.
- A shared peer can alter master-owned branch configuration through push.

They do not mark these behaviors acceptable and must not be counted as security acceptance passes. They use a dummy credential only, fictitious companies and an isolated test database. A future fix should change the expected outcomes to denial/scoped results.

## Evidence boundaries

No actual eight-hour disconnect, abrupt hardware power cut, bandwidth-shaped 100-search trial, live provider callback/status query, 2 GB Android/physical printer trial, production disaster recovery, multi-node final-stock race, production load test, ten-person usability study, ten-year archive retrieval, privacy authorization review or support-SLA drill was performed.

The checks therefore establish particular working components and reproduce two gaps. They do not fully pass the requirements document's compound acceptance scenarios.
