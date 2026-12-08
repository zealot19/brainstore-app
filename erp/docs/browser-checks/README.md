# Browser verification — 6 December 2026

The app was exercised in authenticated Chrome against a separate SQLite database
in `var/browser-qa/`. All migrations were applied only to that database. Synthetic
records were used for financial actions, CSV imports and restoration. No live
database, external mail/SMS delivery or production worker was used.

## Verified workflows

| Area | Browser action and observed result |
| --- | --- |
| Payments | Recorded a synthetic 101 XAF deposit, deliberately dropped the successful response, observed the uncertainty message and enabled retry, then retried with the same request key. Database verification found one receipt and one extra treasury movement; bank balance was 10,000,501 XAF. |
| Stale financial actions | Opened the same accounting closure in two tabs. The first closed 2026 and created 2027; the stale tab received HTTP 400 and the normal status error. Repeated the two-tab check for a manual treasury reversal: one reversal only, with the second action refused and the balance restored. |
| Stock | Zero and negative withdrawals returned HTTP 422 with `Quantité invalide`. A positive withdrawal succeeded. Database stock was 9 units from an initial 10. |
| Aged balances | The invoice showed 1,000 XAF before its dated payment and 600 XAF afterwards. Payables showed 2,000 XAF in the 90+ bucket. The export button returned HTTP 200 with a CSV attachment. |
| Reconciliation | Invalid CSV dates produced a readable validation error. Preview created neither a statement nor a posting. Confirmed import, matched the 400 XAF bank movement and reopened the line. The matched/unmatched totals changed correctly, the audit trail persisted and treasury postings remained unchanged. |
| Traceability | Opened the receipt, treasury movement and accounting entry through the invoice's three trace buttons. Each returned HTTP 200 and displayed the correct record. |
| Backup jobs | A controlled handler failure appeared as failed with a safe error code and history. Browser retry queued it again. A new data backup queued through the form. Running the isolated worker completed both jobs and their successful results appeared in the jobs screen. |
| Recovery | The archive download endpoint returned the encrypted archive. Uploaded those bytes through the import dialog and restored the imported snapshot through the browser confirmation. A later disposable branch marker disappeared; a pre-restore safety archive existed; archive paths were distinct; completed queue records survived restoration. |
| Permissions | Signed in as the seeded non-admin `samsam` account. Aged balances, reconciliation and background jobs each returned HTTP 403. Returned the browser to the admin account afterwards. |
| Languages | Switched French to English and back. Checked the aged, reconciliation and job screens, including the corrected `Show` and `Movement` labels. |
| Responsive layout | Checked aged balances, reconciliation and jobs at widths 390, 768 and 1440. Document width matched viewport width in all nine checks. The payment dialog fit a 390-pixel viewport (358-pixel content width, without internal horizontal overflow). |
| Keyboard | Tab from the last payment control wrapped to Close; Shift+Tab wrapped back to Save. Escape closed the dialog and returned focus to its focused opener. Customer changes completed without a JavaScript exception after the fix and server restart. |

## Issues found and fixed

- An existing payment form remained usable while a customer-dependent replacement
  loaded. Its late response could replace a newer selection or discard retry
  state. The shared sheet loader now replaces the old form immediately with a
  loading status and accepts only the latest response. The customer change
  handler returns after starting that replacement rather than recalculating
  totals on its detached form.
- Two reconciliation labels remained French in English mode: `Afficher` and
  `Mouvement`. Both now render in English.

The two asynchronous sheet regressions failed before the fix and passed after it.
All **14 JavaScript behavior tests** passed. Focused Python payment/locale checks
passed **19 tests**, with one PostgreSQL-only concurrency test skipped on SQLite.
Django system and migration drift checks were clean. The earlier full SQLite and
PostgreSQL results remain documented in [the implementation report](../app-improvements.md);
they predate these browser-driven client/template/catalogue corrections.

## Evidence and boundaries

Numbered screenshots cover the dashboard, aged balances, reconciliation, payment
retry, queued/completed jobs, trace links, stock validation, accounting closure,
English labels, restoration and duplicate reversal refusal. The `mobile-*.png`
files capture narrow layouts. Screenshots use reduced motion/finished animations.
Some browser actions used DOM activation because the automation connection's
pointer stability checks stalled; keyboard checks used actual keyboard events.
The download save event was unavailable, so archive bytes were retrieved through
the authenticated browser context before uploading through the real import form.

These are browser checks on SQLite and synthetic records. They do not replace the
earlier PostgreSQL contention tests, certify hosted CI, or constitute a production
disaster recovery drill or a complete accessibility audit.

## Local review instance

The isolated app is at `http://127.0.0.1:8765/`. Test login: `admin` /
`BrowserQA2026!`. Its settings, logs, database and archives are in ignored
`var/browser-qa/`; the ordinary app database and settings were not changed.
The worker was run for a bounded check, not installed as a production service.
