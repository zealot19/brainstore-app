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
