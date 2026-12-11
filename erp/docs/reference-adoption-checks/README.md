# Reference adoption verification — 11 December 2026

Implementation branch: `codex/reference-adoption-20261211`. This continues the recovered [Project report](../../../Project%20report.md) and [implementation plan](../superpowers/plans/2026-12-11-reference-adoption.md). The original report tables remain the historical comparison baseline; [decisions.md](decisions.md) records the current disposition of all 55 IDs and three transaction forms.

## Verification result

- Complete migration-backed suite: **469 passed, 4 skipped**, 1,248.94 seconds. This preceded the final parcel ID, compact-ticket and string-zero thermal corrections.
- Final complete suite against the final implementation, using `--nomigrations`: **473 passed, 4 skipped**, 1,164.57 seconds; no warnings. Command: `.venv/bin/python -m pytest --nomigrations --tb=short --junitxml=var/reference-adoption-recovery/complete-final.xml`.
- Final additional migration-backed HTTP tests: **13 passed** plus one test-fixture selection error; the fixture was corrected and the combined focused suite then passed **26 tests**. The final complete suite includes the corrected upgrade test. The new courier migration `0008` applied successfully to the isolated QA database; Django migration drift check reports no changes.
- JavaScript: `node --test apps/ui/tests/*.test.cjs` — **27 passed**. Includes dynamic modal initialization, seat-hold release, inline transaction errors, conditional required markers, and conservative print retries.
- Django system check: no issues. `makemigrations --check --dry-run --settings=config.settings.test`: no changes detected. Git whitespace check clean.

Raw execution logs and JUnit files are retained locally in `erp/var/reference-adoption-recovery/`; the database, logs, credentials and copied source are excluded from Git. Screenshots, synthetic documents and concise results are stored alongside this report.

The four skips require PostgreSQL independent connections/row locks: opposite-year accounting edits, business receipt foreign-key locks, background-job claiming, and competing treasury payments. SQLite tests do not establish PostgreSQL contention behavior.

## Browser exercise

The app ran from current source against a separate copy of the existing MOGHAMO simulation database, initially on port 8770 and finally 8771. No live database was migrated. The test fixture supplied a future trip and valid vehicle documents. The updated rights catalogue was applied to the QA institution and its existing administrator profile through the catalogue/privilege services; ordinary profiles were preserved.

| User / workflow | Observed result |
| --- | --- |
| `it.admin`, explicitly granted local platform-operator authority in QA | Created commercial offer `MOG-QA`: 50,000 XAF/month, 500,000 XAF/year, 30 users, five agencies. Created `MOGQA` institution and assigned the offer. Only system ADMIN was provisioned; no business licence was issued. |
| `it.admin`, document configuration | Display name, slogan, note, signatures and footer persisted after reload. Workstation setup displayed all twelve document mappings and browser fallback. |
| `it.admin`, fleet configuration | Created `QA-BUS` brand through its modal. All 27 adopted and related configuration/report routes returned 200; annual dashboard contained four charts. See [routes.json](routes.json). |
| `guichet.douala`, ticket sale | Customer details survived the date change. Sold ticket `DLA00004/26`, seat 1, for 6,000 XAF; trip/date retained after redirect. Exactly one CASH payment. |
| `guichet.douala`, reservation | Reserved `DLA00005/26`, seat 2, without collection. Success message visible; no reservation payment. |
| `guichet.douala`, baggage | Selected the sold ticket; passenger name populated automatically. Registered two bags weighing 8 kg for 1,000 XAF. Preview and stored amount agreed; exactly one payment. |
| `colis.douala`, parcel | Single modal exposed all sections. Registered `DLA00002/26` for 500 XAF; preview and stored amount agreed; exactly one payment. |
| Ordinary ticket clerk, platform console | HTTP 403 with explicit operator-only message. No platform navigation grant. |
| Mobile, 390 × 844 | Ticket document width 390; baggage and parcel modals left 16/right 374, document width 390. Scrollable content and submission actions remained usable without horizontal overflow. |
| Idle session | Automatic screen lock was encountered and successfully unlocked using the normal password form. |

[Reconciliation JSON](reconciliation.json) records the three collected transactions and the new institution's ADMIN-only module list. The sender ID selector was completed afterward and tested through HTTP for Passport and blank legacy values, persistence, form rendering and receipt display. Its Passport selection and 390px layout were also checked in the browser; the final parcel screenshots include it.

## Documents and printer isolation

- [Ticket PDF](ticket.pdf): one page, approximately **203 × 82.55 mm**. Browser verification caught and corrected the earlier three-page screen-card layout. [Print preview](10-ticket-print.png).
- [Baggage label PDF](baggage-label.pdf): one page, approximately **80 × 115 mm**. Browser verification caught text `"0"` being treated as a fixed height; numeric normalization now preserves automatic roll sizing. [PDF page-box evidence](pdf-checks.json).
- Production report [PDF](production.pdf), [Excel](production.xlsx), [CSV](production.csv): valid attachment responses. Excel opened with openpyxl; Excel/CSV totals agreed at 8,000 XAF for the original fixture. These exports precede the new 7,500 XAF of QA collections. Browser UI triggered the PDF response, but the automation connection did not expose its download event; file bytes were independently obtained through authenticated Django requests, rather than claiming a completed browser download.
- [Renderer isolation](renderer-isolation.json): actual browser rendering of helper-sanitized markup made zero resource requests, preserved safe receipt text, removed the submitted script, and ran only the helper-owned, hash-authorized thermal sizing script.
- Local helper protocol tests exercise a real loopback HTTP server with a fake spooler: origin/pairing enforcement, printer validation, one accepted job per identifier, and no implicit retry of an uncertain job. No physical printer or system spooler was invoked.

## Review findings resolved

Fresh review found and reproduced: configured paid GIFT parcels skipping payment; the related paid baggage refund omission; first vehicle assignment losing category commission rates; planned shifts activating outside their time window; and unrestricted resources/scripts in the print renderer. Each was corrected. Permanent regressions cover payment/refund behavior, shift boundary inclusivity and snapshot preservation. The helper now strips executable/resource-bearing markup and uses default-deny CSP with one fixed sizing script authorized by its hash.

The full-suite required-marker regression was also resolved with configurable driver-type handling and legacy role fallback. Treasury configuration lists now have stable ordering.

## Deployment and genuine remaining limits

1. Apply migrations and restart the application. The new transport manifest is **3.1.0**; upgrade the installed module through the normal package update flow so its rights catalogue is synchronized. The existing `enable_booking` command also refreshes catalogues, but it processes every company, so use it only where that provisioning scope is intended. Do not run it merely to grant one operator access. New configuration rights are granted automatically only to the existing ADMINISTRATEUR profile; managers receive selected rights through normal profile administration.
2. Global institution access requires the deployment command `python manage.py platform_operator USERNAME --grant`. No tenant administrator gains global authority automatically. See [administration notes](../superpowers/plans/2026-12-11-administration-adoption-notes.md).
3. Install/pair the helper separately on each workstation; follow [its instructions](../../tools/print-helper/README.md). USB/network drivers, Windows SumatraPDF, CUPS, browser local-network permissions, printer scaling and cutter behavior require real hardware verification. PDF rendering does not prove physical output.
4. Commercial packages describe contractual prices, limits and API terms. Signed licences and existing privilege checks enforce access. Recurring billing, payment collection, DNS/domain lifecycle and a competing feature-flag authority were not added; inspected reference pages did not establish operational behavior worth copying.
5. Very long custom ticket notes, reverse-side content and oversized branding can require larger paper or additional pages. The saved example demonstrates the default front layout, not every possible custom document.
