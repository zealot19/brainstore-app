# Detailed business test cases

Version 1.0 · All results initially NOT_RUN. Use TEST-PLAN.md universal protocols and ROLES-AND-DATA.md fixtures.

## Environment and smoke

### ENV-001 — Freeze the executable baseline

Priority: P0 · Actor: IT + one normal user per module · Fixture: F0

Before: Environment owner supplies candidate build and URLs.

1. Record commit, DB/version, migrations, modules/licences, worker/scheduler and timezone.
2. Confirm isolated company IDs and restore snapshot.
3. Log into the actual URL from a second LAN PC.

Expected: Build is reproducible; correct candidate/DB is identified; network login works; stale or different demo is not mistaken for candidate.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### ENV-002 — Complete one daily task in every module

Priority: P0 · Actor: IT + one normal user per module · Fixture: F0

Before: F1–F6 prepared; individual accounts active.

1. Sell one ticket as seller.
2. Complete one POS cash sale as shop.
3. Submit/approve one employee leave as separate actors.
4. Post one balanced ledger entry as accountant.
5. Update one harmless company parameter as IT and review audit.

Expected: All five modules work through ordinary permissions; amounts/IDs persist; no500; source effects reconcile independently.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### ENV-003 — Verify empty, populated and unavailable modules

Priority: P1 · Actor: IT + one normal user per module · Fixture: F0

Before: Separate empty fixture company and one unavailable module state.

1. Open dashboards and references in empty company.
2. Open populated Amour QA.
3. Open disabled/expired module direct URL using a normal account.

Expected: Useful empty states; populated totals scoped; unavailable module gives controlled access/licence explanation and no partial financial action.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

## Identity and security

### SEC-001 — Login, invalid proof and account state

Priority: P0 · Actor: IT / EMPLOYEE-A / NO-RIGHTS · Fixture: F0

Before: Active, disabled and locked individual accounts.

1. Login with valid password.
2. Log out and use incorrect password up to approved lock threshold.
3. Try disabled/locked users.
4. Reset failed state using authorised process.

Expected: Only active authorized user logs in; throttling/lock follows configured policy; errors do not disclose secrets; audit records attempts.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### SEC-002 — Password change and reset do not remove MFA

Priority: P0 · Actor: IT / EMPLOYEE-A / NO-RIGHTS · Fixture: F0

Before: Privileged MFA user and controlled reset mailbox.

1. Change password and test old/new password.
2. Request reset, use link once then repeat/expire it.
3. Login after reset.

Expected: Old password/session rules enforced; used/expired link refused; existing MFA still required; no factor removal or plaintext secret disclosure.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### SEC-003 — Enroll privileged MFA and verify challenge

Priority: P0 · Actor: IT / EMPLOYEE-A / NO-RIGHTS · Fixture: F0

Before: Privileged test account without factor; private authenticator.

1. Login with password.
2. Try protected route before enrollment.
3. Enroll with valid proof.
4. Log out/in; submit invalid then valid current proof.

Expected: Protected access blocked until proof; setup requires verification; valid challenge works; enrollment/recovery material stays private.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### SEC-004 — Reject reused/expired MFA proof

Priority: P0 · Actor: IT / EMPLOYEE-A / NO-RIGHTS · Fixture: F0

Before: Agent-controlled factor and disposable sessions.

1. Complete one challenge.
2. Submit the same proof again in another pending challenge.
3. Let a challenge expire and retry its proof.

Expected: Consumed proof or expired challenge cannot grant assurance; lock budget is not reset by repeating password step.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### SEC-005 — Consume recovery code once and recover a lost factor

Priority: P0 · Actor: IT / EMPLOYEE-A / NO-RIGHTS · Fixture: F0

Before: Private unused recovery code; approved local operator.

1. Use recovery code and retry the same code.
2. Perform audited supervised factor reset after identity verification.
3. Try old sessions and old factor, then re-enroll.

Expected: Code works once; reset ends old sessions and preserves audit; no public/self-service bypass; owner re-enrolls.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### SEC-006 — Elevated privileges require fresh MFA

Priority: P0 · Actor: IT / EMPLOYEE-A / NO-RIGHTS · Fixture: F0

Before: Normal session receives a sensitive approved grant.

1. Log in without privileged grant.
2. Owner adds payroll/rule-edit/refund privilege.
3. Retry sensitive direct action without assurance.
4. Complete required proof and retry.

Expected: Role elevation cannot reuse an unassured session; action remains denied until policy satisfied.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### SEC-007 — Session lock, timeout, remote end and shared-terminal switch

Priority: P0 · Actor: IT / EMPLOYEE-A / NO-RIGHTS · Fixture: F0

Before: Two users and two browsers.

1. Lock/unlock screen; let configured timeout occur.
2. End session remotely and use browser Back/direct POST.
3. Log out cashier A and login cashier B on same terminal.

Expected: Old user cannot read cached private pages or submit protected actions; B sees only B scope; drafts/recovery references do not leak.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### SEC-008 — Enforce module, function and action grants separately

Priority: P0 · Actor: IT / EMPLOYEE-A / NO-RIGHTS · Fixture: F0

Before: Signed grant matrix; NO-RIGHTS and a limited user.

1. Enable module without function/action.
2. Enable read only.
3. Attempt write by direct request.
4. Revoke action while session is open.

Expected: No implicit write from a module/menu; server enforces grants; revoke/disabled user stops further protected actions.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### SEC-009 — Deny foreign tenant across every data channel

Priority: P0 · Actor: IT / EMPLOYEE-A / NO-RIGHTS · Fixture: F0

Before: Same-looking Amour/MOG references, attachments and exports.

1. As FOREIGN, try Amour lists/detail/search/autocomplete.
2. Try known Amour UUID in approved test request.
3. Try document, export, audit, download and restore scope.

Expected: No content, existence detail or financial effect crosses company boundary; controlled403/404/redirect as appropriate.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### SEC-010 — Restrict branch, owner, journal, warehouse and cash desk

Priority: P0 · Actor: IT / EMPLOYEE-A / NO-RIGHTS · Fixture: F0

Before: Two branch users and an explicitly consolidated viewer.

1. Try another branch record/action/export.
2. Try another private contact/draft/slip.
3. Try unassigned journal, warehouse and treasury.
4. Compare allowed consolidated viewer.

Expected: Restrictions enforced consistently; destination workflows are allowed only under their explicit policy; no ad hoc widening.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### SEC-011 — Protect state-changing requests and safe text rendering

Priority: P0 · Actor: IT / EMPLOYEE-A / NO-RIGHTS · Fixture: F0

Before: Authorised tester with normal browser tooling on isolated build.

1. Submit one write without the normal request protection token, then valid token.
2. Enter harmless text containing angle brackets/quotes/formula-like prefix.
3. View detail/print/export.

Expected: Unprotected write refused; valid write works; text remains inert/readable and does not execute or alter unrelated fields.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### SEC-012 — Audit sensitive changes and protect credentials

Priority: P0 · Actor: IT / EMPLOYEE-A / NO-RIGHTS · Fixture: F0

Before: IT and AUDITOR; synthetic operations.

1. Change roles/settings and perform one sensitive approval/correction.
2. Inspect actor/time/company/branch/reason and exports.
3. Search captured evidence for fixture passwords/factor/provider secrets.

Expected: Events have attributable scope and reason; restricted auditor cannot rewrite history; credential values are masked/excluded.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### SEC-013 — Separate requester and approver where required

Priority: P0 · Actor: IT / EMPLOYEE-A / NO-RIGHTS · Fixture: F0

Before: Owner-approved maker/checker policy and distinct accounts.

1. Prepare own refund/payment/correction requiring approval.
2. Attempt self-approval as requester by UI/direct request.
3. Have authorized independent approver decide.

Expected: Required separation is enforced; any missing approval chain is FAIL/GAP, not silently substituted by broad rights.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

## Pilotis administration

### ADM-001 — Persist company identity and branch setup

Priority: P1 · Actor: IT / CADMIN / OPERATOR · Fixture: F0;F7

Before: Company owner-approved fictional legal identity.

1. Set company name/logo/address/timezone/document identity.
2. Add active and inactive branches with contact details.
3. Reopen and print sample from each company.

Expected: Correct identity persists and appears only on its company documents; branch scope and inactive choices respected.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### ADM-002 — Apply currency and dated exchange rates

Priority: P1 · Actor: IT / CADMIN / OPERATOR · Fixture: F0;F7

Before: Accountant supplies independent expected conversion.

1. Add currency and two dated rates.
2. Exercise supported dated conversion/report.
3. Try zero/negative/missing rate and forbidden historical change.

Expected: Approved effective rate/rounding selected; invalid input refused; posted historic amounts not silently recalculated.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### ADM-003 — Create users/profiles without blanket privilege

Priority: P0 · Actor: IT / CADMIN / OPERATOR · Fixture: F0;F7

Before: Signed role matrix; unused individual alias.

1. Create normal account and profile.
2. Set modules/functions/actions and branch assignments.
3. Login as user and verify allowed/denied work.
4. Disable and retry session.

Expected: User can do exactly approved work; cannot grant/assume unauthorized platform access; inactive access stops.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### ADM-004 — Use soft delete, recycle bin and authorised restore

Priority: P1 · Actor: IT / CADMIN / OPERATOR · Fixture: F0;F7

Before: Unreferenced fixture and separately referenced fixture.

1. Delete allowed record.
2. Confirm normal list/search hides it.
3. Inspect recycle bin as permitted and denied users.
4. Restore and try duplicate-key collision.

Expected: Same identity/links recovered when safe; unauthorized restore refused; referenced/financial evidence protected; collision explained.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### ADM-005 — Import an approved reference file

Priority: P1 · Actor: IT / CADMIN / OPERATOR · Fixture: F0;F7

Before: Valid CSV/XLSX and field mapping for allowed target.

1. Preview file with valid and invalid rows.
2. Run all-or-nothing and valid-only modes on independent datasets.
3. Verify report/defaults/transforms and persisted rows.

Expected: Preview is not a write; selected mode matches committed rows; errors identify row/field; no arbitrary table/company overwrite.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### ADM-006 — Export only approved branch/owner rows

Priority: P0 · Actor: IT / CADMIN / OPERATOR · Fixture: F0;F7

Before: Private/public contacts and records in two branches/companies.

1. Export each supported routine as allowed user.
2. Remove target export privilege and retry direct request.
3. Export private/public contacts and compare content/CSV safety.

Expected: Actor/company/target privilege enforced; assigned branch and public+own contacts only; export is audited and no extra records leak.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### ADM-007 — Observe module licence and dependency enforcement

Priority: P1 · Actor: IT / CADMIN / OPERATOR · Fixture: F0;F7

Before: OPERATOR supplies valid/expired test licences and dependency states.

1. Open enabled module.
2. Apply approved invalid/expired/dependency-missing state on rig.
3. Attempt action and renew valid licence.

