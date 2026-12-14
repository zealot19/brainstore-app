# Amour Mezam — one simulated business week

**Result:** substantial daily work completed across all five main modules. This is **not a completely successful operational close**: destination baggage withdrawal remains blocked, one payroll accounting entry remains draft, and overlapping SQLite writes caused two HTTP 500 responses.

The company is available at **http://127.0.0.1:8780/** in an isolated local database. It was created through the institution console alongside the cloned MOGHAMO companies. The original app database was not modified. Douala and Bamenda are the two operational branches; the initial, unused SIEGE headquarters record is retained. All people, identity references, stock, funds and transactions in Amour Mezam are fictional. **No product code was changed.**

## What “one week” means

The exercise covers **14–20 December 2026**, using a clock in separate QA settings. Seven business days were compressed into this session; this was not seven elapsed days of uptime or observation. A day’s transactions also run in compressed order rather than reproducing every hour of a working shift. Monthly December payroll was deliberately included as a workflow exercise; statutory calculations were not independently certified, and the December period remains open because the simulated week ends before month-end.

Every one of the **19 staff accounts authenticated in the real browser on each of the seven simulated dates**. The closing audit independently checks their Chrome user sessions, HR links and daily tasks. Browser journeys covered each account’s workspace and calendar; targeted browser work also covered institution creation, mandatory administrator password change, employee leave submission, company rules, management dashboards, a private payslip, the baggage gap and an Amour HTML ticket/PDF. Repeated daily transactions were driven through authenticated Django HTTP requests with **CSRF enforcement**, normal permissions, middleware, forms and view handlers. They were not all typed manually into browser forms. Read-only database reconciliation verified the outcomes separately.

Opening stock/funds, reference data, contracts and 14 planned trips were prepared before daily operation. This is synthetic opening data, not an audited opening accounting journal. Existing operational profile presets were used with explicit branch and treasury assignments. Only the IT account is a superuser; no destination employee was granted the origin branch to conceal a workflow failure.

## Employees and assigned roles

[Download the login details for all 19 users](Amour-Mezam-Login-Details.txt).

All accounts use the **test-only password `AmourWeek2026!`**. The initial IT administrator changed its temporary password through the first-login screen. The roles below apply only to this simulation.

| Account | Fictional employee | Responsibility | Branch access | Profile |
|---|---|---|---|---|
| `am.admin` | ADMIN Amour | Administrateur informatique | BDA, DLA | ADMINISTRATEUR |
| `am.direction` | NFOR Grace | Directrice générale | BDA, DLA | DIRECTION |
| `am.manager.dla` | FOTSO Marc | Chef d’agence Douala | DLA | CHEF D'AGENCE |
| `am.manager.bda` | FON Alice | Chef d’agence Bamenda | BDA | CHEF D'AGENCE |
| `am.ticket.dla` | MBOG Jean | Agent billetterie Douala | DLA | GUICHETIER |
| `am.ticket.bda` | NCHU Rose | Agent billetterie Bamenda | BDA | GUICHETIER |
| `am.cashier` | TAMBE Paul | Caissier central | BDA, DLA | CAISSIER CENTRAL |
| `am.dispatch` | NJOY Eric | Responsable exploitation | BDA, DLA | EXPLOITATION |
| `am.parcel.dla` | ESSOMBA Anne | Agent colis Douala | DLA | AGENT COLIS |
| `am.parcel.bda` | AKUM Peter | Agent colis Bamenda | BDA | AGENT COLIS |
| `am.sales` | KAMGA Lise | Commerciale boutique | DLA | COMMERCIAL |
| `am.buyer` | FOMBA Daniel | Acheteur | DLA | ACHETEUR |
| `am.store` | MUSA Ibrahim | Magasinier | DLA | MAGASINIER |
| `am.hr` | NGONO Estelle | Responsable RH | BDA, DLA | RESPONSABLE RH |
| `am.accountant` | TCHOU Alain | Comptable | BDA, DLA | COMPTABLE |
| `am.finance` | FONCHA Mary | Responsable financière | BDA, DLA | RESPONSABLE FINANCIER |
| `am.employee` | NANA Claire | Employée administrative | DLA | EMPLOYE |
| `am.driver.dla` | MBARGA Simon | Chauffeur Douala | DLA | EMPLOYE |
| `am.driver.bda` | NDI Samuel | Chauffeur Bamenda | BDA | EMPLOYE |

[Exact effective privileges](staff-roster.json) are retained for each account. Ordinary employees and drivers have their own personal workspace, leave and payslip access rather than broad HR or financial access. Driver reference records were assigned to trips; a specialized driver operations portal was not claimed.

## The seven working days

| Date | Activities and outcome |
|---|---|
| Mon 14 | Company onboarding; accounts/contracts; staff logins/tasks; counters; tickets and reservations; baggage; manager vehicle documents; dispatch/arrival; purchasing, POS, counting and independent settlement. The employee submitted leave in the browser. Two intended parcels were not created because the initial test payload used invalid option codes. |
| Tue 15 | Repeated role routines, two departures and parcel shipping/reception. Partial handovers were correctly refused while the company’s partial-withdrawal option was disabled. The administrator enabled the option through the app. |
| Wed 16 | Repeated daily operation; prior-day parcels completed after configuration; damaged-stock withdrawal. One receiving counter had not yet opened when the first bus’s parcel was handed over; its later collection succeeded. |
| Thu 17 | Both destination counters were opened first; partial deliveries succeeded. Destination baggage withdrawal returned 404 for both branch-only receiving clerks. Overlapping browser/HTTP writes produced two SQLite lock errors, affecting one ticket sale and one counter close. |
| Fri 18 | Continued operations and payroll simulation. The previous counter close was not yet completed, so its expired session correctly blocked a parcel collection. The cashier closed that session; collection carried into the following day. No payment was silently duplicated. |
| Sat 19 | HR approved the leave and recomputed payroll; direction approved 19 slips; accounting generated payment drafts; finance paid the salary batch and an available-funds payment. One further payment was refused for insufficient central cash. Employees opened their own slips. |
| Sun 20 | Daily operations completed; all remaining parcels and counters settled. Finance transferred 3,000,000 XAF from bank to central cash and released the remaining approved payment; paid all seven supplier invoices. Accountant imported ten batches and reviewed reports/CSV. IT queued five module backups, completed by the local worker. Final audit and browser checks preserved the remaining gaps. |

The SQLite failures are retained rather than rerunning a sale after the bus had departed. Consequently the week contains **41 paid/boarded passengers**, one fewer than the planned 42. Repeated test-driver attempts are retained separately from completed business transactions.

## Verified results

Amounts are XAF; records represent local application operations, not real bank transfers.

| Area | Closing result |
|---|---|
| Staff | 19 users, 19 linked employment contracts; all 19 logged into the browser on all seven dates. **133 personal tasks completed**. |
| Trips and tickets | **14 trips ARRIVED**; **55 ticket records**: 41 BOARDED and 14 unpaid reservations ending NO_SHOW. Ticket collections **287,000**. |
| Baggage | 14 registered/loaded/arrived; **14,000** collected. **All 14 remain awaiting withdrawal**; destination access is the blocker below. |
| Parcels | **12 DELIVERED**, 24 partial handovers. **24,000 expected and 24,000 collected**: the second handover did not charge the parcel again. No parcel remains in transit or awaiting collection. |
| Counters | **31 SETTLED sessions**, zero open sessions and **zero cash discrepancies**. The session count reflects the day-one replay and the carried session. |
| Commerce | Seven supplier invoices and seven POS sales; seven shop days closed; seven supplier settlements. **Zero remaining customer/supplier balances** on these invoices. Sales HT **203,000**, sales TTC **242,081**; purchases TTC **225,386**. |
| Stock | **106 filters** = 100 opening + 21 purchased − 14 sold − 1 damaged. |
| HR and payroll | One approved day of employee leave; **19 validated payslips, all PAID**, net total **5,639,198**. Three validated payroll payment records total **7,630,904**, including deductions/employer payments. |
| Accounting | Ten imports: **nine VALIDATED, one PARTIAL**. **38 validated entries and one DRAFT**. Validated debits = credits = **19,589,276**. The balanced draft of **886,466** is excluded from those validated totals. |
| Administration | Five backup jobs SUCCEEDED and five module data backups DONE. Restore was not exercised. Company-specific HTML ticket saved and its real-data PDF rendered. |
| Collaboration | One internal employee-to-HR message recorded. Personal leave and payslip workflows worked without broad HR rights. |

Treasury balances at audit: **BANK 41,135,416; CENTRAL 2,333,294; SHOP 242,081; all four operational counters zero.** No treasury has a negative balance. Opening balances were fixtures, so these operating balances are not claimed to reconcile to a complete opening general ledger.

## Confirmed issues and gaps

### AM-01 — High: destination baggage withdrawal is inaccessible

The Bamenda receiving clerk has `BOOKING.bagages.read` and `.withdraw`, but only Bamenda branch access. After a Douala–Bamenda trip arrives, the baggage remains stored against the origin branch. The withdrawal list cannot find the arriving baggage, and the withdrawal POST returns **404**. The reverse-direction clerk encountered the same problem.

The browser reproduced this with baggage **DLA00007/26**: the Bamenda clerk’s search showed “Aucun bagage trouvé”, although the audit confirms the bag is ARRIVED for a trip terminating at Bamenda. The existing parcel journey admits destination access and completed successfully; the baggage handlers still use origin scope. No role scope was widened and no fix was applied.

Evidence: [destination search](07-destination-baggage-missing.png), [manager dashboard with 14 awaiting withdrawal](04-director-transport.png), the day-four requests in [HTTP evidence](http-events.json), and [closing audit](closing-audit.json). Relevant handlers: `apps/courier/views.py` (`bag_lookup`, `bag_withdraw`).

### AM-02 — High for this SQLite deployment: concurrent activity can return HTTP 500

On day four, browser account activity overlapped with authenticated transaction requests. SQLite raised **`OperationalError: database is locked`** during a ticket sale and a parcel-counter close. This was overlapping local activity, not a dedicated load test; it demonstrates a limitation of this SQLite QA configuration and does not establish that PostgreSQL has the same behavior.

The ticket transaction did not persist, leaving 41 paid tickets instead of 42. The counter was later counted/closed/settled through the normal request workflow. Final reconciliation found zero cash gaps and no duplicate parcel charge. Later transaction runs were sequenced with browser runs to continue testing; that is a test-execution adjustment, not a product fix. The local full traces remain in `erp/var/amour-mezam-week/day-4.log`.

Evidence: day-four failures in [HTTP evidence](http-events.json) and the final ticket/session counts in [closing audit](closing-audit.json). Simultaneous real-company usage needs a separate concurrency run on the intended deployment database before sign-off.

### AM-03 — Medium: default payroll tax posting conflicts with the PAIE journal rule

Importing the paid payroll tax expense produced draft entry **00036/2026**, amount **886,466**: debit **6412**, credit **5711**. The PAIE journal refuses validation with **“Le journal PAIE doit mouvementer un compte 42 / 43 / 44 / 66.”** The payment was paid in treasury, but its accounting batch remains PARTIAL and the entry remains DRAFT.

This is a default mapping/journal consistency gap to review, not a claim that a balanced entry is necessarily correct accounting. No account mapping or journal rule was altered to force validation.

Evidence: [partial batch](05-accounting-partial-batch.png), `accounting_partial_reports` in [closing audit](closing-audit.json), and [trial-balance CSV](trial-balance.csv). Both trial balances include validated entries only and exclude this draft. The [week-only export](trial-balance-week.csv), ending 20 December, has movement debits = credits = **10,679,372**. The [full-December export](trial-balance.csv) has movement debits = credits = **19,589,276**, matching the audited validated ledger. Monthly source imports post **8,909,904** on 31 December; this date difference explains the two totals and is not a missing export transaction. CSV files retain the app’s original CRLF line endings.

## Controls that worked

- Missing/invalid vehicle paperwork prevented departure until valid documents were recorded.
- Destination-only parcel clerks received and delivered incoming parcels after arrival; no origin-branch grant was required.
- Partial handovers required explicit company configuration, collected the arrival charge once, and recorded each recipient handover.
- Missing/expired counter sessions refused collection. Counts, handovers and independent settlement finished with no cash gap.
- Employee payroll administration and user administration returned 403; another employee’s payslip returned 404; another company’s ticket returned 404. The buyer could not release payroll funds.
- Payroll preparation, approval and payment used different people. An underfunded payment was refused; finance subsequently funded the account with an ordinary transfer before release.
- A repeated accounting source import was rejected. Backup jobs completed independently of their browser/HTTP queue requests.

## Coverage and limits

This is a connected company-week exercise across **Administration, Booking, Business, HR/Payroll and Accounting**, plus personal workspace. It does not claim exhaustive testing of every screen and feature. Examples left outside this run: refunds/credit notes, open-return changes, manufacturing/subscription billing, foreign currencies, all fleet incidents and interventions, full bank reconciliation, all import formats, payroll loan recovery, year-end closure, backup restore/disaster recovery, upgrade/licence purchase flows, offline synchronization and external provider delivery.

External email/SMS delivery, physical printers and actual bank transfers were not used. No external mail account was configured for Amour; the collaboration message was between fictional local users. Normal production settings/database were untouched. No application tests were added or product files edited; a hash comparison of the captured `apps/` and `config/` files reports **no changes**. Django system checks passed.

[HTTP evidence](http-events.json) retains **1,317 requests and model checks across all attempts**, including setup mistakes and correct configuration/funds refusals. Its 28 non-passing expected-status checks are **not 28 confirmed product defects**. The seven latest daily summaries, all business outcomes and the remaining negative close checks are in [closing audit](closing-audit.json). [Browser journey notes](browser-journeys.json) cover days two to seven, including one interrupted browser-driver attempt; the independent user-session audit proves all 19 browser logins on all seven dates.

## Inspect or reproduce

Use `am.direction` to inspect management results, `am.employee` for private leave/payslip access, `am.parcel.bda` for the destination baggage gap, or `am.accountant` for the partial batch, at **http://127.0.0.1:8780/**. Password: **`AmourWeek2026!`**, test-only.

The retained database and runtime logs are in `erp/var/amour-mezam-week/`. If the local server is stopped, run from `erp/`:

```sh
PYTHONPATH=var/amour-mezam-week .venv/bin/python manage.py runserver 127.0.0.1:8780 --noreload --settings=amour_settings
```

[QA settings example](qa_settings.example.py), [reference/staff setup](setup_company.py), [daily driver](run_day.py), [closing driver](close_week.py), [browser driver](browser_staff.js), and [read-only audit](audit_week.py) record the method. The scripts are a record of an interactive exercise whose driver was corrected during execution; they are not an exact deterministic replay of every failed attempt. Do not rerun daily transaction scripts against an already completed company; start a new isolated database for a new exercise. The audit script is read-only apart from writing its report.

Source baseline: `cd5a041`. Setup checkpoint: `ea0d39d`; seven-day journeys: `624af29`. Results and findings are committed separately after this report.
