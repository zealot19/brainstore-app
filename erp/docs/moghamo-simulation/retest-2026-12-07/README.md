# MOGHAMO findings retest — 7 December 2026

**Later follow-up:** the [11 December existing-profile completion retest](../retest-2026-12-11/README.md) resolved the remaining MOG-01 gap. The results below preserve the 7 December findings.

**Result: six findings resolved in the tested scenarios; MOG-01 role onboarding is partially resolved. No product fixes were made during this retest.**

This retest used the current workspace source, frozen into an isolated copy of **559 files**, and a separate database copied from the original MOGHAMO simulation. The historical database, report and screenshots were retained. Current source and the frozen test copy still matched at closing.

The current-code test instance is [localhost:8768](http://127.0.0.1:8768/). The earlier instance on port 8767 remains the historical source snapshot and does not show the new implementation. The synthetic accounts retain the test-only password `MoghamoTest2026!`.

## Results by original finding

| Finding | Retest outcome | Evidence |
|---|---|---|
| **MOG-01: incomplete operational roles** | **Partially resolved.** Created ten new templates through the UI and assigned CAISSIER CENTRAL to the cashier, who could then use branch-scoped sales journals. Existing same-name profiles are disabled in the template selector and preserved. The existing COMPTABLE profile still has only four chart-of-accounts privileges versus 43 in the proposed template. Assigning it to the accountant resulted in HTTP 403 for accounting operations. | [Template screen](01-role-templates.png), [accountant access refusal](13-existing-accountant-profile-gap.png), [grant comparison](closing-audit.json) |
| **MOG-02: inactive seat controls after date navigation** | **Resolved.** Changed Today → Tomorrow → Today → Tomorrow without refreshing. Seat clicks acquired holds, selected-seat checkout updated, and the last click made one hold request. Completed a reservation for seat 2; the resulting map showed the named passenger, 19 available seats and 1/5 reservations. | [Selection after navigation](11-seat-after-day-navigation.png), [completed reservation](12-reservation-after-navigation.png) |
| **MOG-03: departure without assigned crew** | **Resolved for the driver requirement.** With a valid vehicle and compliant predeparture check, departure without a driver was refused. Assigned an active driver through trip edit; the same trip then departed successfully. The new driver-required setting was enabled, as its migration defaults it to be. | [Missing-driver refusal](09-driver-required.png), [successful departure](10-driver-assigned-departure.png) |
| **MOG-04: cross-branch parcel reception** | **Resolved.** The same Yaoundé-only clerk could see the original Douala parcel, receive it, deliver it and collect 2,000 XAF. The database now records DELIVERED and COL-YDE balance 2,000. No sending-branch access was granted. The regression suite also verifies an unrelated branch cannot receive the parcel. | [Incoming parcel visible](02-destination-reception.png), [delivered parcel](03-parcel-delivered.png), [closing audit](closing-audit.json) |
| **MOG-05: buyer can pay an invoice advance** | **Resolved for the original missing-payment-privilege case.** The buyer's advance field is read-only and offers no advance treasury. A normal invoice without an advance was created successfully. Separately submitted tampered HTTP requests attempting a 500 XAF advance on both invoice creation and editing returned 422. Bank balance, invoice count, operation count and stock remained unchanged after each rejected request. | [Restricted advance UI](08-buyer-advance-restricted.png), [HTTP request results](advance-http-results.json) |
| **MOG-06: underfunded payroll payment posts anyway** | **Resolved.** Finance's attempted CNPS payment of 259,636 XAF from underfunded CC was refused. It stayed DRAFT with no treasury operation, and CC was unchanged. The accountant then changed the draft to funded BQ01; the separate finance account validated it successfully. BQ01 decreased by exactly 259,636. The automated regression also covers a zero-balance refusal followed by a funded success. | [Hard funds refusal](06-payroll-insufficient-refused.png), [funded approval](07-payroll-funded-approved.png), [closing audit](closing-audit.json) |
| **MOG-07: employee HR self-service absent** | **Resolved after account linkage.** Linked the ordinary employee to MAT0002 using the user editor. Without broad HR permissions, the employee opened their own validated payslip and submitted a two-day leave request, which remained pending HR approval. The general salary screen returned 403; another employee's payslip URL returned 404. | [Own payslip](04-own-payslip.png), [pending leave request](05-employee-leave-request.png), [browser observations](browser-results.json) |

## Remaining role-onboarding work

The new template creation workflow intentionally does not overwrite existing profiles. This protects custom permissions, but it leaves the original onboarding problem present for existing same-name roles. In this copied MOGHAMO company:

- **COMPTABLE:** four current grants, compared with 43 in the current template; accounting-entry, transaction-import and payroll-payment preparation rights are missing. The browser reproduced the resulting access refusal.
- **CHEF D'AGENCE:** 15 current grants also differ substantially from its 43-grant template. The full missing/extra permission sets need a deliberate migration review rather than treating counts as equivalent roles. The audit records missing grants; it does not recommend blindly replacing custom permissions.

For the accountant check, the account was temporarily assigned the existing COMPTABLE profile through the browser. Its previous MOGHAMO COMPTABLE assignment was restored afterward. The incomplete COMPTABLE profile itself was left unchanged.

An explicit way to compare and apply template changes to an existing profile, or a documented role migration process, is still needed to close MOG-01 for existing installations. This retest did not perform that remediation.

## Automated validation

The existing regression tests were run against the same frozen current source:

```text
python -m pytest \
  apps/ui/tests/test_moghamo_regressions.py \
  apps/treasury/tests/test_financial_integrity.py \
  apps/payroll/tests/test_review_regressions.py \
  apps/ui/tests/test_e2e_regressions.py \
  --junitxml=../regression-results.xml

48 passed, 1 skipped in 180.00s

node --test apps/ui/tests/client_ui.test.cjs
14 passed, 0 failed
```

The skipped test is `test_postgresql_competing_payments_cannot_overdraw`: it requires PostgreSQL row locks and independent connections. This retest used SQLite, so **concurrent payment races on PostgreSQL remain unverified**. The automated tests passing did not conceal the existing-profile gap: an additional browser check exposed it.

The two tampered invoice requests were exercised with Django's HTTP test client against the isolated retest database. Normal operational journeys used the browser. A read-only closing audit independently checked parcel delivery and receipt, payment status and balances, driver assignment and trip state, reservation state, employee leave status, privileges and source fingerprints.

## Setup and limits

- No application source files were edited. Only test fixtures, test scripts and evidence/report files were created.
- The database was a new copy of the previous synthetic company, migrated with the current driver-required migration. It was not an empty new-company installation or the live business database.
- Two new scheduled trips were prepared with valid vehicles and compliant checks to isolate the driver and ticket-navigation cases. A synthetic active driver was prepared; assigning that driver and starting the trip were browser actions.
- Creating role templates, assigning the cashier's template and linking the employee's matricule were normal test configuration changes. Existing accounts do not automatically gain the right profile or HR linkage when code is updated.
- The former invalid 241,463 XAF tax posting remains historical test data. The new guard prevents another underfunded posting; it does not repair old ledger records. CC remains **−235,463** intentionally. No balances were adjusted to disguise this.
- The funded CNPS test posted 259,636 XAF from BQ01, leaving **8,478,274**. The commercial bank remained **9,989,500**. These are internal application postings, with no real external transfer.
- This retests the seven reported findings and nearby permission/funds boundaries. It is not a complete new audit of every module, production deployment, statutory calculation or external integration.

## Evidence

- [Browser login and case observations](browser-results.json)
- [Tampered create/edit advance requests and unchanged-state checks](advance-http-results.json)
- [Closing database audit, permissions, setup and source verification](closing-audit.json)
- [Automated regression results](regression-results.xml)
- [Tested source file fingerprints](source-manifest.json)
- [Original MOGHAMO simulation report](../README.md)

There are 13 screenshots in this retest folder. Findings MOG-02 through MOG-07 can be closed for the tested behavior. MOG-01 remains partially open for existing-role migration.