Expected: Controlled refusal; no partial transaction or unrelated data loss; renewal restores intended access; ordinary staff cannot administer licence.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### ADM-008 — Isolate institutions and commercial packages

Priority: P0 · Actor: IT / CADMIN / OPERATOR · Fixture: F0;F7

Before: Explicit platform-operator grant; normal company admin session.

1. Open institution/package management as operator.
2. Create fictional institution/offer and limits.
3. Repeat direct routes as normal IT and CADMIN.

Expected: Only explicit operator authority permits platform operations; no unintended cross-tenant discovery or privilege from company ADMIN.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### ADM-009 — Inspect trigger policy, history filters and export

Priority: P1 · Actor: IT / CADMIN / OPERATOR · Fixture: F0;F7

Before: Auditor with approved read/export; scoped synthetic changes.

1. Generate successful/refused sensitive events.
2. Filter by date/user/module/object and export.
3. Compare links/timezone and deny history mutation.

Expected: Traceable events and scoped export; diagnostic/sensitive payload handling follows policy; no claim that UI immutability protects against DB administrators.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### ADM-010 — Run maintenance without deleting evidence

Priority: P1 · Actor: IT / CADMIN / OPERATOR · Fixture: F0;F7

Before: Disposable drafts/logs/cache; approved audit/retention policy.

1. Run permitted cache/log/draft maintenance separately.
2. Verify counts and then repeat as unauthorized user.
3. Inspect posted entries/audit/queued work.

Expected: Only intended temporary content affected; business evidence/local queues not silently erased; controlled authorization and progress.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### ADM-011 — Find configuration effects after reload and concurrent edit

Priority: P1 · Actor: IT / CADMIN / OPERATOR · Fixture: F0;F7

Before: Two authorised IT sessions; harmless setting.

1. Open same setting twice.
2. Save first; submit second stale edit.
3. Reopen and inspect version/history, then test a new affected document.

Expected: Conflicts/history follow approved behavior; values persist; no invisible overwrite of a sensitive decision.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

## Employee workspace and communications

### WS-001 — Manage own profile, language and notifications

Priority: P1 · Actor: EMPLOYEE-A / EMPLOYEE-B / IT · Fixture: F0;F7

Before: Individual employee accounts.

1. Edit own allowed profile fields.
2. Switch FR/EN, reload/relogin.
3. Trigger/open notification and its object link.

Expected: Own changes persist; profile cannot grant rights; language and scoped link correct; other user unaffected.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### WS-002 — Create personal tasks and calendar items

Priority: P1 · Actor: EMPLOYEE-A / EMPLOYEE-B / IT · Fixture: F0;F7

Before: Employee A/B and two business dates.

1. Create dated task/event/reminder, complete/reschedule it.
2. Switch day/week/month if exposed and reload.
3. Try B accessing A private item.

Expected: Correct dates/timezone/status; private ownership enforced; no duplicate reminder/event after retry.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### WS-003 — Use private and public contacts

Priority: P0 · Actor: EMPLOYEE-A / EMPLOYEE-B / IT · Fixture: F0;F7

Before: Normal employee and authorized public-contact manager.

1. Create private contact and attempt public-contact operation.
2. Manager creates public contact.
3. Search/export as A and B.

Expected: Private contact only owner; public visibility/editing follows grants; exports do not reveal another user private details.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### WS-004 — Send/read internal message with attachment

Priority: P1 · Actor: EMPLOYEE-A / EMPLOYEE-B / IT · Fixture: F0;F7

Before: A and HR; synthetic attachment.

1. A composes to approved recipient.
2. Recipient opens/replies and views attachment.
3. A third user tries conversation/download.

Expected: Intended delivery/thread/read state; safe attachment access; unrelated employee cannot read content.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### WS-005 — Configure and use controlled external mail

Priority: P1 · Actor: EMPLOYEE-A / EMPLOYEE-B / IT · Fixture: F0;F7

Before: IT test mailbox and sink; provider credentials privately supplied.

1. Configure/test inbound/outbound account; send to sink.
2. Synchronise reply/attachment; refresh twice.
3. Simulate provider outage/invalid configuration.

Expected: One intended message, correct identity, no duplicate sync; controlled failure/retry; credentials masked; inbox cache not confused with remote authority.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### WS-006 — Use SMS templates, lists, credit and delivery history

Priority: P1 · Actor: EMPLOYEE-A / EMPLOYEE-B / IT · Fixture: F0;F7

Before: Approved SMS sink/test numbers and credit fixture.

1. Render accented/long template; send once to a small test list.
2. Simulate low credit/provider timeout; retry according to product behavior.
3. Inspect queue/provider statuses.

Expected: Correct recipients/cost/variables; no unauthorized send/top-up; queued/provider accepted/delivered distinguished; retries audited.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### WS-007 — Use manuals to finish three unassisted jobs

Priority: P1 · Actor: EMPLOYEE-A / EMPLOYEE-B / IT · Fixture: F0;F7

Before: Beginner users and matching FR/EN manuals.

1. Assign one ordinary job, one correction/exception and one self-service task.
2. Observe without helping; record stops and exact mismatched labels.

Expected: Instructions lead to correct results; omissions/confusing terminology recorded as documentation defects, not hidden by coaching.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

## Transvia fleet and trips

### TRP-001 — Configure a sellable route, fare and seat plan

Priority: P1 · Actor: DISPATCH / FLEET / branch manager · Fixture: F1

Before: Approved F1 route, stations and seat classes.

1. Create linked references and fare.
2. Schedule trip with seat plan/vehicle/crew.
3. Open sale screen and verify stations, fare and seat numbers.

Expected: Only valid linked configuration is sellable; correct capacity/price; referenced data edits do not damage issued tickets.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TRP-002 — Generate planned journeys once

Priority: P1 · Actor: DISPATCH / FLEET / branch manager · Fixture: F1

Before: Reusable schedule with date range and assigned resources.

1. Generate trips for a bounded range.
2. Repeat same generation.
3. Attempt overlapping crew/vehicle assignment and invalid dates.

Expected: Expected trips only; duplicate generation/overlap handled explicitly; no accidental duplicate departure/capacity.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TRP-003 — Block unsafe departure and record authorized exception

Priority: P0 · Actor: DISPATCH / FLEET / branch manager · Fixture: F1

Before: Vehicle with expired/missing required paperwork; force privilege separate.

1. Run predeparture check and attempt start.
2. Correct documents and recheck.
3. In separate fixture attempt override without/with permitted force actor and reason.

Expected: Unsafe normal departure blocked; valid check enables start; forbidden override denied; approved exception retains actor/reason/evidence.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TRP-004 — Handle delay, start, suspend and arrival transitions

Priority: P0 · Actor: DISPATCH / FLEET / branch manager · Fixture: F1

Before: Ready trip with paid/boarded passenger and cargo.

1. Mark delayed, start, suspend/resume if exposed, arrive.
2. Repeat transition and attempt reverse/invalid transitions as ordinary dispatcher.

Expected: Allowed lifecycle persists once; passenger/cargo state follows defined transitions; invalid repeats do not duplicate charges/stock.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TRP-005 — Cancel before/after ticket sales

Priority: P0 · Actor: DISPATCH / FLEET / branch manager · Fixture: F1

Before: One empty trip and another with paid tickets.

1. Cancel empty trip.
2. Request cancellation of sold trip with reason and required permission.
3. Check seats, customer refund obligations and ledger/manifest.

Expected: No silent disappearance of paid tickets; cancellation obligations and history retained; invalid in-progress cancellation refused.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TRP-006 — Transboard passengers and cargo to another vehicle/trip

Priority: P0 · Actor: DISPATCH / FLEET / branch manager · Fixture: F1

Before: Started test trip, available replacement capacity, mixed paid/reserved tickets.

1. Preview transboarding.
2. Attempt insufficient capacity.
3. Complete valid transfer and print both manifests.

Expected: Same source identities/payment history retained; correct destination seats/cargo; no double ticket charge or capacity overwrite.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TRP-007 — Maintain fleet paperwork, interventions and breakdowns

Priority: P1 · Actor: DISPATCH / FLEET / branch manager · Fixture: F1

Before: FLEET permissions and dated documents/intervention types.

1. Add vehicle attributes/documents, maintenance and breakdown.
2. Close intervention and view cost/history/due alerts.
3. Try expired/negative/foreign vehicle references.

Expected: Dated evidence/costs persist; due/expired states correct; invalid/foreign actions denied; no unintended trip or treasury side effect.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TRP-008 — Compute crew commissions and road expenses

Priority: P1 · Actor: DISPATCH / FLEET / branch manager · Fixture: F1

Before: Approved commission/road-fee fixture and source trip amounts.

1. Configure rule and crew.
2. Complete qualifying trip and compare independent commission/fee.
3. Reopen/retry eligible calculation and view treasury source refs.

Expected: Approved rule/date/branch used; correct eligible base; one financial obligation/effect; audit retains source.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TRP-009 — Manifest, trip statement and report cutoff

Priority: P1 · Actor: DISPATCH / FLEET / branch manager · Fixture: F1

Before: Tickets/baggage/parcels in multiple statuses/branches.

1. Print manifest and trip balance before/after departure.
2. Filter period/branch and export annual activity.
3. Compare counts/cash to source objects.

Expected: Correct inclusion/cutoff/reversal policy; no foreign/private records; print/export has no financial side effects.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

## Transvia passenger sales

### TKT-001 — Sell and reprint one cash ticket

Priority: P0 · Actor: SELLER-DLA / SELLER-BDA / MANAGER-DLA · Fixture: F1;F3

Before: Open authorized counter, trip seats and5,000 XAF fare.

1. Choose passenger/route/seat; collect exact fare.
2. Save and reopen ticket.
3. Reprint and inspect counter/payment/seat.

Expected: One ticket and5,000 collection; one seat; reprint uses original reference and adds no charge.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TKT-002 — Reserve unpaid and settle later

Priority: P0 · Actor: SELLER-DLA / SELLER-BDA / MANAGER-DLA · Fixture: F1;F3

Before: Reservation expiry/policy set; available seat.

1. Reserve without payment.
2. View pending/expiry state.
3. Pay once through authorized counter; retry prior pay request.

Expected: Reservation does not pretend to be cash; conversion/expiry follows policy; one payment on settlement.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TKT-003 — Refuse invalid sale values and insufficient permission

Priority: P1 · Actor: SELLER-DLA / SELLER-BDA / MANAGER-DLA · Fixture: F1;F3

Before: Price/free-ticket grants denied to ordinary seller.

1. Try missing passenger/seat, negative/invalid amount and nonexistent trip.
2. Attempt custom fare/free ticket without grant, then authorized dedicated fixture.

Expected: Clear validation preserves input; no partial ticket/payment/seat hold; overrides require rights and audit.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TKT-004 — Compete for the final seat

Priority: P0 · Actor: SELLER-DLA / SELLER-BDA / MANAGER-DLA · Fixture: F1;F3

Before: Two separate normal cashier sessions and one seat.

1. Both select final seat.
2. Submit near-simultaneously on intended DB.
3. Refresh winner/loser, seat holds and cash.

Expected: One valid seat assignment; loser sees controlled conflict with no charge; no lost/duplicate ticket or500.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TKT-005 — Sell return and complete open-return journey

Priority: P1 · Actor: SELLER-DLA / SELLER-BDA / MANAGER-DLA · Fixture: F1;F3

Before: Explicit return/open-return fare and validity policy.

1. Issue outward/open-return document.
2. Select later eligible return trip.
3. Try reuse, expired window and wrong route/company.

Expected: Return entitlement used once under policy; related references/payment reconcile; invalid reuse denied without new charge.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TKT-006 — Move a paid passenger to another journey

Priority: P0 · Actor: SELLER-DLA / SELLER-BDA / MANAGER-DLA · Fixture: F1;F3

Before: Two eligible trips with fare difference and seat availability.

1. Request change with reason.
2. Try unavailable/forbidden destination.
3. Complete allowed change and inspect balances/original history.

Expected: Correct fare/refund difference under approved rule; lineage retained; seats released/claimed correctly; no double collection.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TKT-007 — Board, mark no-show and release seats safely

Priority: P1 · Actor: SELLER-DLA / SELLER-BDA / MANAGER-DLA · Fixture: F1;F3

Before: Paid ticket and expiring/unpaid reservation.

1. Board paid passenger.
2. Mark intended no-show/expire reservation.
3. Attempt board cancelled/foreign ticket and repeat action.

Expected: Only eligible ticket boards; released capacity matches policy; no duplicate passenger/cash or unauthorized state transition.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TKT-008 — Cancel/refund with original evidence and independent approval

Priority: P0 · Actor: SELLER-DLA / SELLER-BDA / MANAGER-DLA · Fixture: F1;F3

Before: Paid/unpaid tickets; refund requester and approver separated by policy.

1. Cancel unpaid reservation.
2. Request paid refund with reason.
3. Attempt requester self-approval.
4. Approve via permitted actor, retry and reprint.

Expected: Only actual approved amount reversed once; source retained; own-refund approval blocked if required; denied/replayed action adds no money.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TKT-009 — Apply loyalty points and one reward

Priority: P1 · Actor: SELLER-DLA / SELLER-BDA / MANAGER-DLA · Fixture: F1;F3

Before: Signed loyalty threshold/date policy; identified passenger.

1. Complete qualifying paid trips; check points.
2. Grant eligible gift once.
3. Retry gift and cancel/refund a qualifying trip.

Expected: Points/award follow configured eligibility and reversals; no duplicate reward; unauthorized reset/gift denied with history.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TKT-010 — Handle interrupted/double ticket submission

Priority: P0 · Actor: SELLER-DLA / SELLER-BDA / MANAGER-DLA · Fixture: F1;F3

Before: Controlled connection interruption on test rig.

1. Submit paid sale, interrupt reply after request.
2. Search original passenger/reference/counter before retry.
3. Retry identical operation and double-click in separate fixture.

Expected: Determine original result; one seat/ticket/collection or clear refusal; a new reference is not used to hide a duplicate.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

## Transvia baggage and parcels

### CRG-001 — Register/load baggage and print its receipt

Priority: P0 · Actor: Origin clerk / destination-only receiver · Fixture: F1;F2;F3

Before: Passenger ticket and correct trip with open counter.

1. Register baggage including configured free/paid allowance.
2. Collect1,000 charge in paid fixture; print/reprint.
3. Load and advance trip to arrival.

Expected: One bag/source link/charge; status and trip follow correctly; no extra charge on print or arrival.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### CRG-002 — Withdraw baggage at destination without origin grant

Priority: P0 · Actor: Origin clerk / destination-only receiver · Fixture: F1;F2;F3

Before: Arrived Douala→Bamenda bag; RECEIVER-BDA has Bamenda only.

1. Search by baggage/ticket reference.
2. Verify recipient and withdraw.
3. Repeat withdrawal and try receiver at wrong destination.

Expected: Destination-only authorized receiver can locate/hand over once; no origin role expansion needed; wrong/repeat handover denied. Mandatory historical-gap retest.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### CRG-003 — Refuse invalid baggage lifecycle/cancellation

Priority: P1 · Actor: Origin clerk / destination-only receiver · Fixture: F1;F2;F3

Before: Unloaded, loaded, arrived and withdrawn bags.

1. Attempt handover before arrival, cancel in forbidden state and alter foreign bag ID.
2. Perform permitted cancellation with reason.

Expected: Only policy-valid transitions; no orphan ticket or duplicated/refunded amount; source/audit preserved.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### CRG-004 — Create and dispatch parcel with complete parties

Priority: P0 · Actor: Origin clerk / destination-only receiver · Fixture: F1;F2;F3

Before: Two-item parcel; sender/recipient/destination and3,000 arrival charge.

1. Register parcel; print receipt.
2. Assign/load to correct trip; try wrong branch/trip.
3. Dispatch and inspect tracking.

Expected: Correct quantities/destination/payment due; permitted transition once; foreign/invalid dispatch refused.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### CRG-005 — Receive parcel as destination-only clerk

Priority: P0 · Actor: Origin clerk / destination-only receiver · Fixture: F1;F2;F3

Before: Shipped parcel and arrived trip.

1. RECEIVER-BDA receives incoming parcel.
2. Inspect location/status and attempt wrong-destination receive/repeat.

Expected: Correct destination access; received quantity/state updates once; unrelated branch denied.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### CRG-006 — Deliver partial quantities and collect arrival charge once

Priority: P0 · Actor: Origin clerk / destination-only receiver · Fixture: F1;F2;F3

Before: Partial handovers enabled; parcel quantity 2, due3,000; open destination counter.

1. Deliver1 item and collect due amount.
2. Deliver final1 to approved recipient.
3. Repeat first/final request and reconcile counter.

Expected: Remaining2→1→0; exactly3,000 collected in total; each recipient handover recorded; over-delivery/replay denied.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### CRG-007 — Enforce partial-handover switch, identity and funds session

Priority: P1 · Actor: Origin clerk / destination-only receiver · Fixture: F1;F2;F3

Before: Partial mode disabled fixture and closed/expired destination counter.

1. Try partial quantity with switch off.
2. Try collection with closed counter.
3. Try invalid recipient/quantity; correct authorized state then retry.

Expected: Clear refusals create no partial charge/handover; successful retry uses same intended source once.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### CRG-008 — Record home delivery and reconcile its fee

Priority: P1 · Actor: Origin clerk / destination-only receiver · Fixture: F1;F2;F3

Before: Home-delivery configured parcel and authorized delivery employee.

1. Enter address/contact/fee; assign and complete delivery.
2. Print supporting document; retry and attempt wrong branch.

Expected: Address/fee/recipient retained with authorized scope; delivery and fee recorded once; no repeated arrival collection.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### CRG-009 — Record lost/damaged incident and approved resolution

Priority: P1 · Actor: Origin clerk / destination-only receiver · Fixture: F1;F2;F3

Before: Dispatched parcel/baggage and incident policy.

1. Record loss/damage with reason/evidence.
2. Attempt forbidden ordinary delivery.
3. Resolve through configured compensation/cancel process.

Expected: Incident history retained; obligation/refund handled under approved process once; unsupported promised process logged as GAP.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### CRG-010 — Trace item journey and destination report

Priority: P1 · Actor: Origin clerk / destination-only receiver · Fixture: F1;F2;F3

Before: Complete parcel/bag journey with reprints and filtered reports.

1. Trace registration→load→arrival→handover actors/times.
2. Reconcile outstanding lists and collectivity totals at cutoff.

Expected: No item disappears; outstanding status/counts explain every source; exports and documents respect scope.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

## Shared treasury and counter control

### TRY-001 — Open only an authorized scheduled counter

Priority: P0 · Actor: FINANCE / cashier / branch manager · Fixture: F3

Before: Active cash desk, assigned manager/cashier and opening float.

1. Plan shift if used; open counter with count.
2. Attempt second conflicting open and unauthorized desk/cashier.

Expected: One permitted open shift; correct float; double/foreign/unauthorized counter refused.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TRY-002 — Close, count and independently settle a cash day

Priority: P0 · Actor: FINANCE / cashier / branch manager · Fixture: F3

Before: Known receipts5,000 and expense2,000 from opening100,000.

1. Enter denominations/count103,000; close.
2. Manager settles and inspects daily report.
3. Retry close/settle.

Expected: Expected103,000 and zero gap before transfers; one close/settlement; no duplicate money.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TRY-003 — Explain shortage/surplus and controlled reopen

Priority: P1 · Actor: FINANCE / cashier / branch manager · Fixture: F3

Before: Separate count fixture with deliberate1,000 discrepancy.

1. Close with discrepant count and reason.
2. Manager creates explanation; employee answers; manager files.
3. Try unauthorized reopen; permitted reopen under policy.

Expected: Gap not silently erased; explanation/actors retained; reopen does not double-count or overwrite prior evidence.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TRY-004 — Record receipt, expense, transfer and reversal

Priority: P0 · Actor: FINANCE / cashier / branch manager · Fixture: F3

Before: Authorized source/destination desks with independent balances.

1. Create/validate5,000 receipt,2,000 expense and10,000 transfer in separate labelled fixtures.
2. Refuse invalid/foreign transfer.
3. Reverse eligible entry with reason.

Expected: Correct directions and one linked reversal; transfer preserves company total; no orphan/one-sided transfer.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TRY-005 — Refuse unauthorized/underfunded cash release

Priority: P0 · Actor: FINANCE / cashier / branch manager · Fixture: F3

Before: Low/zero balance desk and non-manager.

1. Attempt ordinary expense above funds; non-manager release; wrong currency or source desk.
2. Fund desk by approved transfer and retry original intended payment.

Expected: Unsafe ordinary release refused without partial posting; authorized funded payment has one effect and audit.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TRY-006 — Compete for available funds on PostgreSQL

Priority: P0 · Actor: FINANCE / cashier / branch manager · Fixture: F3

Before: Two independent finance sessions; funds sufficient for one of two payments.

1. Submit competing releases near-simultaneously.
2. Inspect operations/source states/balance and retries.

Expected: Cannot overdraw through race; one release/refusal or serialized valid outcome; no lost update or uncontrolled deadlock/500.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TRY-007 — Reconcile shared treasury across modules

Priority: P0 · Actor: FINANCE / cashier / branch manager · Fixture: F3

Before: One transport receipt, one shop settlement and one payroll payment.

1. Record exact source IDs and opening balance.
2. Complete each source once.
3. Compare the same treasury balance/report in all relevant modules.

Expected: Shared underlying balance agrees; sources not re-entered as manual cash just to make reports match; ledger import is separate.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### TRY-008 — Look up and issue approved transport refund

Priority: P0 · Actor: FINANCE / cashier / branch manager · Fixture: F3

Before: Paid ticket/bag/parcel eligible under configured refund policy.

1. Find source reference; preview available amount.
2. Attempt over-refund/wrong actor, then valid release and duplicate retry.

Expected: Refund limited to approved original value and rules; one linked financial effect; source/refund evidence and counter reconciliation preserved.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

## Mercantis purchases and sales

### BIZ-001 — Manage customer/supplier ownership and credit limits

Priority: P1 · Actor: BUYER / SALES / STORE / FINANCE · Fixture: F4;F3;F7

Before: Managed/private partners, normal salesperson and privileged credit manager.

1. Create partner and assign manager.
2. Verify own/all-partner visibility.
3. Alter credit threshold without/with approved grant.
4. Print/export statement.

Expected: Scope and threshold permissions enforced; no hidden partner balance leak; future sales use approved limit.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### BIZ-002 — Price by quantity, promotion, minimum and effective date

Priority: P0 · Actor: BUYER / SALES / STORE / FINANCE · Fixture: F4;F3;F7

Before: Approved article prices/ranges/promotion boundary fixture.

1. Quote quantities below/at/above range edges.
2. Test promotion before/start/end dates and minimum-price override rights.
3. Save/reopen invoice.

Expected: Independent expected unit/discount/rounding used; unauthorized below-minimum sale refused; old document not silently repriced.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### BIZ-003 — Purchase from request/quotation to receipt/invoice

Priority: P0 · Actor: BUYER / SALES / STORE / FINANCE · Fixture: F4;F3;F7

Before: Supplier, stock article, price and receiving warehouse.

1. Create available purchase chain documents; convert eligible predecessor.
2. Receive quantities in assigned warehouse.
3. Create supplier invoice and inspect source links.

Expected: Each configured transition has lineage; inventory/obligation changes at correct stage once; impossible/duplicate conversion refused.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### BIZ-004 — Handle partial receipt and supplier return

Priority: P0 · Actor: BUYER / SALES / STORE / FINANCE · Fixture: F4;F3;F7

Before: Order quantity 10 with partial receipt4.

1. Receive4 then remaining6.
2. Try excess receipt.
3. Return approved2 and issue linked supplier credit.

Expected: Quantities and payable reconcile; no over-receipt; returned stock/cost/credit affect correct source once.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### BIZ-005 — Sell quote→order→delivery→invoice

Priority: P0 · Actor: BUYER / SALES / STORE / FINANCE · Fixture: F4;F3;F7

Before: Customer, article stock and approved tax fixture.

1. Create quote, convert to order, deliver and invoice.
2. Compare reservations/physical movements and balances at each step.
3. Print linked documents.

Expected: Correct lineage, quantities, amounts and tax; no double stock issue when invoicing already delivered items.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### BIZ-006 — Partially deliver and forbid overdelivery

Priority: P0 · Actor: BUYER / SALES / STORE / FINANCE · Fixture: F4;F3;F7

Before: Order quantity 5, available lots sufficient.

1. Deliver2 then3.
2. Attempt6 total or already delivered line.
3. Inspect backorder/reservation/stock history.

Expected: Exactly5 issued; outstanding3 then0; invalid overdelivery/replay has no extra stock/cash effect.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### BIZ-007 — Enforce customer credit and partner status

Priority: P0 · Actor: BUYER / SALES / STORE / FINANCE · Fixture: F4;F3;F7

Before: Customer near credit limit; inactive partner; approved override actor.

1. Attempt over-limit sale/order and inactive partner.
2. Try ordinary salesperson override.
3. Complete explicitly permitted override with reason.

Expected: Approved exposure calculation includes relevant open documents; forbidden paths refused; overrides attributable.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### BIZ-008 — Issue customer credit/return against original

Priority: P0 · Actor: BUYER / SALES / STORE / FINANCE · Fixture: F4;F3;F7

Before: Delivered/paid invoice and eligible return quantities.

1. Return selected item quantity; create linked credit note.
2. Allocate/refund under approved policy.
3. Try excess/duplicate credit and wrong customer.

Expected: Original remains; quantities, credit, refund and stock reconcile once; wrong/excess reuse refused.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### BIZ-009 — Receive/pay/allocate partial and advance settlements

Priority: P0 · Actor: BUYER / SALES / STORE / FINANCE · Fixture: F4;F3;F7

Before: Customer and supplier invoices plus independent expected balances.

1. Create partial customer receipt; allocate remaining and advance.
2. Settle supplier invoice.
3. Cancel/reverse eligible settlement and retry original request.

Expected: Allocation cannot exceed permitted amount/source; balances and treasury reconcile; retry is one receipt/payment, cancellation retains history.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### BIZ-010 — Apply cheque/transfer/deposit/fee lifecycle

Priority: P1 · Actor: BUYER / SALES / STORE / FINANCE · Fixture: F4;F3;F7

Before: Approved bank/desk, cheque/reference and fees fixture.

1. Create supported noncash settlement.
2. Remit/confirm at configured stage; inspect fees/withholding.
3. Refuse repeated remittance/invalid amount or wrong partner.

Expected: Cash recognized at correct lifecycle stage; fees and liabilities separate; source references and one-effect behavior retained.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### BIZ-011 — Lock business document and manage attachments

Priority: P1 · Actor: BUYER / SALES / STORE / FINANCE · Fixture: F4;F3;F7

Before: Completed document, allowed lock/unlock actors and sample PDF.

1. Attach/download supporting file.
2. Lock and attempt edit/delete.
3. Have authorized actor unlock per policy; inspect versions/audit.

Expected: Attachment scoped and intact; locked behavior enforced server-side; approved edits leave attributable history; print adds no transaction.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### BIZ-012 — Generate subscription invoices without duplicates

Priority: P0 · Actor: BUYER / SALES / STORE / FINANCE · Fixture: F4;F3;F7

Before: Recurring contract, periodic dates, suspension/termination fixture.

1. Generate due period twice.
2. Suspend then resume/terminate and regenerate boundaries.
3. Finalize temporary invoice via authorized actor.

Expected: One eligible invoice per period; correct prorating/policy; suspended/terminated periods handled; numbering/status/links retained.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### BIZ-013 — Reconcile bank statement with source movements

Priority: P0 · Actor: BUYER / SALES / STORE / FINANCE · Fixture: F4;F3;F7

Before: Controlled CSV statement containing exact, unmatched and duplicate rows.

1. Preview import; verify preview writes nothing.
2. Import/compare bank movements; match eligible rows.
3. Repeat file/import and attempt wrong bank/company.

Expected: Duplicate and wrong-scope rows controlled; no money posted twice to make statement match; unmatched lines remain reviewable.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### BIZ-014 — Review aged balances and all commercial reports

Priority: P1 · Actor: BUYER / SALES / STORE / FINANCE · Fixture: F4;F3;F7

Before: Invoices of different ages/statuses, credits/advances and two branches.

1. Run aged partner, treasury, article, stock, purchase, sale, settlement and miscellaneous reports.
2. Select cutoff/branch and compare accountant oracle; export.

Expected: Correct date/status/reversal inclusion, totals and scope for every report inventory row; no unauthorised cost/purchase-price visibility.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

## Mercantis inventory and POS

### STK-001 — Receive and issue stock by lot/warehouse

Priority: P0 · Actor: STORE / SHOP / branch manager · Fixture: F4;F3

Before: Known10-unit lot; authorized warehouse.

1. Receive3, issue2 for approved reason.
2. Try zero/negative/excess quantity and other warehouse/company.
3. Inspect history and balance.

Expected: Closing11 units before other moves; exact lot/cost/source links; invalid actions make no partial movement.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### STK-002 — Handle expiry, reservations and negative-stock policy

Priority: P1 · Actor: STORE / SHOP / branch manager · Fixture: F4;F3

Before: Two dated lots and reserved stock; policy on/off in separate fixture.

1. Attempt expired issue and beyond available unreserved quantity.
2. Use approved expiry withdrawal.
3. Exercise configured negative-stock boundary without altering unrelated tests.

Expected: FIFO/expiry/availability follows approved rules; damaged/expired withdrawal attributed; no hidden reserve/physical stock confusion.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### STK-003 — Transform inputs into outputs with cost trace

Priority: P0 · Actor: STORE / SHOP / branch manager · Fixture: F4;F3

Before: Approved bill of input/output quantities and costs.

1. Preview/record transformation.
2. Try insufficient input/invalid output or duplicate request.
3. Trace both input and output movements.

Expected: All paired moves atomic and independently reconcile; costs handled by approved rule; no half transformation.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### STK-004 — Count physical stock and retain adjustment history

Priority: P0 · Actor: STORE / SHOP / branch manager · Fixture: F4;F3

Before: Opening snapshot, deliberate count difference and separate reviewer.

1. Record physical count; review delta and post under policy.
2. Try stale count, unauthorized post and repeat submission.

Expected: Only approved delta applied once; actor/reason retained; conflicting count requires explicit resolution.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### POS-001 — Complete deterministic cash sale

Priority: P0 · Actor: STORE / SHOP / branch manager · Fixture: F4;F3

Before: Dedicated zero-tax fixture:10 units,10,000 unit price and open shop day.

1. Sell2 units; enter25,000 received.
2. Save, print and reprint ticket; compare stock/cash/day totals.

Expected: Total20,000, change5,000, stock8, cash+20,000 and one day-sale increment.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### POS-002 — Use partial payment and named-customer credit

Priority: P0 · Actor: STORE / SHOP / branch manager · Fixture: F4;F3

Before: Known customer, credit privilege and separate clean carts.

1. Sell with partial received amount.
2. Sell on named-customer credit.
3. Try counter-customer credit and role without credit grant.

Expected: Correct paid/unpaid balances; only authorized named-customer credit; no full cash receipt for unpaid amount.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### POS-003 — Recover a saved private cart

Priority: P0 · Actor: STORE / SHOP / branch manager · Fixture: F4;F3

Before: Same user/desk; saved-status visible.

1. Add quantities/customer/delivery/received fields.
2. Wait for saved confirmation, reload or reopen browser.
3. Compare fields; repeat as another user/desk.

Expected: Last confirmed server-saved values return only to owner/desk; unsaved/offline state honestly reported; no payment yet.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### POS-004 — Recover result after interrupted checkout reply

Priority: P0 · Actor: STORE / SHOP / branch manager · Fixture: F4;F3

Before: Stable request reference; rig can drop reply after submission.

1. Submit checkout; interrupt response.
2. Reopen same cashier/desk; inspect status/ticket.
3. Resubmit unchanged reference.

Expected: Original invoice/change returned if completed; exactly one stock issue, settlement, treasury effect and daily increment; completed cart locked.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### POS-005 — Refuse changed-reference reuse and stale tab

Priority: P0 · Actor: STORE / SHOP / branch manager · Fixture: F4;F3

Before: Same saved reference open in two tabs.

1. Complete sale in tab A.
2. In B change quantity/customer/received and submit old reference.
3. Try delayed autosave; then explicitly start New sale.

Expected: Changed/stale reference refused; no second charge; completed result preserved; only explicit new sale gets new reference.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### POS-006 — Close shop day and use valid subsequent desk/date

Priority: P0 · Actor: STORE / SHOP / branch manager · Fixture: F4;F3

Before: Known sales/credit/cash totals; closed day.

1. Close once and retry.
2. Try another sale in closed session.
3. Open legitimate new day/desk and reconcile continuity.

Expected: Daily totals exact; closed day blocks new sale; no accidental reopen/new invoice; authorized next session works.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

## Talencia HR

### HR-001 — Onboard person and employment contract

Priority: P0 · Actor: HR / manager / EMPLOYEE-A · Fixture: F5;F7

Before: Approved synthetic identity, position, salary and dates.

1. Create personnel with supporting files and employment contract.
2. Verify department/position/category/schedule/pay destination.
3. Open employee dossier and self-service as that user.

Expected: Correct links and allowed visibility; duplicate identity/live contract and reversed dates refused; salary restricted to approved roles.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### HR-002 — Protect personnel documents and historical identity

Priority: P1 · Actor: HR / manager / EMPLOYEE-A · Fixture: F5;F7

Before: Person with multiple files, dependents, education/experience and expiry dates.

1. Add/edit allowed dossier sections; download evidence.
2. Try another employee/company download; deactivate person and inspect historic records.

Expected: Files/data persist and remain scoped; deactivation does not delete prior payslips/contracts; expired/missing evidence is visible.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### HR-003 — Request/approve/reject leave and entitlement

Priority: P0 · Actor: HR / manager / EMPLOYEE-A · Fixture: F5;F7

Before: Opening entitlement and agreed calendar/holiday rules.

1. Employee requests leave; manager approves separate request and rejects another with reason.
2. Try overlaps, insufficient balance and unauthorized approval.

Expected: Correct working days/balance/status; reasons retained; unauthorized/invalid actions have no payroll/entitlement effect.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### HR-004 — Record absence and suspension/return

Priority: P1 · Actor: HR / manager / EMPLOYEE-A · Fixture: F5;F7

Before: Approved paid/unpaid absence and suspension rules.

1. Create and validate absence.
2. Suspend and lift employee through authorized actor.
3. Invalidate eligible event and inspect payroll input/history.

Expected: Exact dates/status and payroll treatment follow oracle; invalid overlap/state rejected; earlier records preserved.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### HR-005 — Apply promotion and branch transfer by effective date

Priority: P0 · Actor: HR / manager / EMPLOYEE-A · Fixture: F5;F7

Before: Prepared career changes, separate target branch and two payroll periods.

1. Create future promotion and transfer; validate/apply at eligible date.
2. Cancel/invalidate allowed pending item; attempt forbidden used/historical change.

Expected: Correct effective job/salary/branch without rewriting historic payroll; replica transfer uses controlled cutover; invalid state refused.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### HR-006 — Manage external worker and internship lifecycle

Priority: P1 · Actor: HR / manager / EMPLOYEE-A · Fixture: F5;F7

Before: Distinct temporary worker and intern fixtures.

1. Create/start/finish external worker and internship.
2. Test invalid dates/unauthorized transition; print permitted attestation.

Expected: Correct lifecycle/payment eligibility; documents scoped; intern/external worker not silently treated as ordinary employee.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### HR-007 — Approve mission, pay expenses and print order

Priority: P1 · Actor: HR / manager / EMPLOYEE-A · Fixture: F5;F7

Before: Mission with budget/dates; finance actor and sufficient funds.

1. HR prepares and approves mission; print order.
2. Finance pays approved fee; repeat request.
3. Cancel eligible unpaid mission and test paid cancellation policy.

Expected: One correct payment/source; valid states only; document and audit retain approval/reason; no paid evidence deletion.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### HR-008 — Manage training and employment end

Priority: P1 · Actor: HR / manager / EMPLOYEE-A · Fixture: F5;F7

Before: Training event and departing employee with obligations.

1. Start/finish/cancel training.
2. Stop contract on approved date; try incompatible payroll/leave operations.
3. Reopen only if explicitly permitted and audit.

Expected: Lifecycle and end-date eligibility correct; obligations and prior records remain visible; no payroll for ineligible period by accident.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### HR-009 — Enforce salary visibility independently of personnel read

Priority: P0 · Actor: HR / manager / EMPLOYEE-A · Fixture: F5;F7

Before: Personnel reader without salary grant and HR salary reader.

1. Open list/dossier/export/document as each actor.
2. Inspect hidden-value leaks through sorting, totals or downloads.

Expected: Only authorized roles see salary; own payslip policy remains separate; no server response leaks a hidden salary.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

## Talencia payroll and scheduled rules

### PAY-001 — Assign earnings, deductions and period inputs

Priority: P0 · Actor: PAY-PREP / PAY-APPROVE / FINANCE / ACCOUNTANT · Fixture: F5;F3;F6

Before: Accountant-approved expected worksheet for employees A/B and joiner/leaver.

1. Create period and applicable pay-item assignments.
2. Include part-month, overtime/absence, taxable/non-taxable and employer components.
3. Verify inputs before simulation.

Expected: Correct period/contract eligibility and units; no silently inherited inputs from another company/period.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### PAY-002 — Simulate and independently reconcile payroll

Priority: P0 · Actor: PAY-PREP / PAY-APPROVE / FINANCE / ACCOUNTANT · Fixture: F5;F3;F6

Before: Frozen approved inputs and expected calculations.

1. Simulate both employees and boundary fixtures.
2. Compare line basis/rate/rounding, gross, deductions, employer liabilities and net.
3. Rerun unchanged.

Expected: Exact independent oracle match; deterministic results without paying anyone; rerun does not multiply slips.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### PAY-003 — Approve, close and preserve historical calculation

Priority: P0 · Actor: PAY-PREP / PAY-APPROVE / FINANCE / ACCOUNTANT · Fixture: F5;F3;F6

Before: Simulated slips; approver separate from preparer.

1. Approve valid slips; reject invalid fixture.
2. Close period/slips through authorized actor.
3. Attempt ordinary edit/delete/recalculation of frozen payroll.

Expected: Allowed chain and grant separation enforced; snapshot/source/rules preserved; closed historical values not silently changed.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### PAY-004 — Generate and release salary payments once

Priority: P0 · Actor: PAY-PREP / PAY-APPROVE / FINANCE / ACCOUNTANT · Fixture: F5;F3;F6

Before: Approved unpaid payroll with correct pay destinations and funds.

1. Generate payment drafts; preview totals.
2. Finance validates releases, retries and regenerates batch.
3. Inspect slips and bank/cash movements.

Expected: Approved net/obligations paid once; duplicates prevented; insufficient funds refuse cleanly; employee payment status reflects actual release.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### PAY-005 — Correct/reverse payroll payment without duplicate release

Priority: P0 · Actor: PAY-PREP / PAY-APPROVE / FINANCE / ACCOUNTANT · Fixture: F5;F3;F6

Before: Paid and draft payment fixtures; approved reversal policy.

1. Invalidate/cancel eligible payment with reason.
2. Try unauthorized/duplicate cancellation and regenerate/retry old request.

Expected: Original and reversal trail retained; amount/status/cash correct; original idempotency reference cannot cause a second payout.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### PAY-006 — Approve and recover loan or salary advance

Priority: P0 · Actor: PAY-PREP / PAY-APPROVE / FINANCE / ACCOUNTANT · Fixture: F5;F3;F6

Before: Approved principal and installment plan; separate approver/finance.

1. Request/approve/disburse loan; try self/unauthorized approval.
2. Include installment in payroll, retry payroll/payment and settle remaining amount.

Expected: Principal/disbursement/installments/remaining reconcile once; prior repayments not confused with new advance; no double deduction.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### PAY-007 — Schedule a future synthetic payroll rule

Priority: P0 · Actor: PAY-PREP / PAY-APPROVE / FINANCE / ACCOUNTANT · Fixture: F5;F3;F6

Before: Rule baseline flat100; authorized rule editor with MFA; future period.

1. Schedule immutable version flat200 with future effective start/reason.
2. Simulate periods before/at/after boundary, including non-calendar period start.
3. Inspect old snapshot.

Expected: Before uses100; eligible actual period start uses200; existing baseline/history unchanged; no code deployment needed for supported rule family.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### PAY-008 — Reject overlap and cancel future schedules safely

Priority: P0 · Actor: PAY-PREP / PAY-APPROVE / FINANCE / ACCOUNTANT · Fixture: F5;F3;F6

Before: Two successive future schedules and a used/started schedule fixture.

1. Try invalid dates, blank reason, overlapping window and unauthorized editor.
2. Add successor to open-ended predecessor.
3. Cancel latest, then attempt to cancel started/used/earlier-with-successor schedule.

Expected: Invalid schedules refused; predecessor closes day before successor; eligible latest cancellation restores predecessor; started/frozen-used version protected.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### PAY-009 — Distinguish rule scheduling from unscheduled configuration

Priority: P1 · Actor: PAY-PREP / PAY-APPROVE / FINANCE / ACCOUNTANT · Fixture: F5;F3;F6

Before: Requirements include tax scale/company/country families; another company profile.

1. Attempt supported future rule without changing old records.
2. Attempt required future scale/grid/global rate and other-country isolation.
3. Document any unsupported family.

Expected: Supported overlays preserve prior/foreign profiles; missing required family is FAIL/GAP and does not become a full NFR-16/T18 pass.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### PAY-010 — Expose only each employee own payslip

Priority: P0 · Actor: PAY-PREP / PAY-APPROVE / FINANCE / ACCOUNTANT · Fixture: F5;F3;F6

Before: Paid/closed A/B slips; ordinary employee session.

1. A opens/downloads own slip.
2. Try B UUID and payroll processing screens/export.
3. B repeats and HR compares totals.

Expected: Own document works; foreign/private slips and administrative processing refused; PDF total matches frozen source.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### PAY-011 — Produce payroll book, declarations and payment documents

Priority: P1 · Actor: PAY-PREP / PAY-APPROVE / FINANCE / ACCOUNTANT · Fixture: F5;F3;F6

Before: Approved simulated/paid values and reporting mappings.

1. Run all payroll report inventory rows and declaration export for period/branch.
2. Compare employee count/gross/deductions/employer/net to oracle; print payment/attestation.

Expected: Correct included states and mapping; appropriate format/schema checked by payroll owner; no claim of statutory correctness from balance alone.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### PAY-012 — Handle invalid formula/missing payroll reference and audit failure

Priority: P0 · Actor: PAY-PREP / PAY-APPROVE / FINANCE / ACCOUNTANT · Fixture: F5;F3;F6

Before: Controlled malformed formula, missing account/contract data and injected audit outage.

1. Attempt rule validation/simulation.
2. Correct inputs and retry same period.
3. Interrupt audit for a sensitive schedule write on disposable rig.

Expected: Plain error, no partial payroll/payment; correction retry works; required audit-sensitive write rolls back instead of silently accepting.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

## Equilibra accounting

### ACC-001 — Set fiscal year, accounts, journals and entry templates

