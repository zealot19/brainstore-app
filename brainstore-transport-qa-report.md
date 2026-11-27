# Brainstore Transport — End-to-End QA Report

**Date:** 27 November 2026 · Africa/Douala (UTC+1)  
**Application:** G-Booking · Transport, http://127.0.0.1:8000/transport/  
**Session:** existing administrator, Siège social, connected Chrome browser  
**Method:** browser UI testing with synthetic QA records, validation checks, state transitions, reconciliation, and selected mobile checks. No source-code review or backend/API test suite was performed.

## Result

**All 51 Transport navigation screens were visited. Four bugs were confirmed, and one additional loading-recovery issue was observed once.** No critical defect was demonstrated in the completed, configured happy path. This does not establish that every feature or edge case passes.

The connected workflow completed through schedule creation → trip generation → seat reservation and ticket sale → baggage and parcel registration → departure checks → trip start and arrival → baggage withdrawal and parcel delivery. A reservation was moved to another trip and then cancelled. Cash receipts and operational reports reconciled before an externally initiated cash-session change.

Main fixes: replace missing-cash-session server errors with useful validation; make open-session balances consistent across screens; label parcel-delivery controls for assistive technology; disclose conditional required fields before submission.

## Confirmed bugs

### TR-01 — Ticket actions return HTTP 500 when no cash session/account exists

**Severity:** Medium · **Screen:** Billetterie → Vente de billets

Preconditions at reproduction: a valid QA route, 5,000 XAF fare, seven-seat trip, and available seats existed. No cash account was assigned to the administrator and no session was open. The sales screen explicitly displayed “Aucune caisse dont vous êtes gestionnaire” and “Aucune session ouverte : ouvrez la caisse”.

Steps:

1. Open Vente de billets and select the available QA trip.
2. Select seat 1, enter `QA Test Passenger`, and select `Aucune pièce`.
3. Choose `Réserver sans paiement`.
4. Separately, enter a received amount of 5,000 XAF and choose `Encaisser` with the same missing-session condition.

Expected: complete a reservation if permitted without a session, or reject it with a clear requirement to open/assign a cash account. Payment should be blocked with the same actionable guidance. Neither action should produce an internal server error.

Actual: both actions displayed **`Action impossible (500)`**. The seat remained free, reservation count stayed zero, and no ticket was found afterward.

Control check: after creating QACASH and opening SESS001/26, reservation succeeded on seat 1 and a 5,000 XAF sale succeeded on seat 2. Underpayment of 1,000 XAF was correctly rejected. This isolates the observed error to the no-account/no-open-session path; a closed but assigned account was not tested separately.

### TR-02 — Open-session register shows zero instead of the live theoretical balance

**Severity:** Medium · **Screen:** Trésorerie → Journaux de vente

Steps:

1. Open a zero-float QA cash session.
2. Record a 5,000 XAF ticket, 2,000 XAF baggage fee, and 2,000 XAF parcel fee.
3. Open Ma caisse, then the Journaux de vente register and its `Journal de la session` preview.

Expected: display the live theoretical balance consistently, or explicitly indicate that the list's amount is unavailable until closing.

Actual for the same open session SESS001/26:

| View | Theoretical balance |
| --- | ---: |
| Ma caisse | 9,000 XAF |
| Journal de la session preview | 9,000 XAF |
| Journaux de vente register | 0 XAF |

The list labels the column `Théorique` and provides no indication that its zero is a deferred or closing-only value. The inconsistency was observed before the QA expense and before the later session closure performed outside these test actions.

Impact: an administrator reviewing open sessions sees a misleading balance despite correct totals in the detailed journal.

### TR-03 — Essential parcel-delivery fields have no accessible names

**Severity:** Low · **Screen:** Colisage → Livraison

Steps:

1. Register, dispatch, and receive a QA parcel.
2. Open Livraison and inspect its handover form using the accessibility/DOM representation.

Expected: the collector name, required identification number, and cash selector have programmatically associated labels.

Actual: the visible captions `Retiré par`, `N° pièce *`, and `Caisse` appear as generic text, while the corresponding textboxes and combobox have no accessible name. The identification input has `name="id_number"`, an empty ID, and no `aria-label`; its visible caption is not exposed as its accessible label. Semantic label lookup could not identify that control; the test filled it using its input name.

Functional control: submitting without the identification number correctly displayed `N° de pièce de la personne qui retire`; providing the synthetic ID completed delivery. The defect concerns accessible labeling rather than missing business validation.

Impact: assistive-technology users cannot reliably identify essential delivery controls.

### TR-04 — Conditional required fields are not disclosed before submission

**Severity:** Low · **Screens:** Configuration → Personnels navigants; Communication → Listes de diffusion

Example A:

1. Start a new crew record with the default Chauffeur role.
2. Fill the starred name and telephone fields, leaving Permis blank.
3. Submit.

Actual: `Permis obligatoire pour un chauffeur` appears. Permis has no required asterisk or advance explanation, although the selected role makes it mandatory.

Example B:

1. Open the default new distribution-list form and submit empty.

Actual: alongside code/label errors, `Contacts (manuelle)` displays `Ce champ est requis`, although the field is not marked required.

Expected: dynamically mark applicable fields as required, or explain the condition beside the field. Preserve the existing server validation.

## Additional observed recovery issue

### TR-05 — Failed form fetch leaves an indefinite “Chargement…” state

**Severity:** Medium · **Screen:** Configuration → Types de colis et bagages  
**Reproduction confidence:** observed once; the underlying fetch failure was not reproduced deterministically.

Sequence:

1. Open Types de colis et bagages and choose Nouveau.
2. The form did not open; the page remained at `Chargement…` across subsequent inspections.
3. Console evidence reported:

```text
TypeError: Failed to fetch
    at openSheet (.../static/ui/ui.js...)
```

No visible error, retry, or close control appeared for the failed loading state. Reloading the page allowed Nouveau to open normally, and subsequent creation succeeded.

Expected recovery: end the loading state, explain that the form could not load, and offer retry/dismiss controls.

The cause of the failed request is unknown; it could be connectivity, server availability, or another process. This report does not classify that underlying failure as a proven backend bug. The observed UI recovery behavior is the concern.

## Executed connected workflows

| Workflow | Result |
| --- | --- |
| Seat-plan creation and visual editing | Created eight seats, converted one seat to an aisle, saved seven seats; list reflected the change. |
| Station, partner, vehicle, crew, route, and fare setup | QA records saved and became available in dependent forms. |
| Vehicle documents | Expiry before issue date rejected; valid dates saved. Four synthetic documents were ultimately registered. |
| Route consistency | Identical departure and arrival rejected. |
| Parcel/baggage price bounds | Maximum below minimum rejected. |
| Partner percentage bounds | 101% rejected; saved rate remained 10%. |
| Trip capacity | Eight sale places on a seven-seat plan rejected with `Maximum 7 places`. |
| Schedule and trip generation | Friday schedule generated trips for 27 November and 4 December; repeat date range identified existing trips to skip. |
| Departure safety | Missing documents produced a non-compliant check. Server refused the confirmed start action. Explicitly rechecking valid documents and saving a new compliant check permitted start. |
| Reservation | Succeeded after opening a QA cash session. |
| Ticket sale | 1,000 XAF underpayment rejected; 5,000 XAF sale succeeded and updated seat/session totals. |
| Change trip | Unpaid reservation moved to the later trip and retained reserved status. |
| Cancel unpaid reservation | Reason recorded; status changed to Annulé. |
| Start and arrive | Paid ticket became Embarqué; arrival made baggage withdrawable and parcel receivable. |
| Baggage | Registered, loaded, arrived, and handed over. Missing claimant ID rejected. |
| Parcel | Four-step registration, dispatch, receipt, and delivery completed. Empty dispatch selection rejected. Receipt quantities had to sum to the declared count. Missing delivery ID rejected. |
| Cash session and expense | Zero-float session opened. A synthetic 1,000 XAF expense was created as draft and validated. Negative expense rejected. |
| Loyalty | Customer creation succeeded; phone normalized to +237 format and initial points were zero. |
| SMS | Disabled-trigger QA template saved; empty-message submission and empty-list validation rejected invalid input. No SMS sent. |
| Search/filter regression | Station search isolated QADEP; saving its edit preserved the filter, unlike the prior Administration currency finding. |
| Report dates | Future-day receipts returned no rows; test-day filter returned three receipts totalling 9,000 XAF. |

## All 51 screens — coverage inventory

“Inspected” means the screen and listed forms were opened; it does not mean all actions on that screen passed. “Executed” refers only to the checks stated here and above.

