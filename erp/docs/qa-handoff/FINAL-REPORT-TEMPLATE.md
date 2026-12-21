# BrainStore ERP — QA campaign report

Campaign ID / report version/date:
Candidate commit / modules / migration state:
Scope and agreed exceptions:
Environment URLs (confirm each DB), devices/browsers, languages and topology:
Execution dates / team / independent reviewers:
Recommendation: GO / CONDITIONAL GO / NO GO
Acceptance decision and named release owner (separate from QA recommendation):

## Executive result

State what was actually tested, what failed, what was blocked and what was not run. Do not present an inspection import, developer unit suite or internal alert log as operational migration, hardware acceptance or delivered monitoring.

## Business execution coverage

| Module/area | Planned applicable executions | PASS | FAIL | BLOCKED | NOT_RUN | Approved N/A | Execution rate | Pass rate | Critical/high defects |
|---|---:|---:|---:|---:|---:|---:|---|---|---|
|Pilotis| | | | | | | | | |
|Transvia| | | | | | | | | |
|Mercantis| | | | | | | | | |
|Talencia| | | | | | | | | |
|Equilibra| | | | | | | | | |
|Shared/security/integrations/operations| | | | | | | | | |

Applicable planned=PASS+FAIL+BLOCKED+NOT_RUN. Execution rate=(PASS+FAIL)/applicable planned. Pass rate=PASS/(PASS+FAIL). Zero denominator means not measured. Show unique case IDs separately from repeated browser/role/language executions.

## Independent inventory coverage

| Register | Planned units and variants | Completed units | Failures | Blocked/not run | Approved exceptions | Evidence |
|---|---|---|---|---|---|---|
|Function coverage| | | | | | |
|Registered screens/reports| | | | | | |
|Privilege phases (allow/deny/branch/company/revoke)| | | | | | |
|Configuration form subchecks and fields| | | | | | |
|Document types/routes/languages/printers| | | | | | |
|20 NFR requirements|20| | | | | |
|T01–T18 acceptance gates|18| | | | | |

Do not combine permission-phase cells with business executions and call that one test count. Attach all completed registers. Add summary pivots by role, branch/company, language, browser/device and database; identify which PostgreSQL and physical-device trials actually ran.

## Seven-day company and financial reconciliation

Company/run/date range and employees exercised each day:
Opening snapshot and independently approved expected values:
Completed versus planned trips/tickets/cargo/commerce/payroll/imports:
Opening→movements→closing stock by article/warehouse/lot:
Opening→source effects/reversals→closing treasury by account:
Customer/supplier balances and allocations:
Payroll gross/deductions/employer/net and released payment totals:
Ledger posted debit/credit, source lineage, drafts/partials and closing balances:
Outstanding trips/cargo/refunds/payments/import errors/queues/conflicts/backups and owners:
Unexplained differences (must be zero for acceptance):
Evidence/oracle workbook and accountant sign-off:

## Operational measurements

| Gate | Required target | Actual value | Rig/method/window | Verdict and evidence |
|---|---|---|---|---|
|Offline branch|8 hours;50 cash sales plus required local work| | | |
|Stable reconnect|50 once within 5 minutes| | | |
|Weak-network search|95/100<3 seconds at 1 Mbps/300 ms| | | |
|Power recovery|All confirmed saves; interrupted result resolved| | | |
|Central recovery|≤4 hours;≤15 minutes lost| | | |
|Usability|≥9/10 unaided after≤2 hours; routine-sale aim<30 seconds| | | |
|Peak|2× agreed peak concurrent users with reports| | | |
|Support|Critical acknowledgement≤30 minutes| | | |
|Central availability|99.9% monthly; branch measured separately| | | |
|Printer/device qualification|Actual supported hardware, including 100 receipts per supported printer connection| | | |

Attach requirement-specific proof for merchant/Orange, encryption/device custody, approved retention, operational migration, rollback, hosting/privacy/support/cost sign-offs. Any missing gate remains visibly open.

## Defects and retests

| Defect | Severity/type | Cases/requirements | Business impact | Status | Fix build | Independent retest | Owner |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

Open S1/S2 counts:
Verified fixes and adjacent regressions:
Unexecuted/blocked scope with owner and next action/date:
Accepted lower-severity waivers with approver/expiry:
Residual risks and deployment restrictions:

## Decision and signatures

QA lead recommendation/date:
Finance/accounting reconciliation approval/date:
Security/operations approval/date:
Product/business owner acceptance/date:
Release owner GO / CONDITIONAL GO / NO GO, conditions and review date:
