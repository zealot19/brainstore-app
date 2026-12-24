# MOGHAMO company simulation — test results

**Latest follow-up:** the [11 December role-onboarding retest](retest-2026-12-11/README.md) resolved the remaining existing-profile gap. The six other original findings passed the earlier retest linked below.

**Follow-up:** the [7 December retest of current source](retest-2026-12-07/README.md) found six original findings resolved and role onboarding partially resolved. The report below preserves the original simulation results.

Tested 6–7 December 2026, using a compressed business shift and December payroll. **Testing only: no product fixes were made by this test run.**

**Assessment: the app supports substantial daily business activity, but this simulation does not support an unrestricted company rollout.** Cross-branch parcel reception failed, and purchasing/payroll payment controls allowed transactions that conflict with the intended separation of duties or available funds. Seven findings are documented below, including configuration and missing-workflow gaps.

## Test company and method

MOGHAMO has Douala and Yaoundé branches, a Douala–Yaoundé transport route, a parts shop/warehouse, HR, accounting and finance. Fifteen distinct accounts were assigned operational roles. Each account actually authenticated in the browser; the closing database audit independently confirms successful logins for all 15. Only the IT account is a superuser.

Normal transactions were entered through the browser: tickets, parcels, fleet documents, purchasing, stock, sales, collections, leave, a new employee contract, payroll, payment approvals, bank reconciliation and accounting imports. Synthetic opening stock, reference data, contracts and bank balances were prepared beforehand. Role provisioning used the existing application privilege service. A local worker processed backups queued through the browser. Read-only database checks verified the resulting records.

The company uses a separate SQLite database and separate files in `var/moghamo-simulation/`. The normal app database was not used for these transactions. External email and SMS delivery were disabled; no real customer or employee was contacted. Internal messaging was exercised locally.