Priority: P1 · Actor: ACCOUNTANT / AUDITOR / FINANCE · Fixture: F6;F3;F7

Before: Accountant-approved chart and journal/branch rights.

1. Create/open/current year; configure accounts/journals/templates with restrictions.
2. Try overlapping year/invalid account and unauthorized journal.
3. Start draft from template.

Expected: Valid reference setup; correct template lines; invalid dates/locks/scope refused; no posted journal yet.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### ACC-002 — Save draft and validate balanced entry

Priority: P0 · Actor: ACCOUNTANT / AUDITOR / FINANCE · Fixture: F6;F3;F7

Before: 10,000 debit/credit in open period and allowed journal.

1. Create draft with attachment; reopen/edit valid draft.
2. Attempt unbalanced, empty/invalid date or locked account/journal.
3. Correct and validate.

Expected: Only balanced eligible entry posts once with unique number/actor; rejected draft creates no posted money effect.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### ACC-003 — Prevent modification/unposting of posted original

Priority: P0 · Actor: ACCOUNTANT / AUDITOR / FINANCE · Fixture: F6;F3;F7

Before: Posted entry and legacy invalidation/edit privilege setting fixture.

1. Try header/line amount/account/date/branch edit, deletion, ordinary unpost and legacy route.
2. Reopen fiscal year and try again.

Expected: Original posted header/lines remain unchanged; legacy grant/setting and reopening do not bypass preservation.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### ACC-004 — Correct posted entry with inverse and replacement

Priority: P0 · Actor: ACCOUNTANT / AUDITOR / FINANCE · Fixture: F6;F3;F7

Before: Posted10,000 entry; authorized accountant and required reason.

1. Select correction; enter reason; prepare editable replacement.
2. Change approved account/amount and validate.
3. Compare original, inverse, replacement and report totals.

Expected: Original preserved; exact linked inverse plus valid replacement post atomically with actor/time/branch/reason; correct net balance.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### ACC-005 — Roll back invalid or unauditable correction

Priority: P0 · Actor: ACCOUNTANT / AUDITOR / FINANCE · Fixture: F6;F3;F7

Before: Prepared correction plus invalid replacement and controlled audit outage.

1. Attempt validation of invalid replacement.
2. Try changing/deleting inverse or clearing reason.
3. Simulate audit failure then valid retry after repair.

Expected: Neither half posts alone; original remains; inverse/reason protected; one complete valid retry after audit restored.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### ACC-006 — Preview and import every producer family once

Priority: P0 · Actor: ACCOUNTANT / AUDITOR / FINANCE · Fixture: F6;F3;F7

Before: Completed transport, commerce and payroll source fixtures with approved mappings.

1. Preview each source/period/branch.
2. Import and validate once.
3. Repeat same and overlapping source selection.
4. Trace source UUIDs/hash/date/journal.

Expected: No effects from preview; no duplicate posted import; correct accounts/amounts/branch/cutoff; source payments not repeated to fix a ledger issue.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### ACC-007 — Retest partial payroll import and resolve mapping normally

Priority: P0 · Actor: ACCOUNTANT / AUDITOR / FINANCE · Fixture: F6;F3;F7

Before: Payroll/tax treasury source and approved PAIE journal constraints.

1. Import payroll/payments/tax expense using supplied default mapping.
2. Inspect rejected/partial report.
3. Accountant supplies legitimate correction/mapping and revalidates under product procedure.

Expected: Mappings satisfy intended accounts/journal or defect recorded; no forced journal relaxation; drafts excluded from posted totals; no second salary/tax cash payment.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### ACC-008 — Preserve posted batches during correction/delete/reimport

Priority: P0 · Actor: ACCOUNTANT / AUDITOR / FINANCE · Fixture: F6;F3;F7

Before: Posted import batch with source lineage and mixed draft fixture.

1. Attempt edit/delete/invalidate posted batch using current actions.
2. Prepare permitted linked corrections; retry import.
3. Compare original entries and evidence.

Expected: Posted originals cannot disappear; action meaning is correction rather than destructive rewrite; no duplicated source posting.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### ACC-009 — Reconcile statements, journals, ledger and trial balance

Priority: P0 · Actor: ACCOUNTANT / AUDITOR / FINANCE · Fixture: F6;F3;F7

Before: Known posted/reversed/draft entries in two branches and cutoff dates.

1. Run each account statement, journal, general ledger, trial balance, balance sheet and result.
2. Compare independent ledger oracle, filters and exports.

Expected: Posted debit=credit; exact inclusion/cutoff/reversal treatment; drafts excluded as defined; accountant reviews account classification.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### ACC-010 — Close/reopen year repeatedly without erasing generated evidence

Priority: P0 · Actor: ACCOUNTANT / AUDITOR / FINANCE · Fixture: F6;F3;F7

Before: Balanced year, next year and approved closing/opening mappings.

1. Close; retain generated closing/opening UUIDs.
2. Reopen via approved path, then close/reopen again.
3. Compare original rows and linked balancing reversals.

Expected: Each cycle balanced; previous generated evidence retained; no hidden/deleted closings or duplicate final balances.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### ACC-011 — Scope ledger dashboard, imports, editor and reports

Priority: P0 · Actor: ACCOUNTANT / AUDITOR / FINANCE · Fixture: F6;F3;F7

Before: Branch-only accountant and explicit all-branches viewer.

1. Use no branch, own branch and explicit other-branch parameter for all ledger screens/downloads.
2. Attempt other journal and direct correction/validation.

Expected: Consistent assigned-scope defaults and totals; explicit forbidden branch/journal refused; unassigned data absent from imports and exports too.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### ACC-012 — Compete across fiscal years on PostgreSQL

Priority: P0 · Actor: ACCOUNTANT / AUDITOR / FINANCE · Fixture: F6;F3;F7

Before: Two actual DB connections and approved same/opposite-year edit operations.

1. Run opposite-year edits/closing operations concurrently under controlled timeout.
2. Inspect responses, locks, entry numbers and balances.

Expected: No deadlock/data loss or duplicate number; conflict resolves with controlled retry; include formerly SQLite-skipped test evidence.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

## Documents and physical printing

### DOC-001 — Select properties and freely arrange HTML layout

Priority: P0 · Actor: IT / document user / AUDITOR · Fixture: F7

Before: Document-specific property list and cloned test layout.

1. Copy one variable; select/copy several; copy all and paste into editor.
2. Reorder fields, add conditional/line loop, header/footer and CSS layout.
3. Preview, save and print real fixture.

Expected: Valid copyable syntax; chosen content/arrangement reflected in actual output; preview/source totals agree; no forced fixed template.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### DOC-002 — Resolve branch/user/company template and versions

Priority: P1 · Actor: IT / document user / AUDITOR · Fixture: F7

Before: Distinct company/branch/user templates and authorization.

1. Print as target users/branches; disable active choice to test fallback.
2. Change/version and restore allowed prior layout.
3. Print MOGHAMO equivalent.

Expected: Document resolves correct authorized template/fallback; versions retained; other company/user layout unchanged; no foreign property leakage.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### DOC-003 — Reject invalid template safely and handle long/missing data

Priority: P1 · Actor: IT / document user / AUDITOR · Fixture: F7

Before: Safe malformed markup/property sample and valid previous version.

1. Enter unsupported/mistyped property/template syntax.
2. Preview/save according to editor validation; test missing optional and long multipage lines.

Expected: Useful error or safe empty representation per contract; valid prior layout recoverable; no raw secret/internal fields, clipping or server traceback.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### DOC-004 — Verify every declared and discovered document

Priority: P0 · Actor: IT / document user / AUDITOR · Fixture: F7

Before: Complete document inventory and real source records.

1. Execute UP-04 for each type and each exposed preview/download/print route.
2. Check FR/EN, XAF/accents/date, page-break/total and source UUID.

Expected: Every type has individual evidence/result; permissions and financial values correct; unconfigured/unrenderable promised type is a defect.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### DOC-005 — Print real A4 and receipt output per workstation

Priority: P1 · Actor: IT / document user / AUDITOR · Fixture: F7

Before: Actual approved printers, paper widths and print helper.

1. Configure workstation routing.
2. Print100 representative receipts per supported model/connection and sample A4 docs.
3. Scan codes/check margins/cutter/logo; compare two workstations.

Expected: Readable correct layout and identity on actual hardware; workstation preferences do not corrupt another workstation; PDF alone is not a pass.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### DOC-006 — Recover printer disconnect and duplicate print request

Priority: P0 · Actor: IT / document user / AUDITOR · Fixture: F7

Before: Physical printer rig; same print-job identity.

1. Disconnect during print; reconnect and retry same job.
2. Try changed payload with same job ID and an unapproved origin in helper test setup.

Expected: One accepted job payload/print under retry contract; changed/unapproved request refused; reprint policy explicit; no second sale/payment.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

## Provider-confirmed Mobile Money

### MM-001 — Configure approved merchant and reject unsafe configuration

Priority: P0 · Actor: FINANCE / allowed collector / denied employee · Fixture: F8;F3

Before: Merchant contract, environment/currency and credentials supplied privately.

1. Configure fixed approved provider host/product and treasury.
2. Reopen form/export; try unsupported host/target/currency, missing product credentials and denied actor.

Expected: Secrets masked/excluded; unapproved/invalid configuration refused; sandbox EUR never masquerades as live XAF; real requests off until approved.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### MM-002 — Confirm successful collection independently

Priority: P0 · Actor: FINANCE / allowed collector / denied employee · Fixture: F8;F3

Before: Controlled provider success with exact amount/currency/payer/reference.

1. Create one intent and submit.
2. Poll authenticated provider status and inspect treasury before/after confirmation.
3. Retry submit/check/browser request.

Expected: Pending is not paid; verified success creates exactly one receipt with stable provider ID; no second effect on retry.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### MM-003 — Handle decline, uncertain submission and missing callback

Priority: P0 · Actor: FINANCE / allowed collector / denied employee · Fixture: F8;F3

Before: Controlled decline/timeout/delayed provider responses.

1. Submit each scenario; close browser/restart worker in disposable rig.
2. Reconcile original reference after delayed response.

Expected: No premature receipt; same durable reference retained; eventual verified success/decline recorded; unresolved state visible for review.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### MM-004 — Do not trust duplicate/unverified callback bodies

Priority: P0 · Actor: FINANCE / allowed collector / denied employee · Fixture: F8;F3

Before: Permitted callback test endpoint and controlled provider status.

1. Deliver duplicate/delayed callback notifications including unverified success-like body.
2. Inspect effects before/after independent status check.

Expected: Callback can prompt checking only; body alone never confirms money; duplicate notifications create no duplicate financial effect.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### MM-005 — Reject mismatched verified payment identity

Priority: P0 · Actor: FINANCE / allowed collector / denied employee · Fixture: F8;F3

Before: Controlled status response mismatch in amount/currency/payer/reference/financial ID.