| # | Screen | Coverage |
| --- | --- | --- |
| 1 | Tableau de bord | Initial empty state and final populated counts, revenue, trip, and pending explanation inspected. |
| 2 | Paramétrage | Numbering, loyalty, accounting, cash, cancellation, and pricing sections inspected; settings not changed. |
| 3 | Plans des bus | Creation and visual plan edit/save executed. |
| 4 | Stations | Two created; search and edit/filter persistence executed. |
| 5 | Partenaires | Creation and percentage-bound validation executed. |
| 6 | Véhicules | Creation with owner and seating plan executed. |
| 7 | Documents | Creation and date-order validation executed. |
| 8 | Pannes | Creation form and missing-field validation inspected; no breakdown saved. |
| 9 | Personnels navigants | Driver creation and conditional licence validation executed. |
| 10 | Catégories tarifaires | Existing Classique category and creation form inspected. |
| 11 | Natures des colis | Creation executed. |
| 12 | Types de colis et bagages | Creation and min/max validation executed; loading issue observed. |
| 13 | Trajets | Creation and same-station rejection executed. |
| 14 | Tarification | 5,000 XAF QA fare created; routing defaults inspected. |
| 15 | Commissions | Creation/matching-rule form inspected. No extra commission rule saved. |
| 16 | Frais de route | Matching-rule and amount form inspected. No route-expense rule saved. |
| 17 | Types d'opération | Existing types and creation form inspected. |
| 18 | Planification | Schedule creation and trip generation executed. |
| 19 | Voyages | Detail, generation, capacity rejection, start, and arrival executed; action menu inspected. |
| 20 | Contrôle avant départ | Non-compliant and compliant checks saved; start guard executed. |
| 21 | Vente de billets | Reservation, underpayment rejection, sale, session errors, and mobile layout tested. |
| 22 | Billets | Paid/reserved records and receipt inspected; trip change and unpaid cancellation executed. |
| 23 | Fidélité | Customer creation executed; points/cadeau columns inspected. |
| 24 | Bagages | Registration and loading executed. |
| 25 | Retrait des bagages | Arrival gating, identity requirement, and handover executed. |
| 26 | Colis | Four-step registration and mobile form inspected/executed. |
| 27 | Expédition | Empty selection rejection and dispatch executed. |
| 28 | Réception | Arrival gating, quantity reconciliation, and receipt executed. |
| 29 | Livraison | Identity requirement and delivery executed; labeling defect found. |
| 30 | Ma caisse | No-account and closed-account states inspected; session opening and receipt totals executed/verified. Closure not performed by this test. |
| 31 | Journaux de vente | Register, detail, and transaction journal preview inspected; balance inconsistency found. |
| 32 | Demandes d'explication | Empty and populated lists and new form inspected. No request or response submitted by this test. |
| 33 | Opérations | Draft expense, negative-amount rejection, and validation executed. |
| 34 | Caisses et banques | QA ledger creation and administrator manager assignment executed. |
| 35 | Banques | Empty state and bank/Mobile Money form inspected; no bank account created. |
| 36 | Envoi de SMS | Provider warning, fields, and empty-message validation inspected. No send. |
| 37 | Historique SMS | Empty queue/history inspected. |
| 38 | SMS prédéfinis | Default templates inspected; disabled-trigger QA template created. |
| 39 | Listes de diffusion | Creation form and required-field validation inspected. |
| 40 | Compte SMS | Zero balance, unconfigured provider, recharge controls, and history inspected. No credentials/recharge changed. |
| 41 | Statistique — Voyages | Completed QA trip, occupancy, and 9,000 XAF receipts inspected. |
| 42 | Statistique — Billets | Two ticket records, 10,000 XAF face value, and 5,000 XAF collected inspected before reservation cancellation. |
| 43 | Statistique — Bagages | One withdrawn baggage record and 2,000 XAF inspected. |
| 44 | Statistique — Colisage | One delivered parcel and 2,000 XAF inspected. |
| 45 | Statistique — Recettes | 9,000 XAF total, date filtering, and attempted CSV export. |
| 46 | Statistique — Dépenses | Expense groups inspected; later shortage entry identified separately. |
| 47 | Statistique — Flux de trésorerie | Receipts, outflows, and balance inspected after externally initiated closure. |
| 48 | Statistique — Journaux de vente | Open/closed session summary inspected; externally initiated change noted. |
| 49 | État récapitulatif | One receipt day totalling 9,000 XAF inspected. Alternative grouping choices not exhaustively tested. |
| 50 | Analyse financière | 9,000 gross, 900 company share, and 8,100 partner share inspected against the configured 10% rate. |
| 51 | État fiscal | Ticket, baggage, and parcel rows totalling 9,000 XAF at the configured zero VAT inspected. |

## Responsive checks

At 390 × 844, the ticket-sales workspace stacked its sections without document overflow (`scrollWidth = 390`). The parcel wizard's first step and footer controls fit the same viewport. The original viewport was restored. These are representative checks, not a complete responsive/device matrix.

## Export and concurrent-state limitations

