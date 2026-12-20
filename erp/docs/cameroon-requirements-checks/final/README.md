# Final verification

20 December 2026. Runtime checkpoint `13946d8`; documentation checkpoint `f1a38c7`.

**Complete suite:706 passed,4 skipped,0 failures,0 errors (710 cases), exit0,26 minutes14 seconds.** [JUnit evidence](pytest.xml). Command, from `erp/`:

```sh
.venv/bin/pytest --no-migrations -q --tb=short \
  --junitxml=/private/tmp/cameroon-final-suite.xml
```

The suite ran with permission for the printer-helper's loopback socket tests. A previous pre-review run was intentionally interrupted and is not counted as passed. This final run followed the review fixes. Separate focused verification:49 sync cases passed with0 skips ([JUnit](sync-review.xml));42 translation cases passed; Task7 business/dataio/sync completion passed128 with1 PostgreSQL skip;16 POS/portability/business-screen cases passed;2 new checkout/portability cases passed with historical migrations enabled. Django system checks passed and `makemigrations --check --dry-run` found no changes.

## Four explicitly untested PostgreSQL concurrency cases

The default test database is SQLite. These skips require an actual PostgreSQL server and independent connections:

- Opposite fiscal-year edits and deadlock avoidance.
- Receipt locks not blocking unrelated company records.
- Competing background workers claiming one job.
- Competing treasury payments not overdrawing an account.

Do not represent these as passing PostgreSQL concurrency evidence.

## Independent review

One fresh read-only reviewer examined the complete runtime change. Two Important replication findings were reproduced through HTTP, fixed and covered by the full suite: existing provider money cannot be relabelled/rewritten/deleted upstream; historical snapshots cannot escape their original branch/FK scope merely because the current row moved. See [review and response](../final-review.md). No Critical or deferred Minor findings were raised. No merge or production deployment was performed.

## Browser and documentation evidence

The isolated QA browser recovered a saved cart/payment amount after reload, completed INV-010, reopened its original ticket and locked completed checkout; stock review retained and explicitly rejected a synthetic attempt. MFA, accounting correction and future-rule browser evidence are linked from their feature guides. Browser download/upload automation timed out; portability ZIP roundtrip/attachment checks passed through services and actual Django HTTP views, not a claimed browser file-transfer pass.

The refreshed model reference validates236 model indexes,3427 field pages and27487 local links with0 errors. Its3700-member ZIP matches every source member; the delivery JSON records its checksum. No application records were read for schema extraction.

## Network preview and acceptance limits

Updated isolated QA copy: **http://192.168.1.130:8785/**. HTTP200 login verified from this host; an actual second-PC connection remains for the owner to test. Existing demo credentials apply; the agent-owned QA factor was reset through the audited console so the owner can enroll their own authenticator. The old shared8784 demo was left running. No shared-demo financial records were migrated.

The LAN preview is a development server with fictional test data. Actual merchant approval/keys and Orange integration, operational destination migration, physical hardware/printing/power trials, eight-hour WAN/fifty-sale reconnect timing, weak-network/twice-peak performance, native encrypted off-host recovery/PITR/RPO/RTO, legal/privacy/accounting sign-off, support/training and three-year XAF cost remain outstanding. [Current20-requirement matrix](../../cameroon-remediation-status-2026-12-20.md) · [Acceptance runbook and tools](../../cameroon-acceptance-runbook.md) · [Implementation decisions](../implementation-decisions.md).