1. Return each mismatched response in separate intent.
2. Reconcile and inspect receipt/state/diagnostic exposure.

Expected: No unverified receipt; bounded review/error state; no raw secret/phone in audit; unrelated intent cannot claim same provider transaction.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### MM-006 — Record one full linked refund including spent local funds

Priority: P0 · Actor: FINANCE / allowed collector / denied employee · Fixture: F8;F3

Before: Confirmed collection, refund product and approved reason; separate spent-balance fixture.

1. Request full refund and verify provider outcome.
2. Retry same refund; try second/partial/unauthorized refund.
3. Confirm refund after local funds already spent in controlled fixture.

Expected: One original-linked expense after verification; original retained; no second refund; actual verified debit recorded even if balance becomes negative and needs reconciliation.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### MM-007 — Prevent money from worker races or manual evidence mutation

Priority: P0 · Actor: FINANCE / allowed collector / denied employee · Fixture: F8;F3

Before: Two reconciliation workers; confirmed provider operation.

1. Run simultaneous polls/lease expiry retry.
2. Attempt ordinary edit/invalidate/delete of provider operation.
3. Attempt approved scoped peer push relabelling it MANUAL and changing/deleting it.

Expected: One financial effect; fencing/uniqueness respected; existing provider evidence cannot be relabelled/rewritten/deleted to bypass protection.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### MM-008 — Reconcile provider settlement and avoid duplicate source allocation

Priority: P0 · Actor: FINANCE / allowed collector / denied employee · Fixture: F8;F3

Before: Provider settlement statement and confirmed receipt/refund.

1. Match each provider reference/amount/fee/date to treasury.
2. Review pending/failed/review items.
3. Try consuming same funds again via manual invoice/ticket payment and inspect supported allocation boundaries.

Expected: Totals explain all differences; no duplicate manual cash to mirror provider receipt; absent automatic document allocation is recorded, not assumed.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### MM-009 — Record Orange and live-merchant acceptance honestly

Priority: P1 · Actor: FINANCE / allowed collector / denied employee · Fixture: F8;F3

Before: Release integration promises and provider environment list.

1. Confirm Orange remains safely disabled until approved adapter/contract.
2. Request end-to-end proof for each promised provider/environment and safe refund.

Expected: Disabled safety control may pass; unavailable contract blocks live trial; promised missing adapter is GAP. Neither state is recorded as passed integration acceptance.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

## Replication and disconnected operation

### SYN-001 — Provision explicit company/branch/node peer scope

Priority: P0 · Actor: OPERATOR / branch employees / conflict reviewer · Fixture: F9;F1;F4

Before: Clean branch database and approved model/FK graph.

1. Provision expiring scoped identity and bootstrap.
2. Compare allowed records with central; inspect another company/branch/configuration.

Expected: Only approved company/branch/reference graph present; no shared global-token fallback; schema/node identity recorded without credential values.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### SYN-002 — Refuse revoked, expired and mismatched peer

Priority: P0 · Actor: OPERATOR / branch employees / conflict reviewer · Fixture: F9;F1;F4

Before: Dedicated replica credentials, expired/revoked fixture and wrong schema.

1. Test connection with each identity state.
2. Try forged node/branch heartbeat and master-owned upstream write using approved endpoint fixtures.

Expected: Invalid identities/schemas/authority fail closed before data changes; no broad fallback or cross-node impersonation.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### SYN-003 — Reject foreign FK/media and oversized batch safely

Priority: P0 · Actor: OPERATOR / branch employees / conflict reviewer · Fixture: F9;F1;F4

Before: Operator-controlled protocol fixtures on isolated branch rig.

1. Submit mixed own/foreign-company or branch-linked entries; forbidden file path and master-owned entity.
2. Submit beyond configured batch/size bounds.
3. Inspect database/cursor/files.

Expected: Whole unauthorized unit rejected without partial foreign write/file effect; bounded controlled errors; current scoped legitimate queue remains recoverable.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### SYN-004 — Preserve historical scope when record changes branch

Priority: P0 · Actor: OPERATOR / branch employees / conflict reviewer · Fixture: F9;F1;F4

Before: Contract originally in A with old salary and foreign-bank reference; then approved B scope cutover.

1. Pull B from older cursor.
2. Inspect historical payloads and clean snapshot.
3. Verify legitimate B dependent records still arrive.

Expected: B receives only permitted historical/current payload/FKs, not A-only salary/reference snapshots; scoped dependents are not silently omitted.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### SYN-005 — Reconcile ownership transfer and old replica custody

Priority: P0 · Actor: OPERATOR / branch employees / conflict reviewer · Fixture: F9;F1;F4

Before: Paused source workflow and approved old-copy sanitization plan.

1. Record unsent work; revoke old peer; reconcile/preserve records.
2. Rebuild/provision clean scope and sanitize old copy under policy.
3. Verify no destructive transfer tombstone erases evidence.

Expected: Transfer procedure demonstrably handles already delivered data; incremental filtering is not misrepresented as disk-data erasure; audit/unsent work retained.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### SYN-006 — Run actual eight-hour local branch shift

Priority: P0 · Actor: OPERATOR / branch employees / conflict reviewer · Fixture: F9;F1;F4

Before: Powered branch-local server/LAN, WAN disconnect and50 sale IDs.

1. Disconnect WAN for 8 elapsed hours.
2. Distinct cashiers create50 cash sales, print receipts, consult stock freshness and record deliveries; HQ/other branch continue.
3. Log pending counts and time.

Expected: Local tasks complete without central internet; confirmed records retained; freshness/pending status truthful; no assumption a disconnected browser works without local server.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### SYN-007 — Reconnect fifty sales within five minutes without duplicates

Priority: P0 · Actor: OPERATOR / branch employees / conflict reviewer · Fixture: F9;F1;F4

Before: Completed SYN-006 source manifest and stable-link timestamp.

1. Reconnect and interrupt upload/reconnect once more.
2. Start stable-connectivity timer; wait for queues.
3. Compare50 IDs, stock, cash and documents independently at HQ.

Expected: All50 arrive exactly once within 5 minutes of stable link; no unexplained stale cursor/lost record/duplicate money.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### SYN-008 — Retain conflicting last-unit attempts and hold whole batch

Priority: P0 · Actor: OPERATOR / branch employees / conflict reviewer · Fixture: F9;F1;F4

Before: Two independently isolated branch attempts competing for final unit; paired moves.

1. Submit both attempts and a batch with linked stock movements.
2. Inspect conflict evidence, original quantities and queue/cursor before review.

Expected: Both attempts retained; conflicting batch held atomically; no timestamp winner silently discards an attempt or advances cursor past it.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### SYN-009 — Approve stock reconciliation and reject exact attempt safely

Priority: P0 · Actor: OPERATOR / branch employees / conflict reviewer · Fixture: F9;F1;F4

Before: SYN-008 evidence; physical/document reconciliation and scoped reviewer.

1. Try review/export without grant, wrong branch, blank reason and missing confirmation.
2. Record approved local-keep/reject decision and retry held batch.

Expected: Unauthorized/incomplete decisions refused; actor/reason retained; only explicitly rejected stock attempts skipped, other legitimate queued records replay once.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### SYN-010 — Recover bootstrap/cursor/tombstone and offline deletions

Priority: P0 · Actor: OPERATOR / branch employees / conflict reviewer · Fixture: F9;F1;F4

Before: Fresh branch with controlled failed batch, valid scoped deletion and legacy unknown-ownership sample.

1. Interrupt bootstrap/apply.
2. Retry and compare cursor/record counts.
3. Process valid tombstone and inspect unsupported one.

Expected: Failure does not acknowledge unapplied work; valid deletion scoped and replay-safe; unknown ownership hidden and queued for controlled reconciliation, never guessed across tenants.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### SYN-011 — Scope monitoring by company/branch and report real freshness

Priority: P0 · Actor: OPERATOR / branch employees / conflict reviewer · Fixture: F9;F1;F4

Before: Two company queues/batches/conflicts and disabled capture fixture.

1. Open status as branch/company users.
2. Compare pending/last-sync/last-stock time to operator evidence.
3. Disable capture and induce failed/stuck upload.

Expected: No other tenant/branch history; disabled/disconnected/stale conditions visible; status does not falsely imply every source was captured or synced.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

## Backup, restore and platform operations

### OPS-001 — Schedule fifteen-minute backups and observe actual jobs

Priority: P0 · Actor: OPERATOR / IT / authorised restore owner · Fixture: F9;F6;F7

Before: Configured policy, running scheduler/worker and isolated storage.

1. Select15-minute schedule and observe due execution over multiple intervals.
2. Trigger manual backup; inspect job progress, files, retention/quota and failure notification.

Expected: Actual cadence/fresh files demonstrated; no overlapping duplicate jobs; a configured timer alone is not RPO evidence.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### OPS-002 — Create/download/import controlled module data/file archives

Priority: P0 · Actor: OPERATOR / IT / authorised restore owner · Fixture: F9;F6;F7

Before: Approved module and scoped data/files/audit/drafts.

1. Create data and file archives; download with allowed/denied users.
2. Inspect integrity through standard tool; import same-company supported archive.
3. Try wrong company/module/type/version and changed bytes.

Expected: Correct scope/content; invalid archive refused before changing live records; secrets/session/lease state not replayed into running install.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### OPS-003 — Preserve posted/provider/audit/draft/outbox evidence in live restore

Priority: P0 · Actor: OPERATOR / IT / authorised restore owner · Fixture: F9;F6;F7

Before: Older archive and newer posted/accounting/provider/local work on disposable restore rig.

1. Attempt restore that would rewind/remove posted entries, confirmed merchant evidence or change audit identity.
2. Test valid restoration of missing evidence and equal original timestamp.

Expected: Protected rewrites/removal refused transactionally; newer audit/drafts/local queues retained; equal originals not needlessly rewritten; audit failure rolls back.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### OPS-004 — Prove native disaster recovery in clean environment

Priority: P0 · Actor: OPERATOR / IT / authorised restore owner · Fixture: F9;F6;F7

Before: Encrypted full database/media/key backup, off-host copy and approved recovery rig.

1. Record pre-failure confirmed/unsynced IDs and times.
2. Restore to clean host; recover keys/media/worker/replica state safely.
3. Compare all oracles and time service restoration.

Expected: Measured usable recovery≤4 hours and central loss≤15 minutes; unsynced branch work separately reconciled; no lost confirmed records or secret/key omission.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### OPS-005 — Restart after abrupt power loss during a save

Priority: P0 · Actor: OPERATOR / IT / authorised restore owner · Fixture: F9;F6;F7

Before: Dedicated hardware rig and owner approval; acknowledged and in-flight transactions.

1. Interrupt terminal, then branch server in separate controlled trials.
2. Restart offline; inspect confirmed saves and interrupted checkout before retry.

Expected: Confirmed saves durable; interrupted status determinable; no partial stock/cash/ledger effect or blind duplicate retry.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### OPS-006 — Verify encryption, key custody and lost-device controls

