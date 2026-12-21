# Full-platform QA handoff

Start with **[QA-HANDOFF.html](QA-HANDOFF.html)** in any browser, or [TEST-PLAN.md](TEST-PLAN.md). The HTML includes the complete plan, role/data setup and181 executable business scenarios; it can be printed to PDF from a browser. This package contains instructions and blank results, not a QA pass certificate.

1. QA lead confirms build/environment and provisions the individual roles/fixtures in [ROLES-AND-DATA.md](ROLES-AND-DATA.md).
2. Copy the result CSVs into a campaign directory before filling them. The canonical [case library](TEST-CASES.md) / [case CSV](test-cases.csv) remains unchanged.
3. Execute scenarios and the plan's UP-01–UP-04 protocols against every inventory row, including negative scope and direct-request checks.
4. Log defects and return the complete results package and signed report.

| File | Purpose |
|---|---|
|test-cases.csv / TEST-CASES.md|Concrete workflows, actors, prerequisites, steps and expected outcomes|
|company-week-log.csv|Seven-day diary:22 normal roles×7 days, with separate login/task outcomes and reconciliation links|
|execution-results.csv|One blank NOT_RUN execution per authored case; duplicate with a new ExecutionID for each variant/retest|
|permission-matrix.csv|Every declared action privilege; separate allow/deny/branch/company/revoked-session results|
|screen-inventory.csv|Every registered navigation/report entry with real route and access metadata|
|function-coverage.csv|Every manifest function linked to workflow/protocol coverage; fill final result|
|configuration-results.csv|Reference/settings form validation, persistence, concurrency, scope and recovery subchecks|
|document-inventory.csv|HTML layouts plus manifest declarations/legacy aliases; resolve actual routes and test all applicable output variants|
|FIELD-CHECKLIST.csv|Copy a row per actual form field and boundary/conditional variant; use current model reference for meaning|
|fixture-register.csv|Prepare and record synthetic identities/IDs/opening oracles; no passwords|
|RECONCILIATION.csv|Independent source-to-stock/treasury/payroll/ledger calculations|
|requirements-traceability.csv|All20 NFRs with targets, owners and required evidence|
|acceptance-results.csv|All18 acceptance scenarios with original T identifiers|
|DEFECT-TEMPLATE.md|Reproduction, impact, evidence, fix/retest and waiver record|
|FINAL-REPORT-TEMPLATE.md|Module/role/device coverage, defects, reconciliations and release recommendation|
|summarize_results.py|Optional business-execution summary; does not certify other inventories or release readiness|
|coverage-manifest.json|Actual generated inventory counts and unexecuted baseline|
|references/|Frozen requirements and implementation baseline; relative source links within snapshots may require the repository|

No credentials or live company records were read to build this packet. Get credentials privately from the environment owner. Existing test environments are not automatically clean or production-like.

The document catalogue may contain a legacy declaration and an HTML layout for the same physical output. Resolve aliases explicitly rather than claiming they are distinct tested documents or silently excluding them. Additional menus/configurations discovered in the candidate must be added to the inventories.

## Optional summary

With Python3, after filling a campaign copy:

```sh
python3 summarize_results.py --results /path/to/campaign/execution-results.csv --output /path/to/campaign/business-summary.md
```

The summary preserves all executions and flags incomplete evidence; it does not erase original failures in favour of a later retest. Complete the separate company-week/ACL/configuration/screen/document/requirement registers and final report as well.

## Regenerate definitions (maintainers only)

From the repository root:

```sh
python3 erp/docs/qa-handoff/source/author_cases.py
erp/.venv/bin/python erp/docs/qa-handoff/source/build.py
python3 erp/docs/qa-handoff/source/validate.py
python3 erp/docs/qa-handoff/source/package.py
```

Generation replaces blank definitions/result templates. Never run it over filled campaign results. It reads code metadata with database connections blocked; it neither tests nor fixes the application. Review newly added screens/actions and extend task cases after product changes. Current source baseline is application commit 79cd20b; record the actual candidate build in every result.
