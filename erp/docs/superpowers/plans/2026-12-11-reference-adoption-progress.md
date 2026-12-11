# Progress — plan: 2026-12-11-reference-adoption.md

Authorization: user's 11 December instruction delegates choosing the best approach and implementing missing reference features, with printer integration emphasized. The single-form design was already accepted.

Workspace ruling: parent git repository tracks erp source; erp/.git has no commits and treats the source tree as untracked. Work in place without committing or moving the user's data/virtualenv into a partial worktree.

Reference printer source inspected: workstation-print.service.ts, print-router.service.ts, tools/print-helper/print_helper.py and README.md. Protocol: GET /printers, POST /print with printer/html, browser-local mappings. Adopt the architecture; bind helper to loopback, limit origins/payloads, add job deduplication and bounded calls. Reference wildcard CORS/0.0.0.0 and silent errors are not preferable.

Baseline tests started: erp/.venv/bin/python -m pytest -q, output /private/tmp/brainstore-baseline-tests.log; result pending.

Pre-flight interfaces: configuration agent owns parcel type rules; treasury owns courier delivery/models; root owns registration/screens and printing. Coordinate field names before changing those consumers. Shared URL/navigation/manifest files belong to root.

## Recovery checkpoint — 11 December 2026

Recovered `Project report.md`, this implementation plan, this progress ledger, and the single-form design. This section records inspected state; unchecked plan tasks are not assumed absent or complete.

- The report is present at the workspace root (18,867 bytes; saved 11 December). No document recovery from an external service is necessary.
- The earlier baseline log `/private/tmp/brainstore-baseline-tests.log` ended with `OSError: [Errno 28] No space left on device`. Its many errors are not a usable product test result. Recovery observed 8.4 GiB available; no unrelated files were deleted.
- Workstation printer UI, company print settings, canonical printable ticket/courier documents, browser print routing, and a local print helper exist in source. The canonical document resolver currently implements ticket, baggage label/ticket, and parcel receipt/label; other advertised document codes still need integration review.
- Fleet catalogues/editors and richer vehicle/crew records exist, with catalogue HTTP and service tests. Fleet catalogue routes are included in `config/urls.py`; navigation and privilege provisioning still need a systematic audit.
- Time bands, voyage types, dated loyalty/schedule/fare rules, cashier planning, payment/refund catalogues, partial parcel handovers, and report exports have source and regression tests. These are implementation evidence, not yet recovered completion claims.
- The ticket page already uses the approved single-form layout and `ticket-sale.js`. Baggage has entry/service enhancements; `ParcelForm.steps` still declares the four-step wizard. The centered courier forms are not marked finished.
- Institution/package management and additional institution metadata were not found in the inspected core/platform sources. A05–A07 remain to be reconciled with the report and licensing design.
- Focused recovery validation finished: **44 passed, 3 failed in 213.12s**. Output: `erp/var/reference-adoption-recovery/recovery-tests.log`; JUnit: `recovery-tests.xml` in the same folder. The `--maxfail=3` gate ended the run at these three failures; this is not a full-suite pass. Hardware/local-helper tests were not included.
- Failures recovered: `test_baggage_registration_can_derive_owner_from_selected_ticket` returned 422 instead of 200; `test_baggage_passenger_choices_follow_trip` returned 404 for `/transport/bagages/choix/`; `test_unified_refund_rolls_back_cancel_when_collection_session_missing` returned 400 instead of expected 409. The last result establishes an HTTP/error-path mismatch, not by itself a failed rollback. No fixes were applied.
- Django system check: **no issues**. Migration drift check: **no changes detected**. Both used `config.settings.test`; no live database migrations were applied during recovery.
- Source fingerprints before recovery validation: `erp/var/reference-adoption-recovery/source-before.json` (594 files).

Scope clarification resolved: the user explicitly authorized continuing implementation and fixes, and requested committing/pushing at every considerable step. Work resumed on `codex/reference-adoption-20261211` in the parent repository, remote `https://github.com/zealot19/brainstore-app.git`. Root coordinates commits and pushes; no production database changes or real print/financial/notification side effects are authorized by this development task.

Execution resumed under the existing plan: parallel tasks own transport entry forms, treasury/report adoption, and institution/package administration. Root owns printing, shared CSS/navigation/manifest integration, report decisions and validation. The original source changes are preserved, not discarded or silently replaced by a clean worktree. The initial checkpoint commits the recovered report/plan/design; subsequent feature commits include their actual implementation dependencies and verification evidence.

## Implementation milestones

