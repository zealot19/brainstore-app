# Brainstore Administration — End-to-End QA Report

Date: 26 November 2026 · Africa/Douala (UTC+1)

Environment: local app at http://127.0.0.1:8000, signed-in administrator session, Chrome. Installed module shown by the app: Administration 2.0.5. Desktop browser viewport and a 390 × 844 mobile viewport were exercised. The viewport was restored and the app was left on its dashboard.

## Result

**Six confirmed bugs:** one high priority, three medium priority, and two low priority. All 19 Administration navigation screens were visited. Several workflows were executed through save and subsequent verification; other screens received inspection and validation checks only. This is not a claim that every functionality passed or that the app is release-ready.

Most serious finding: trigger creation fails even with the required text fields populated. Saving a message draft also leaves no visible way to resume and send that draft.

Priority definitions: High = core workflow blocked; Medium = workflow or data presentation is misleading or impaired; Low = validation/usability inconsistency.

## Confirmed bugs

### BUG-01 — Trigger creation posts to an invalid URL

**Priority:** High · **Area:** Surveillance → Déclencheurs

Reproduction:

1. Open Déclencheurs and choose Nouveau.
2. Keep Administration selected.
3. Fill Action (écran / contrôleur) with `qa_test` and Libellé with `QA Test Trigger`.
4. Leave the default traced functions selected (`create`, `edit`, `delete`).
5. Choose Créer.

Expected: create the trigger and return to the list, or show field validation inside the form.

Actual: the form disappears and a Django “Page not found (404)” response appears within the application. The response reports:

```text
Request Method: POST
Request URL: http://127.0.0.1:8000/surveillance/declencheurs/%5Bobject%20HTMLInputElement%5D
```

The same failure occurred on an empty submission. Reloading the list confirmed zero triggers; no test trigger was created.

Impact: administrators cannot create triggers through this form, and the error response replaces the normal form experience.

Investigation hint, not a verified source-code diagnosis: the form contains an input named `action`. Check whether submission code reads `form.action` and receives the input element instead of the form action URL.

### BUG-02 — Saved drafts cannot be resumed through the visible interface

**Priority:** Medium · **Area:** Espace personnel → Messagerie

Reproduction:

1. Choose Nouveau message. With no email account configured, the composer defaults to an internal message.
2. Set Objet to `QA Test Draft` and Message to `QA end-to-end draft. Do not send.`
3. Choose Enregistrer le brouillon.
4. Open Brouillons, then open or double-click the saved draft.

Expected: reopen the draft in an editable composer, preserving the saved content and allowing it to be completed and sent.

Actual: the draft is displayed as a read-only message. Available actions are Répondre, Répondre à tous, Transférer, and Supprimer; no Resume/Edit/Send action is visible. Double-clicking does not enter edit mode. Répondre opens a new message addressed to `admin` with subject `RE : QA Test Draft` and the default signature, rather than resuming the saved draft body.

Impact: saving unfinished work strands it in a read view; users must reconstruct the message to continue.

### BUG-03 — Editing a filtered currency resets the list while the URL retains the filter

**Priority:** Medium · **Area:** Configuration → Devises

Prerequisite: a currency with code `QAT` exists alongside XAF.

Reproduction:

1. Search for `QAT` and press Enter.
2. Confirm the list contains only QAT and the URL ends in `?q=QAT`.
3. Choose Modifier on QAT, then Enregistrer.

Expected: preserve the active search and keep only matching rows visible, with the URL and search control consistent.

Actual: the list resets to both XAF and QAT, while the browser URL still ends in `?q=QAT`. Reload subsequently lands on a `?flash=…` URL with the unfiltered list.

Impact: editing loses the user's list context, and the URL temporarily misrepresents the displayed results. Reproduced a second time using an unchanged valid name.

### BUG-04 — Backup detail heading and body disagree by one hour

**Priority:** Medium · **Area:** Sécurité → Sauvegardes → Actions → Détail

Reproduction:

1. Create an Administration / Données backup.
2. Open its detail view.

Expected: all displayed timestamps use the same configured timezone, or explicitly label any differing timezone.

Actual for the backup created during testing:

| Location | Displayed time |
| --- | --- |
| Detail heading | `26/11/2026 14:30` |
| Archive date | `26 nov. 2026 · 15:30` |
| Detail history | `26 nov. 2026 · 15:30` |
| Backup list | `26 nov. 2026 · 15:30` |

The heading does not label a timezone. The one-hour difference is consistent with UTC versus Africa/Douala, but that cause has not been verified in code.

Impact: users may misidentify or misunderstand the time of a restore point.

### BUG-05 — Validation messages mix English and French

**Priority:** Low · **Area:** multiple forms in the French interface

Reproduction and observed messages:

| Form | Action | Actual error |
| --- | --- | --- |
| Devises | Submit empty name/code | `This field is required.` |
| Agences | Submit empty required fields | `This field is required.` |
| Comptes e-mail | Submit without server/email | `This field is required.` |
| Carnet d'adresses | Submit `not-an-email` as personal email | `Enter a valid email address.` |

Expected: French errors consistent with the selected interface language. Other validation paths do show French messages, such as `Ce champ est requis`, making the inconsistency visible within the same application.

