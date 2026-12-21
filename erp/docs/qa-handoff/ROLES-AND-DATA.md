# Roles and deterministic QA fixtures

Use a new run namespace, for example `QA-20261220-A`. Environment owner provisions this data in an isolated installation and records actual IDs in `fixture-register.csv`. This document does not create users or change a running company. Existing Amour Mezam data is a reference, not a pristine fixture.

## Companies, branches and accounts

Create **Amour Mezam QA <run>** with HQ, Douala and Bamenda branches, and **MOGHAMO QA <run>** with its own branches and deliberately similar references/names. Enable all five modules with valid test licences. IDs must differ even when names match. Store no real personal information.

| Role alias | Proposed individual account | Allowed work | Explicit denial checks |
|---|---|---|---|
|OPERATOR|qa.platform|Approved institution/package/deployment/restore operations on test rig through explicit platform authority|A normal company administrator must not gain this platform authority merely from ADMIN grants|
|CADMIN|qa.am.owner|Company superuser for explicit break-glass/configuration and portability tests only|MOGHAMO records; do not use this account to prove staff restrictions|
|IT|qa.am.it|Normal non-superuser company IT profile, authorised company/branch/users/profiles/documents configuration|No financial processing or payroll content unless specifically approved; no arbitrary platform access|
|DIRECTOR|qa.am.director|Approved management dashboards and consolidated reports|No implicit permission to edit posted entries or impersonate a cashier|
|MANAGER-DLA|qa.am.manager.dla|Douala operational approvals and reports|Bamenda-only/private data unless documented cross-branch workflow permits it|
|MANAGER-BDA|qa.am.manager.bda|Bamenda approvals/receiving branch oversight|Douala-only/private data outside destination workflows|
|SELLER-DLA|qa.am.seller.dla|Douala tickets/reservations and own counter|Payroll, source-rule changes and refund approval|
|SELLER-BDA|qa.am.seller.bda|Bamenda tickets/reservations and own counter|Douala-only counter/management functions|
|RECEIVER-DLA|qa.am.receiver.dla|Incoming baggage/parcels to Douala with destination-only branch grant|Origin branch administration and unrelated deliveries|
|RECEIVER-BDA|qa.am.receiver.bda|Incoming baggage/parcels to Bamenda with destination-only branch grant|Origin branch administration and unrelated deliveries|
|DISPATCH|qa.am.dispatch|Trip scheduling, compliance and lifecycle under assigned branch|Cash/payment or force-departure authority unless explicitly granted|
|FLEET|qa.am.fleet|Vehicle documentation, intervention and breakdown workflows|Payroll/private HR and cashier actions|
|BUYER|qa.am.buyer|Supplier and purchase preparation|Supplier payment release and payroll payment|
|SALES|qa.am.sales|Customer/quote/order/invoice preparation|Credit override, refund approval or settlement release without grant|
|STORE|qa.am.store|Assigned warehouse receipts/issues/counts/transformations|Other warehouse/branch or finance permissions|
|SHOP|qa.am.shop|POS and own authorised desk; cash or separately granted credit|Treasury manager reassignment and payroll|
|HR|qa.am.hr|Personnel/contracts/leave/career preparation|Payroll final approval and disbursement without explicit grant|
|PAY-PREP|qa.am.payprep|Payroll inputs and simulation|Final approval/payment release|
|PAY-APPROVE|qa.am.payapprove|Review/approve payroll under agreed company policy|Payment release; own approval prohibition must be tested if required|
|FINANCE|qa.am.finance|Approved treasury/payment/refund release and reconciliation|Posted ledger mutation; preparation/approval separation follows approved policy|
|ACCOUNTANT|qa.am.accountant|Journals, source imports, corrections, reports and closing|Unassigned branches/journals and arbitrary provider state changes|
|AUDITOR|qa.am.auditor|Approved read/export access only|Any create/edit/delete/approval; no private HR by default|
|EMPLOYEE-A|qa.am.employee.a|Own workspace, request leave, own contracts/slips where exposed|Employee B's data and all administrative/payroll processing|
|EMPLOYEE-B|qa.am.employee.b|Second employee self-service|Employee A's private data|
|FOREIGN|qa.mog.employee|Normal MOGHAMO employee; additional MOGHAMO manager account for tenant boundary tests|Every Amour object/download/export|
|NO-RIGHTS|qa.am.none|Authenticated account with no module-action grants|All protected routes/actions|