- Checkpoint `7a69084` committed and pushed to `origin/codex/reference-adoption-20261211`: recovered report, plan, approved form design, and recovery evidence.
- Entry forms: single-form ticket and centered baggage/parcel editors implemented. Scoped passenger endpoint/owner derivation, baggage weight and immutable registered weight, effective pricing/session preview, seat-hold release, and selected travel criteria after submission verified. Agent evidence: 15 focused HTTP tests plus targeted redirect/weight regressions and four JS tests passed. Root connected shared initialization and inline error display.
- Treasury/reporting: refund conflict HTTP409 with atomic rollback; closed register, overlapping/expired shift guards; partial delivery/COD safety and legacy counter migration; agency IDs preserve distinct branches with duplicate names. Agent evidence: 19 passed, one PostgreSQL concurrency test skipped. Shift end is inclusive (reject only after end); expired shifts remain OPEN for counting/closure. Root integrated actionable expiry message and menu links.
- Print routing: authorized ticket/courier/trip/parcel manifest/cash journal/voucher endpoints, appearance flags, per-document printer mappings, conservative retry/fallback and soft-navigation initialization. Root RED→GREEN evidence: five missing canonical/appearance tests failed before implementation; final document tests 11 passed, mocked local agent three passed, all client JS tests 25 passed. Physical printing remains untested and no physical jobs were sent.
- Administration: real global institution and package editors, A07 metadata, explicit local platform-operator opt-in, signed licence authority retained. Operator grant cannot travel through synchronization or tenant imports; credential changes invalidate authority unless verified self-service preserves it or deployment CLI explicitly regrants. Agent evidence: expanded 14 security/console tests passed. Commercial package assignment is metadata and does not issue business-module licences.
- Ruling: keep explicit import-journal selection while exposing register journal mapping; do not silently overwrite the existing accounting import workflow. Commercial package metadata does not replace signed access licences. Domain/subscription mock pages and unused feature flags are not adopted as working runtime authorities (source evidence in administration notes).
- Ruling: stay in the recovered workspace on a feature branch, stage exact project-related files and leave unrelated MOGHAMO evidence out of feature commits; no commits in the unborn nested repository.
- That checkpoint preceded final verification; completed results follow below.


## Final implementation and verification

- `dadb7df`: fleet/transport/treasury/printing foundations, committed and pushed.
- `76fd6d6`: institution/package console, metadata and explicit credential-bound local platform authority, committed and pushed.
- `97d4bb0`: single-form transport UI, shared initialization/navigation, driver required-marker handling, committed and pushed.
- `eaf068f`: fresh review fixes for configured GIFT collection/refunds, first vehicle assignment rate snapshots, planned activation bounds and isolated print rendering, committed and pushed.
- `4eeb94a`: compact physical ticket, numeric thermal settings normalization, optional parcel sender identification type, transport 3.1.0 upgrade test and stable treasury list ordering, committed and pushed.
- Fresh reviewer reproduced three runtime financial/time-window bugs and identified unsafe print-resource execution. All material findings corrected. Review also checked tenant/sync/operator boundaries without another confirmed takeover finding. One fresh review/fix pass completed.
- Migration-backed full suite:469 passed, 4 skipped in 1,248.94s. Final complete suite after the last additions, with --nomigrations:473 passed, 4 skipped in 1,164.57s, no warnings. Additional migration-backed courier tests passed 13; a new upgrade test initially selected multiple fixture admins, then was corrected; focused current-code run 26 passed. Migration 0008 applied to isolated QA and whole-project migration drift/system checks clean.
- Client Node suite 27 passed; helper protocol uses real local loopback with fake spooling. Actual browser CSP test made zero requests and preserved safe content while removing submitted script.
- Browser QA on isolated MOGHAMO clone: 27 configuration/report routes returned 200, four annual charts, fleet brand/package/institution creation, document appearance persistence, ticket 6,000, baggage 1,000 and parcel 500 XAF each exactly one payment; reservation has no payment; ordinary clerk console HTTP 403. All three transaction layouts fit 390px without horizontal overflow. Idle lock/unlock exercised.
- Browser PDF check found and fixed three-page ticket; final 203 × 82.55 mm ticket is one page. Thermal zero string was found and fixed; final 80 × 115 mm baggage label is one page. PDF/XLSX/CSV production exports inspected and totals match. No physical print job, production migration, external SMS/email or real-money movement was performed.
- Current 55-ID disposition and three-form evidence:../../reference-adoption-checks/decisions.md. Full report, artifacts and deployment limits:../../reference-adoption-checks/README.md.
- Remaining validation limits: four PostgreSQL row-lock/contention tests skipped on SQLite; physical Windows/CUPS printer/driver/cutter behavior not exercised; arbitrary custom branding/text may need larger paper. Commercial metadata intentionally does not implement recurring billing, DNS lifecycle or a competing licence authority.
