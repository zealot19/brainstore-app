# Project bug review and audit remediation plan

> Execute in this session using systematic-debugging and test-driven-development. Track evidence in `docs/audit-remediation.md` and file coverage in `docs/review-inventory.json`.

**Goal:** Inspect the current project and resolve reproducible bugs and findings from every supplied audit.

**Architecture:** Preserve the Django service and screen architecture. Reproduce failures using isolated databases before making focused changes; verify existing fixes rather than rewriting them.

**Tech stack:** Python, Django, pytest, server-rendered HTML, vanilla JavaScript, CSS, JSON translation catalogs.

**Spec:** All five QA/translation reports at the project root and module build references.

## Constraints and review focus

- Preserve pre-existing working changes and live data; work in place because the parent Git repository does not contain the current application state.
- Fix bugs one by one; do not add unrelated features or change financial policy without evidence.
- Check company/branch isolation, authorization, unsafe requests, malformed inputs, transactional consistency, and translation of business data.
- Distinguish verified fixes, specification decisions, capability gaps, and integrations requiring unavailable external services.

## Tasks

- [x] 1. Inventory all source files and audit findings, run baseline suite and migration checks.
- [ ] 2. Review shared core, IAM, generic CRUD and UI; reproduce and repair authorization, input, navigation and translation failures.
- [ ] 3. Review Transport, fleet, trips, ticketing, courier, treasury, SMS and statistics; verify all Transport audit findings.
- [ ] 4. Review HR and Payroll; verify validation, lifecycle, payroll and report audit findings.
- [ ] 5. Review Accounting and Business; verify ledger integrity, commercial documents, payments, stock, imports and audit findings.
- [ ] 6. Review platform, backups, modules, documents, data import/export, mail, personal tools and synchronization.
- [ ] 7. Check every audit item against code and tests; verify translated pages, dialogs and scripts and responsive fixes.
- [ ] 8. Run full suite, Django checks and migration checks, review the resulting diff, and publish an evidence-backed remediation record with any remaining limitations.

For each confirmed bug: write a behavioral regression, observe the expected failure, apply the smallest root-cause fix, rerun the regression and related tests, and record the outcome before moving on.

## Resumption record — 2026-12-02

See `docs/audit-remediation.md` for the baseline's 17 failures, the corresponding
fixes, new regressions, independent-review findings and verification commands.
The final expanded suite passed all 294 tests; Django and migration checks passed.
Work remains in place; do not stage or commit the parent Desktop repository.

The initial 512-file inventory now records scoped reviews and syntax validation;
unreviewed scopes remain pending. Steps 2–8 are not marked complete solely because
the regression suite passes. Continue with the remaining source-review scopes,
rendered English/French verification, and browser viewport checks when browser
execution is available. Preserve the distinction between code checks, automated
regressions, catalogue probes and actual browser evidence in the ledger.