**CSV blocker:** clicking Exporter (CSV) on the test-day receipts report navigated to its `fmt=csv` URL, but Chrome displayed `ERR_BLOCKED_BY_CLIENT`. The download and file contents remain unverified. This is not attributed to the application without additional evidence. Print/PDF output was not verified.

**Unattributed cash change:** this test opened SESS001/26 and validated only EXP-0001 (1,000 XAF). Later, the UI showed SESS001/26 closed at 10:47 with 8,000 XAF theoretical, zero counted, an automatically associated EXP-0002 shortage of 8,000 XAF, DEM001/26, and a new open SESS002/26. Those closure/reopening actions were not performed by this test. A clarification was requested about concurrent changes; no answer had arrived when this report was prepared. They must not be presented as a reproduced automatic-closure bug. The later expense total of 9,000 XAF consists of the QA expense plus the shortage, rather than a demonstrated report arithmetic error.

No cash session was closed or reopened by this test after that observation. The final dashboard showed one open session and the explanation request.

## Remaining unverified functionality

- Different user roles, cross-agency isolation, authorization bypasses, concurrent seat contention, and simultaneous submissions.
- Real cash handling, bank transfers, Mobile Money provider processing, actual refunds, provider callbacks, and physical cash reconciliation. QA entries were local application records; no external funds were transferred.
- Agent-controlled cash closing, counted denominations, close/clôture/reopen rules, explanation response/classification, and tolerance boundaries.
- Return tickets and return-leg assignment; free tickets, paying reservation balances, change of fare/class, post-departure cancellation/refund penalties, transshipment, late/non-parting controls, and unpaid-seat release limits.
- Vehicle breakdown resolution, inactive/expired assets across every workflow, automatic road expenses, commission priority conflicts, and schedule conflict handling.
- Loyalty accrual/redemption thresholds, multi-item baggage/parcel pricing, all weight units, loss/damage cases, home delivery, and payment-on-arrival collection.
- Live SMS, gateways, recharge accounting, automatic triggers, full mailing-list generation, GSM/Unicode segmentation, attachment uploads, print labels/manifests, CSV contents, and rendered documents.
- Bulk operations, permanent deletion, full pagination, all sort combinations, full accessibility testing, browser compatibility, and sustained performance/load.

These are explicit coverage limits. Visiting every navigation screen is not equivalent to exhaustively testing every functionality.

## QA records retained

No cleanup deletion was performed. The following identifiable records remain for reproduction:

| Type | Record / state |
| --- | --- |
| Seating plan | QAPLAN — QA Test Bus Plan, seven seats |
| Stations | QADEP — QA Departure; QAARR — QA Arrival |
| Partner | QAPART — QA Test Partner, 10% retained |
| Vehicle | QA-TEST-001 |
| Documents | Four synthetic records: Assurance, Carte grise, Visite technique, Carte bleue, valid through 27 November 2027 |
| Driver | QA TEST DRIVER, fictional licence QA-TEST-LICENCE |
| Route | QAROUTE — QA Departure to Arrival, 100 km |
| Parcel/baggage type | QATYPE — QA Test Parcel Baggage, range 2,000–10,000 XAF |
| Content nature | QANATURE — QA Test Contents |
| Fare | QAROUTE / QA Arrival / Classique / one-way, 5,000 XAF, zero VAT/transit |
| Schedule | Friday 18:00–20:00, QA route/vehicle/driver |
| Trips | SIEGE0001/26 — 4 December, waiting; SIEGE0002/26 — 27 November, arrived |
| Cash ledger | QACASH — QA Test Ticket Cash |
| Session created by test | SESS001/26; subsequently closed outside the test actions |
| Tickets | SIEGE00001/26 — unpaid reservation moved then cancelled; SIEGE00002/26 — 5,000 XAF, embarked |
| Baggage | SIEGE00001/26 — 2,000 XAF, withdrawn |
| Parcel | SIEGE00001/26 — 2,000 XAF, delivered |
| Expense | EXP-0001 — QA Test Expense - synthetic, 1,000 XAF, validated |
| SMS template | QASMS — QA Test SMS Template, trigger disabled; no send |
| Loyalty customer | CLT-000001 — QA TEST LOYALTY CUSTOMER, zero points |

Fictional contact/identity inputs were used. No SMS was sent, no files uploaded, and no real bank or Mobile Money account configured. The earlier Administration QA agency was reused where it appeared as an available choice. The app was left on the Transport dashboard with the normal desktop viewport restored.

## Recommended follow-up

Fix TR-01 and TR-02 first, then accessible labeling and conditional-required indicators. Add failure recovery to form loading. Re-run these cases in an isolated dataset, complete the unverified money/role/concurrency paths, and validate exports in a browser that permits the downloads before release approval.