Review the running simulation at [the local MOGHAMO app](http://127.0.0.1:8767/). All listed accounts use the **test-only password `MoghamoTest2026!`**. This instance contains deliberate failed-control test results, including a negative cash balance.

## Every account's working day

| Account | Role and scope | Browser work and observed result |
|---|---|---|
| `it.admin` | IT administrator; all modules | Reviewed user administration, prepared role configuration, queued module backups; five completed after the worker ran. Tested SMS credit rejection. |
| `direction` | General manager; Douala and Yaoundé | Approved three payslips, reviewed commercial/transport/HR closing dashboards. Its attempt to pay the payroll it approved was correctly blocked. |
| `manager.douala` | Branch manager; Douala | Registered four current vehicle documents, enabling the dispatch control to pass. |
| `guichet.douala` | Ticket agent; Douala | Opened G01, sold a paid ticket, reserved another seat, printed the receipt, counted 6,000 XAF and handed it to central cash. Date-filter navigation initially broke seat selection; refresh allowed continuation. |
| `caissier.douala` | Central cashier; Douala | Reviewed the closed sales journal and settled SESS001/26: 6,000 XAF theoretical and counted, zero discrepancy. |
| `exploitation` | Dispatcher; both branches | Confirmed missing-document departure refusal; repeated control after documents were entered, then departed and marked the trip arrived. Departure was possible without named crew. |
| `colis.douala` | Sending parcel clerk; Douala | Opened the parcel counter, registered a 2,000 XAF pay-on-arrival parcel and loaded it on the trip. |
| `colis.yaounde` | Receiving parcel clerk; Yaoundé | Opened the receiving counter and attempted receipt after arrival. The incoming parcel was absent; receipt, delivery and collection could not continue. |
| `commercial` | Sales/POS employee; Douala | Created a credit invoice, collected 10,000 XAF, made a separate cash POS sale and closed the shop day. |
| `achats` | Buyer; Douala | Created purchase order → delivery → supplier invoice. Entered a 500 XAF bank advance despite lacking standalone settlement privileges and bank management assignment. |
| `magasinier` | Storekeeper; Douala | Reviewed opening stock and withdrew two damaged filters. Subsequent purchasing and sales moved stock as expected. |
| `rh.manager` | HR manager; both branches | Created a person, job and contract, approved two days' leave, simulated three payslips and opened the employee's internal request. |
| `comptable` | Accountant; both branches | Generated salary/tax/CNPS payment drafts; imported eight accounting batches, validated 12 entries and reviewed the trial balance. Repeating an import was rejected. |
| `finance.manager` | Finance manager; both branches | Paid the separately approved salary batch, posted a supplier payment and reconciled a bank statement. An underfunded payroll-tax payment posted with a warning. |
| `employe` | Ordinary employee; Douala | Opened personal profile, created/completed a calendar task and sent an internal HR request. Broad HR/payroll screens correctly returned 403; no own-payslip/leave-request portal was available. |

Role restrictions were kept during the failed receiving-clerk scenario. Giving that clerk access to the sending branch would conceal the operational failure and was not done.

## Company outputs

All amounts below are XAF. These are recorded application results, not real bank transfers or certified payroll calculations.

| Activity | Result |
|---|---|
| Transport trip | DLA–YDE, vehicle LT 123 AA, trip BAF0001/26, marked arrived. The BAF prefix came from the starting fixture before branch renaming. |
| Paid passenger | Ticket DLA00001/26, seat 1, 6,000 fare; 10,000 received and 4,000 change. Final status BOARDED. |
| Unpaid reservation | Ticket DLA00002/26, seat 2; final status NO_SHOW. No second fare collected. |
| Ticket cash closing | SESS001/26 SETTLED; 6,000 counted, zero gap; 6,000 transferred to CC. |
| Parcel | DLA00001/26, 5 kg, declared value 50,000, freight 2,000 on arrival. Still SHIPPED because destination receipt is blocked; freight uncollected. |
| Supplier chain | BC001/2026 → BL001/2026 → purchase INV-001, total 54,113. Advance 500 plus finance payment 10,000; payable **43,613**. |
| Customer credit sale | Sales INV-001, total 34,873; collection 10,000; receivable **24,873**. |
| Retail sale | Sales INV-002, paid 17,291; 20,000 received and 2,709 change. |
| Shop cash | **27,291**, matching customer collection plus retail receipt. POS day closed. |
| Filter stock | 10 opening − 2 damaged + 5 purchased − 2 invoiced − 1 retail = **10 filters**. Oil remains 10 units; total stock value **121,000**. |
| Commercial bank BQ-BIZ | 10,000,000 opening − 500 − 10,000 = **9,989,500**. The 10,000 payment was matched to an imported statement line. |
| Payroll | Three validated payslips, all settlement status PAID. Gross **1,528,914**; deductions **266,824**; net **1,262,090**; employer charges **234,275**. |
| Payroll bank BQ01 | 10,000,000 opening − 1,262,090 = **8,737,910**. |
| Payroll taxes | 241,463 payment validated from initially empty CC; central cash after ticket handover is **−235,463**. This is a failed funds-control test, not a successful cash close. |
| CNPS | **259,636 remains DRAFT**, intentionally not released after the underfunded-payment result. |
| Accounting | Eight VALIDATED import batches, 12 VALIDATED entries; total movement debits = credits = **3,537,810**. |
| Backups | Administration, Booking, Business, HR/Payroll and Accounting data backups all DONE. Restore was not exercised. |
| Collaboration | Employee task DONE; internal message delivered and opened by HR, with a recorded read timestamp. |

The salary approval/payment separation worked: the director who approved the slips could not validate their payment; a separate finance account could. Missing vehicle documents also prevented departure. These are useful controls already present.

## Findings and what is lacking

### MOG-01 — High: role onboarding needs operational presets

After activating the modules, several bundled profiles did not provide usable operational rights: the initial cashier and parcel-clerk profiles had no effective grants, while other roles were incomplete. Explicit MOGHAMO profiles were configured through the existing privilege service to continue the simulation. This is a provisioning/configuration gap; it is distinct from the application ignoring an explicitly granted right. A company needs documented role templates, branch assignments and a permission preview before staff start work.

Evidence: [initial user administration](01-it-users.png); initial and final role records are retained in the simulation data. Final effective grants are in [closing-audit.json](closing-audit.json).

### MOG-02 — High: ticket date navigation can leave seat controls inactive

As the ticket agent, changing the day through the in-page filter displayed the trip and available seats, but clicking seat 1 did not select it, obtain a hold or enable checkout. A full page navigation restored operation. The observed behavior is consistent with the page's handlers not being rebound after partial navigation. No fix was applied.

Impact: a normal ticket seller can get stuck on a visible, apparently available seat map. Evidence: [inactive ticket controls](02-ticket-filter-blocker.png), followed by [successful receipt after refresh](03-ticket-receipt.png).

### MOG-03 — Medium: departure did not require assigned crew

Missing vehicle documents correctly blocked the trip. After four valid documents were entered and control was marked compliant, the dispatcher could depart with crew still unspecified. For a company that requires a named driver and crew, this is a missing dispatch policy/control. It is not presented as proof of a legal violation.

Evidence: [initial refusal](05-dispatch-blocked.png), [vehicle documents](06-manager-documents.png), and the recorded trip in the closing audit.

### MOG-04 — High: receiving branch cannot process an incoming parcel

The Douala clerk created and shipped a parcel addressed to the Yaoundé station on the trip. After the trip was marked ARRIVED, the Yaoundé-only receiving clerk's reception screen remained empty. The parcel's stored branch is the origin, and the receiving screen applies origin-branch scope rather than admitting the destination branch's incoming parcel.

Impact: the destination cannot acknowledge receipt, deliver to the recipient or collect the 2,000 XAF arrival charge. The parcel remains SHIPPED. Evidence: [registered parcel](04-parcel-registered.png), [empty Yaoundé reception](07-yaounde-reception-empty.png), and parcel/trip records in [closing-audit.json](closing-audit.json).

### MOG-05 — High: invoice advance bypasses intended payment separation

The buyer had purchase-document rights, no `BUSINESS.reglements` grants and no management assignment on BQ-BIZ. Entering a 500 XAF advance on the supplier invoice nevertheless created a bank expense and reduced the bank balance.

Impact: the intended separation between purchasing and releasing funds is incomplete. The product may currently treat an advance as implicit in invoice creation; the company needs an explicit policy and consistent authorization across both payment routes. Evidence: [supplier invoice](09-supplier-invoice.png), final buyer grants and the buyer-created advance operation in the closing audit.

### MOG-06 — High: payroll payment allows insufficient funds

Finance validated payroll taxes of 241,463 from CC when its balance was zero. The app posted the expense and displayed an insufficient-balance warning instead of refusing the transaction. The later 6,000 ticket handover left CC at −235,463.

Impact: payroll can create negative physical cash despite a warning. This differs from the hard minimum-balance checks available in the business-payment path. Evidence: [underfunded payment](17-underfunded-payment.png), [closing dashboard](26-director-commercial.png), and the payment/treasury records in the audit. The pending CNPS payment was left in draft.

### MOG-07 — Medium: ordinary employee HR self-service is missing

The ordinary employee could use profile, calendar, contacts and internal messaging. Salary and personnel administration correctly returned 403. The employee navigation offered no dedicated own-payslip or leave-request workflow, so the employee sent an internal request to HR. The user model's HR-person link is also marked as a future link in this tested source.

Impact: HR must handle these routine requests manually unless a separate process exists. Do not solve that by giving every employee broad personnel/payroll read access. Evidence: [employee profile](23-employee-profile.png), [completed calendar task](22-employee-calendar.png), [request received by HR](24-rh-internal-request.png).

## Coverage and limits

All five main modules were used with their relevant employees and managers; ordinary employees were not granted every module. Coverage includes connected working journeys, not every screen, report, error permutation or feature in the product.

- **Administration:** accounts/role provisioning, actual role logins, module data backup queue and completion. Backup restoration, disaster recovery, upgrades and production deployment were not exercised.
- **Booking:** counters, tickets, reservations/no-show, vehicle document control, dispatch/arrival, parcel shipping and attempted destination reception, central journal settlement, management dashboard and an SMS send attempt. SMS was refused with “1 SMS nécessaires, 0 disponibles”; provider delivery is unverified. Baggage, loyalty, cancellations/refunds and all fleet incidents were not covered by this company run.
- **Business:** damaged-stock withdrawal, purchase conversion chain, credit sale, partial receipts/payments, POS, shop close, bank statement matching and closing dashboard. Subscription billing, manufacturing/transformations, credit notes/returns, foreign currencies and all import/export formats were not covered.
- **HR/Payroll:** person/job/contract creation, approved leave, simulation, approval separation, salary payment, tax payment control and draft CNPS. This payroll represents three employees, not all 15 login accounts. A missing CNPS number warning appeared for an existing fixture employee. Rates and statutory filings were not independently certified.
- **Accounting:** module imports, duplicate-source rejection, batch validation and December trial balance. Fiscal-year closure, full statutory statements and opening-ledger completeness were not tested. The two operational bank opening balances were fixture settings, not an audited opening journal. Balanced entries alone do not establish accounting correctness.
- **Personal space:** profile, personal task creation/completion, internal message sending and receiving. Real email delivery, password recovery delivery and external providers were not exercised. Offline/remote synchronization was disabled.

The transport dashboard displayed two “voyageurs” and 2/20 occupancy while stored ticket statuses were one BOARDED and one NO_SHOW. HR still labelled the period “en préparation” and showed full “net à payer” after salary settlement. These labels merit business review before managers treat them as boarded-passenger or outstanding-payment metrics; they were not counted as additional confirmed defects.

Two parcel-counter sessions remain open in this interrupted workflow, and the CNPS payment remains draft. The exercise therefore does **not** claim a completely successful company close.

### Tested source and reproducibility

Other activity changed live workspace files during the test. To keep later results stable, the test switched to a frozen copy of 552 source files while retaining the same isolated database. All 552 frozen files were verified unchanged at closing. Early browser journeys preceded this freeze; this is not a claim that every action used one exact source revision. Eight live files differed from the initial snapshot at the final audit, including business/accounting views, templates, CSS and an existing UI test. This test run did not edit those product files or apply fixes, and its results do not certify subsequent live changes.

Artifacts:

- [Closing audit: roles, login evidence, transactions, balances, entries, backups and source verification](closing-audit.json)
- [Director's commercial closing dashboard](26-director-commercial.png)
- [Director's transport dashboard](27-director-transport.png)
- [Director's HR dashboard](28-director-hr.png)
- [Accountant's trial balance](20-accountant-trial-balance.png)
- [Cashier's settled journal](21-cashier-close.png)
- [Completed backup jobs](25-backup-jobs.png)
- [SMS credit refusal](29-sms-credit-block.png)

The recommended order for a later remediation effort is parcel destination handling and payment authorization/funds controls, then ticket navigation, role onboarding, crew requirements and employee self-service. **No remediation was performed as part of this test.**