These are proposed role profiles, not a statement that the app implements every separation-of-duties rule. QA and the owner sign a grant matrix before execution. If an action cannot enforce an agreed mandatory separation, file a GAP; do not substitute a different actor and mark the requirement passed. Keep accounts individual, assign exact branches/warehouses/treasuries/journals, and grant the minimum action permissions. Passwords/MFA seeds/recovery codes are private setup material and must not be included in result files.

## Data packs and numerical expectations

| Pack | Setup | Independent oracle |
|---|---|---|
|F0 — identities/scope|Two companies; HQ/Douala/Bamenda; all roles; duplicate-looking references; active/inactive accounts; one no-grant role; one company-wide viewer and one branch-only viewer|Only intended company/branch/owner/journal/treasury is accessible. Capture actual UUIDs privately in the fixture register.|
|F1 — transport|Douala↔Bamenda route, fixed approved5,000 XAF adult fare, small numbered seat map, current and expired vehicle paperwork, two staff/vehicles, upcoming and arrived trips, open-return and reservation policies explicitly configured|One paid adult ticket:5,000 collected; receipt references source; seat claimed once. Configure discounts/free tickets separately, not by changing F1.|
|F2 — courier|Passenger-linked baggage priced1,000 XAF; parcel with 2 items, approved3,000 XAF arrival charge, origin/destination handlers; delivery/partial-withdrawal switch in both states|Arrival charge collected once across both partial handovers; remaining quantity 2→1→0. Wrong destination/user/quantity refused.|
|F3 — cash|Separate bank/central/shop/branch desks; manager assignments; opening bank1,000,000 XAF and desk100,000 XAF; denomination list; zero/short funds desk|Receipt5,000 and expense2,000:103,000 closing before other movements. Transfer10,000: source−10,000, destination+10,000, company total unchanged. Keep movements in distinct test runs.|
|F4 — commerce/stock|One warehouse per branch; article QA-UNIT,10 units at approved cost6,000 and sale10,000 XAF; service; recurring item; packaging; expiring lot; promotion/minimum/credit rules; single-unit conflict fixture|Dedicated zero-tax POS:qty2, total20,000, received25,000, change5,000, stock8, cash+20,000. Other purchase/VAT cases use separate accountant-approved rates/rounding.|
|F5 — HR/payroll|Employees A/B, contracts, approved salary components and expected spreadsheet; part-month joiner/leaver; leave/absence; one loan; one paid historic period and one open period; synthetic future rule (e.g. flat100→200)|Payroll owner signs exact earnings/deduction/employer/net formulas and boundary dates before tests. The example flat rule is synthetic, not a Cameroon statutory rate.|
|F6 — ledger|Open/current and closed test fiscal years; allowed/forbidden journals; approved chart/mappings; balanced10,000 entry and an unbalanced draft; source imports for all producer families|Posted debit=credit; original remains unchanged after correction; inverse/replacement lineage and accountant-approved accounts/amounts/date/branch match.|
|F7 — files/documents|Tiny and multipage PDFs; valid image/logo; accented and long names; missing optional data; every declared/discovered document type; valid and invalid mapping files; CSV formula-like text as harmless literal|Byte/link integrity, readable layout, scoped access; no extra financial effects from preview/export/print. Never use active malicious files.|
|F8 — provider|Approved MTN test merchant/wallet; success/decline/pending/timeout/refund scenarios; mismatch amount/currency/payer responses in controlled test adapter; separate disabled Orange expectation|One provider-confirmed intent creates one treasury effect. MTN sandbox EUR must not be passed off as a production Cameroon XAF receipt. No real funds without a specifically approved pilot.|
|F9 — operations|Two branch replicas with assigned company/branch/node scopes; known opening data; clock sync; network controls; fresh restore destination and encrypted native backups; agreed peak P|Exactly-once reconnection of 50 source sales; unresolved conflicts visible; complete restore reconciles originals/audit/local work. Measure thresholds instead of assuming them.|

Fixture steward records run prefix, IDs, dates, opening counts/balances, expected calculations, cleanup/reset method and snapshot reference. Shared seeded counters may already have closed days: create a clean test date/desk instead of reopening unrelated work. Keep corrupted/tampered archive samples and destructive drill copies confined to E6.

## Repeat variants

P0 and money/tenant-boundary cases: run on the intended production database and relevant branch rig, FR/EN and at least desktop plus actual Android where the role uses it. Remaining cases: primary supported combination plus risk-based variants. Repeat boundary/security checks on both companies and both operational branches. Date cases include month/year boundary, actual payroll period start, future effective date and Africa/Douala display. Cover zero/one/many rows and long names. The QA lead records the chosen matrix before execution; each execution gets its own row.
