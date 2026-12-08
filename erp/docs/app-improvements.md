# App improvements — 2026-12-02

This implements the six-priority improvement roadmap authorized in the conversation.
The existing Django/server-rendered architecture is preserved.

## Delivered behavior

- Financial services reload persisted state before reversing/validating treasury
  operations or closing accounting years. Stock withdrawals reject non-positive
  quantities and lots outside the selected item. Stock entry/exit services own
  their transactions, so PostgreSQL row locking also works outside a request.
- Treasury balance writers lock accounts, and transfers acquire their accounts in
  UUID order. Accounting edits acquire both source and target years in consistent
  UUID order, then the entry. Closed-year checks use refreshed state. A PostgreSQL
  opposing-year edit regression reproduced a deadlock before the fix.
- Business settlement forms carry a request key retained after uncertain network
  outcomes. Repeating the same successful request returns the retained receipt
  without reposting money. Reusing a key with different details is rejected.
  Keys and request fingerprints have a database uniqueness constraint and are
  scoped to company and actor. This server protection applies to Business
  settlements; common UI submission guards also cover other forms/actions.
- Daily UI work includes pending-state restoration, native validation, actionable
  fetch errors, stale calculation-response protection, keyboard modal focus and
  responsive financial layouts. French source labels and English translations
  cover the new workflows.
- Aged receivables/payables use an explicit as-of date, due-date buckets and dated
  retained settlements, with tenant, branch and partner-manager restrictions.
  CSV exports neutralize stored spreadsheet-formula prefixes.
- Bank CSV evidence can be previewed/imported and explicitly matched to equal-value
  retained bank movements. Matching is reversible and audited. It never creates
  a ledger or treasury posting. Document detail links resolve permitted receipts,
  treasury movements and imported accounting entries.
- Backups use a durable database queue with claim tokens, leases, bounded retry,
  safe failure codes and company-scoped status/retry pages. Scheduling and worker
  commands are provided. A real disposable encrypted backup/restore roundtrip is
  covered by tests. Generated and imported archives have unique filenames, so
  backups created within the same second cannot overwrite each other.
  Operational guidance is in `operations.md`.
- The app has its own local Git repository in `erp/`, ignore rules for secrets,
  local databases, media, virtual environments and test artifacts, and a CI workflow
  for SQLite/PostgreSQL, migration checks and JavaScript behavioral tests. No
  staging, commit, remote connection or publication was performed.

## Deployment requirements

Review/apply the new migrations through the normal deployment process:

- `business.0004_bank_reconciliation`
- `business.0005_settlement_request_idempotency`
- `plateforme.0002_backgroundjob`

Start a supervised background worker and schedule `schedule_due_backups`; otherwise
backup requests remain visibly queued. No live migrations or live worker startup
were performed during this work.

## Verification commands

```sh
.venv/bin/python manage.py check --settings=config.settings.test
.venv/bin/python manage.py makemigrations --check --dry-run --settings=config.settings.test
.venv/bin/python -m pytest
node --test apps/ui/tests/client_ui.test.cjs
node --check apps/ui/static/ui/ui.js
```

PostgreSQL uses only explicit isolated test settings; the default local test port
is **55439**, not the normal PostgreSQL port. Install the optional driver with
`pip install -r requirements-postgres.txt`. Set these when your disposable server
uses other values:

```sh
BRAINSTORE_TEST_PG_HOST=127.0.0.1
BRAINSTORE_TEST_PG_PORT=55439
BRAINSTORE_TEST_PG_USER=your_test_role
BRAINSTORE_TEST_PG_PASSWORD=your_test_password
BRAINSTORE_TEST_PG_DATABASE=brainstore_test
BRAINSTORE_TEST_PG_TEST_DATABASE=test_brainstore_test
```

Export the settings for your shell, then run
`.venv/bin/python -m pytest --ds=config.settings.test_postgres`.
The role needs permission to create/drop its **test** database. Never supply
production credentials. CI uses a disposable PostgreSQL service on port 5432
and explicitly sets the corresponding test variables.

## Limits

- Historical aging cannot reconstruct cancellation or later allocation timing
  that the existing schema never retained; it uses settlement business dates and
  retained current cancellation/deletion states.
- Bank matching is explicit one-to-one evidence matching, without automatic
  posting, partial/split matches or imported bank-fee accounting.
- Queue delivery is at least once. Filesystem backup side effects are not fenced
  by database leases. SMS, mail and imports were not added as automatic retry
  handlers because their replay semantics need separate protection.
- Authenticated Chrome workflows and screenshots were subsequently checked on
  an isolated SQLite instance at widths 390, 768 and 1440. See the
  [browser verification report](browser-checks/README.md) for actions, fixes,
  evidence and automation limits.
- A hosted CI run, production recovery drill and external provider delivery were
  not performed. These are implementation/configuration artifacts, not claims of
  production deployment or regulatory approval.

## Integrated verification

- SQLite full suite: **352 passed, 4 skipped** in 949.05 seconds. The four skips
  are PostgreSQL-only independent-connection concurrency checks; all four passed
  in the focused PostgreSQL runs.
- Full PostgreSQL suite: **356 passed** in 1815.59 seconds, including all four
  independent-connection concurrency checks.
- The final archive-filename fix was made after those full runs. Its two
  regressions reproduced the collisions before the fix; the affected platform
  suite then passed on SQLite (**23 passed, 1 PostgreSQL-only skip**) and
  PostgreSQL (**24 passed**), including the encrypted restore roundtrip.
- Django system check: no issues. Migration drift check: no changes detected.
- No live database/schema/data changes were made.

## Independent review and targeted evidence

The independent read-only review reported one Important issue (opposing fiscal-year
edits could acquire year locks in opposite order) and one smaller invalid-input
issue (an oversized CSV field escaped validation). Both were reproduced before
fixing them. Real opposing-year PostgreSQL edits first raised `deadlock detected`;
consistent acquisition of both year locks resolved the regression. CSV parser
errors now produce the normal translated validation response.

A separate PostgreSQL probe reproduced an overly strong company lock blocking
unrelated foreign-key inserts while retaining a request key. A non-key row lock
preserves request serialization while allowing those independent inserts.

- Financial/queue PostgreSQL focused run: 19 passed, including competing payments
  and concurrent workers claiming one queued job.
- Accounting/payment-lock PostgreSQL probe run: 7 passed, including the opposing
  year edits and independent financial-record insert.
- Shared UI JavaScript behavior: 12 passed.
- Focused locale/UI Python checks: 54 passed (four unrelated cases deselected in
  that focused run; the full run includes them).
- Chrome static fixture: six checks passed at a reported 500-pixel viewport.
- Python syntax: 410 application/configuration files parsed; all 126 Django
  templates compiled. Locale JSON parsed successfully.

## Browser follow-up — 6 December 2026

Authenticated checks covered payments and uncertain-response retries, stale
closure/reversal actions in two tabs, stock validation, aged reports and CSV,
reconciliation, trace links, backup retry/creation/import/restoration, permission
denials, languages, keyboard focus and narrow layouts. This found and fixed a
sheet replacement race and two untranslated reconciliation labels. The expanded
JavaScript suite passed 14 tests; focused Python checks passed 19 with one
PostgreSQL-only skip. The earlier full-suite counts above predate these final
client/template/catalogue corrections. No live data was touched.