### BUG-06 — Exchange rate is mandatory but lacks the required-field marker

**Priority:** Low · **Area:** Configuration → Devises → Nouveau

Reproduction: open the new currency form and submit with the exchange rate empty.

Expected: mark Taux de change as required, consistent with the asterisks on name and code, or supply a valid default if optional.

Actual: Taux de change has no asterisk but submission reports `Ce champ est requis`. Name and code are explicitly marked with asterisks.

## Coverage and observed results

“Passed” below applies only to the listed checks, not every possible operation on that screen.

| Screen | Executed checks and result |
| --- | --- |
| Tableau de bord | Loaded counts, activity, maintenance controls, and module summary; final return succeeded. Maintenance mutations not executed. |
| Paramétrage | Opened and inspected company, session security, regionalization, and replication settings. No settings saved. |
| Devises | Create, search, edit, persistence after reload, negative-rate rejection, and duplicate-code rejection passed. Bugs 03, 05, 06 found. |
| Agences | Required-field rejection, creation, ascending and descending code sorting passed. Page-size control exercised, but multiple-page pagination not verified. Bug 05 found. |
| Modèles de documents | Three-step wizard, required-label check, and creation passed. No file upload or rendered-document comparison. |
| Profils | List, new form, action menu, and privilege editor opened. No permissions or profiles changed. |
| Utilisateurs | Three-step wizard inspected; empty name and professional email blocked progression. Final account creation not submitted. |
| Modules | Installed module details and installer opened; empty package submission rejected. No package installed. |
| Sauvegardes | Data backup creation completed; result row and detail opened. Bug 04 found. Restore not executed. |
| Import / Export | Existing routines and actions opened; import requires a file before continuing. CSV export attempted but blocked by Chrome. No import applied. |
| Serveurs | Empty state, reception setup wizard, and missing-field validation checked. No live server configured. |
| Comptes e-mail | Empty state, creation form, and missing-field rejection checked. Bug 05 found. |
| Déclencheurs | Creation attempted with empty and populated required text fields; both fail. Bug 01 found. |
| Historique | Test currency/template/backup changes appeared in audit list; error-status filtering passed. |
| Réplication | Status inspected; connection test reports this is the central server. Sync is disabled and no remote peer is configured. |
| Mon profil | Preferences, signature controls, counts, and sessions inspected. No credentials, preferences, or sessions changed. |
| Messagerie | Composer, draft save, draft folder, opening/double-clicking, and reply behavior checked. Bug 02 found. No message sent. |
| Calendrier | Missing-title validation, task creation, next-month navigation, Today, and task completion passed. Completed task left pending list. |
| Carnet d'adresses | Create, malformed-email rejection, edit, public-to-private change, scope filters, and opening from global search passed. Bug 05 found. |

Shared controls: global search found the test contact and opened its detail view; notification empty state opened. Mobile contact list and creation form were inspected at 390 × 844 and were usable, with the wide table extending horizontally. This was a sample responsive check, not a full device matrix.

## Blocked and unexecuted checks

- Contact CSV export navigated to the app's `export.csv` endpoint and Chrome displayed `ERR_BLOCKED_BY_CLIENT`. The download was not verified; this is a browser/environment blocker, not a confirmed app bug.
- End-to-end SMTP/IMAP/POP, mail synchronization, and external delivery require configured servers/accounts. Internal-message delivery was not executed; the draft flow was tested.
- Replication requires an enabled and configured node/peer; this instance reports `SYNC_ENABLED=0` and central-server role.
- Module installation requires a signed package. File imports, attachment uploads, and backup import were not executed.
- Backup restore, deletion, bulk deletion, cache/log cleanup, uninstall, account locking, session termination, password changes, and permission mutations were not executed.
- Login/logout, password recovery, and authorization across different users/roles were not verified from the existing administrator session. No credentials or secondary test accounts were supplied.
- Document preview/rendering, attachment handling, import mappings and applied import results, file backups, full pagination, theme changes, and exhaustive keyboard/accessibility/browser compatibility testing remain unverified.

## Test data left in the app

These records were retained for reproduction; no cleanup deletion was performed.

| Type | Record |
| --- | --- |
| Currency | `QAT` — `QA Test Currency Edited`, rate 2.5 |
| Agency | `QATEST` — `QA Test Agency`, Douala |
| Document template | `QA Test Template`, Administration / ENTETE, 750 × 1060 |
| Contact | `QA TEST CONTACT Edited`, private, `qa-test@example.invalid` |
| Message draft | `QA Test Draft` — not sent |
| Calendar task | `QA Test Task`, 26 November 2026, 09:00 — completed |
| Backup | Administration / Données, created about 15:30 Africa/Douala, status Terminée |

No user account or trigger was created. The test backup was created before the later contact, task, draft, and agency tests; it is not a final snapshot of the full test state.

## Recommended order

Fix trigger submission first, then restore draft editing. Preserve list state after saves and unify backup timezone formatting. Correct localized validation and required-field markers. Re-run affected flows and then complete the blocked integrations, role-based authorization, import/restore, and destructive-operation checks in an isolated test environment.