Priority: P0 · Actor: OPERATOR / IT / authorised restore owner · Fixture: F9;F6;F7

Before: Security owner with deployment evidence and disposable device.

1. Inspect TLS and encrypted disks/media/backups/offline copies through approved configuration evidence.
2. Test supervised credential revocation/access expiry and recovery on lost-device fixture.

Expected: Required at-rest/in-transit scope covered; key escrow usable separately; revoked future access stops; cached-data erasure limits documented. No cryptographic cracking is part of this test.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### OPS-007 — Upgrade and roll back without losing transactions

Priority: P0 · Actor: OPERATOR / IT / authorised restore owner · Fixture: F9;F6;F7

Before: Approved signed package, native snapshot and rollback rig.

1. Record balances/UUIDs; upgrade through permitted workflow.
2. Induce controlled failed upgrade and execute rollback; check transactions created around cutover.

Expected: Schema/code/data compatible; failure recoverable; no lost/duplicated transactions or weakened permissions; operator-only actions logged.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### OPS-008 — Claim backup jobs once with competing PostgreSQL workers

Priority: P0 · Actor: OPERATOR / IT / authorised restore owner · Fixture: F9;F6;F7

Before: Independent workers/connections on intended DB.

1. Queue one durable job; start two claimers.
2. Interrupt lease owner, retry after expiry and inspect result/attempt history.

Expected: One effective completion; stale worker cannot overwrite newer outcome; retry records honest attempt state.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### OPS-009 — Alert on failed backups, stuck queues and pending payments

Priority: P1 · Actor: OPERATOR / IT / authorised restore owner · Fixture: F9;F6;F7

Before: Monitoring operator with thresholds and delivery sink.

1. Induce each controlled fault and observe dashboard plus actual external alert.
2. Acknowledge/escalate and resolve.
3. Verify recovery alert and no secret payload.

Expected: Correct responsible person receives timely actionable notification; no false success from merely creating an internal log entry.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### OPS-010 — Measure availability and critical support response

Priority: P1 · Actor: OPERATOR / IT / authorised restore owner · Fixture: F9;F6;F7

Before: Separate central/branch monitors,30-day history and incident drill owner.

1. Review complete month with exclusions/timing definitions.
2. Simulate blocked branch and page support during local opening hours; measure acknowledgement.

Expected: Central monthly target 99.9% assessed from real evidence; branch outages distinct; critical acknowledgement≤30 minutes or exception explicitly not accepted.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### OPS-011 — Approve hosting/privacy/retention and full cost

Priority: P1 · Actor: OPERATOR / IT / authorised restore owner · Fixture: F9;F6;F7

Before: Named legal/security/finance/support owners and deployment map.

1. Map live data/logs/backups/support access and approvals.
2. Retrieve approved aged ledger/supporting records through migration.
3. Review3-year XAF current/projected quotation, training and exit costs.

Expected: Named approvals and readable retention evidence supplied; no self-certified legal compliance; all stated equipment/power/connectivity/fees/support/migration/exit costs included.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

## Portability and migration

### POR-001 — Export paged scoped evidence with stable identities

Priority: P0 · Actor: CADMIN / denied employee / migration owner · Fixture: F7;F6;F9

Before: Authorised company superuser and explicit export/audit rights; records/files.

1. Export selected modules/branch with small page.
2. Follow next_cursor with same scope until empty.
3. Inspect UUIDs/exact amounts/audit links/file bytes; reject changed-scope cursor.

Expected: Complete intended page chain; correct source IDs and exact values; no private/foreign rows or credentials; auditable export.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### POR-002 — Import identical bundle twice for encrypted inspection

Priority: P0 · Actor: CADMIN / denied employee / migration owner · Fixture: F7;F6;F9

Before: Valid complete same-company ZIP and clean inspection workspace.

1. Upload same bytes twice through actual browser.
2. Compare receipt count/hash and download retained copy.
3. Check operational invoice/payment/ledger counts before/after.

Expected: One encrypted inspection receipt/copy; byte/link integrity; zero operational posting. Browser upload/download must actually be exercised by QA even if developer automation was limited.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### POR-003 — Reject malformed, foreign and oversized inspection archives

Priority: P0 · Actor: CADMIN / denied employee / migration owner · Fixture: F7;F6;F9

Before: Isolated samples with wrong company, missing file link, checksum mismatch and excess bounds.

1. Attempt each upload with allowed actor.
2. Remove import/audit grant and retry valid file.
3. Inspect receipts/storage/operational counts.

Expected: Controlled refusal before receipt/operational activation; no file path escape or credential exposure; rights enforced; quota failures explained.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### POR-004 — Migrate a full month into prepared operational destination twice

Priority: P0 · Actor: CADMIN / denied employee / migration owner · Fixture: F7;F6;F9

Before: Approved adapter/destination; complete month of source transaction/file/audit exports.

1. Map/validate all source IDs and dependencies.
2. Import twice into isolated operational destination.
3. Compare totals, links, attachments/audit and active financial effects.

Expected: IDs/amounts/documents/history survive; second import no duplicates; unresolved adapter/capability is FAIL/GAP or dependency BLOCKED, never satisfied by inspection-only upload.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

## Cross-module integration

### INT-001 — Trace transport revenue through cash and general ledger

Priority: P0 · Actor: Normal preparer/approver/finance/accountant actors · Fixture: F1–F9

Before: Ticket, baggage and parcel lifecycle including one refund.

1. Finish each source/cash collection/refund.
2. Import approved source selection into ledger.
3. Match original IDs/amounts/branch/date and reports.

Expected: One financial source effect and correct ledger lineage; no recharging to repair import; all modules and cash agree.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### INT-002 — Trace commercial goods and money through accounting

Priority: P0 · Actor: Normal preparer/approver/finance/accountant actors · Fixture: F1–F9

Before: Purchase/receipt/invoice/payment and sale/delivery/credit/receipt.

1. Complete both chains as distinct staff.
2. Import eligible invoice/settlement/stock sources.
3. Reconcile inventory/cost/partner/cash/ledger.

Expected: Correct timing and classification; no double stock/cash from conversion/import; credits/refunds and source IDs reconcile.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### INT-003 — Trace HR change→payroll→payment→ledger→employee slip

Priority: P0 · Actor: Normal preparer/approver/finance/accountant actors · Fixture: F1–F9

Before: Approved career/leave event, payroll and funds.

1. Apply event; compute/approve/pay with separate people.
2. Import payroll/payment sources; employee opens own slip; reconcile taxes/liabilities.

Expected: Correct effective period/snapshot, one payment and ledger import; private slip matches frozen payroll; default mapping gap exposed.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### INT-004 — Reconcile the full seven-day company cycle

Priority: P0 · Actor: Normal preparer/approver/finance/accountant actors · Fixture: F1–F9

Before: All role/date execution rows with independent opening oracles.

1. Execute all seven daily scenarios in plan.
2. Each day carry stock/cash/open work forward.
3. Final manager/accountant review each pending item and report.

Expected: Every module/person exercised; no unexplained money, stock, payroll or ledger difference; remaining drafts/incidents/payments/queues explicitly owned.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### INT-005 — Isolate company-wide configuration effects

Priority: P0 · Actor: Normal preparer/approver/finance/accountant actors · Fixture: F1–F9

Before: Amour/MOG profiles and future rule/layout/rate changes.

1. Apply approved change only in Amour.
2. Create eligible new records and view old records in both companies; compare receipts/slips/ledger.

Expected: Only intended new records/scope affected; old evidence and other company/country configuration unchanged.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

## Performance, localisation and accessibility

### NFR-001 — Measure100 searches on real weak-network phone

Priority: P0 · Actor: QA engineer /10 representative staff / operations owner · Fixture: F0–F9

Before: Representative phone, realistic data,1 Mbps/300 ms shaped test WAN.

1. Run100 independently timed product searches to usable rendered result.
2. Capture all durations and transfer bytes, errors and device/browser/build.

Expected: At least 95/100 below 3 seconds; traffic recorded; HTTP helper timing alone does not satisfy rendered search requirement.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### NFR-002 — Run twice agreed peak users with month-end reports

Priority: P0 · Actor: QA engineer /10 representative staff / operations owner · Fixture: F0–F9

Before: Production-like PostgreSQL and signed peak P/task mix/dataset.

1. Execute2×P concurrent realistic users while payroll/ledger/month-end reports run.
2. Include final seat/funds/duplicate checkout/worker races.
3. Reconcile all expected source IDs and latency.

Expected: No lost/duplicated transactions or unexplained balances; search target maintained; errors/locks and realistic throughput recorded.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### NFR-003 — Run essential tasks on actual supported equipment

Priority: P1 · Actor: QA engineer /10 representative staff / operations owner · Fixture: F0–F9

Before: Actual entry-level Android, low-end PC, agreed browsers and scanners/printers.

1. Execute sale/return/receive/self-service/approval/report on each supported combination.
2. Test narrow layout/slow device and scan input.

Expected: Essential workflows usable with readable controls; no clipped/unreachable form values or device-specific transaction loss.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### NFR-004 — Complete same critical workflows in FR and EN

Priority: P0 · Actor: QA engineer /10 representative staff / operations owner · Fixture: F0–F9

Before: Fresh language-specific executions and accented/long data.

1. Repeat sell/refund/parcel/POS/payroll/ledger/document/export/error flows in each language.
2. Check XAF, decimal/grouping, dates and accented names.

Expected: Equivalent meaning/action/results; no incorrect currency/date or untranslated critical error; each output type independently checked.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### NFR-005 — Work with keyboard, zoom and textual payment state

Priority: P1 · Actor: QA engineer /10 representative staff / operations owner · Fixture: F0–F9

Before: Keyboard-only user,200% zoom and non-colour review.

1. Navigate/login/fill/validate/cancel modal and correct an error without mouse.
2. Enlarge text; read pending/paid/failed status without relying on colour.

Expected: Visible focus and labels, logical order/no trap, operable controls, plain errors and explicit textual status; no hidden essential action.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### NFR-006 — Observe10 users after limited training

Priority: P0 · Actor: QA engineer /10 representative staff / operations owner · Fixture: F0–F9

Before: 10 representative staff,≤2 hours training and both preferred languages.

1. Each independently completes sale and return using approved manuals.
2. Observe without assistance; time routine sale and record mistakes/stops.

Expected: At least 9/10 succeed unaided; routine sale aim<30 seconds reported separately; developer walkthroughs not counted.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.

### NFR-007 — Assess cloud/on-premises/hybrid choice against actual gates

Priority: P1 · Actor: QA engineer /10 representative staff / operations owner · Fixture: F0–F9

Before: Selected topology, data-location approval and branch trial evidence.

1. Match each deployment claim to continuity/recovery/cost/security/performance proof.
2. Demonstrate what happens when WAN, central or local server is unavailable.

Expected: Chosen topology meets documented gates or shortfalls remain open; cloud availability not confused with offline local browser availability.

Record: actual result, source IDs, before/after effects, evidence, status and defect links.
