# Cameroon ERP requirements: implementation assessment

**Historical baseline.** See the [20 December remediation status](cameroon-remediation-status-2026-12-20.md) for current behavior and remaining acceptance gates.

Date: 18 December 2026. Code reviewed: `f22fd00`.

Reference: the workspace document `erp/Cameroon-ERP-Requirements.md`, including NFR-01–20 and acceptance tests T01–T18. This requirements document was present locally as an untracked file during review.

## Conclusion

**The application follows parts of the proposed architecture and business controls, but it does not yet satisfy the full requirements document.** It should not be represented as having passed the document's production acceptance gate.

There are implemented foundations, confirmed implementation gaps, and operational acceptance tests that have never been demonstrated by the evidence reviewed. A passing unit test is evidence for its particular behavior, not proof of an eight-hour branch trial, regulatory conformity, production encryption, or a recovery-time commitment.

This assessment changes no application behavior. Diagnostics use disposable SQLite test databases; no production transaction or company record was modified.

## Coverage of all twenty requirements

**Partial** means relevant functionality exists but the entire criterion is unmet or unverified. **Gap** means a concrete required control is absent or contradicted by the implementation. **Unverified** means the required measurement or operational evidence was not found; it does not mean the application necessarily fails that measurement.

| ID | Assessment | Implementation and remaining acceptance work |
| --- | --- | --- |
| NFR-01 Offline availability | Partial | A branch can run the full server locally with SQLite and LAN clients; business transactions can be created without contacting a central service. This requires a powered, provisioned branch server and local network. It is not a standalone offline phone/browser application. No witnessed eight-hour, fifty-sale cash/receipt/delivery trial proves the full criterion. Stock/price freshness is not established in the routine sale screen. |
| NFR-02 Power recovery | Partial | Database transactions, UUIDs, numbering and some request-replay protections exist. Actual abrupt power-loss recovery and a cashier-facing interrupted-sale reconciliation procedure remain untested. The existence of a Draft model does not establish a general 15–30-second transaction-form autosave mechanism; no such general mechanism was found. |
| NFR-03 Synchronization | Partial | Durable change capture, UUID upserts, cursors, batches, retries and failed-batch acknowledgement safeguards exist. The fifty-sales/five-minute target and reconnect interruption trial are unmeasured. JSON uploads are not compressed or resumable by file chunk. Peer authorization has serious gaps described below. |
| NFR-04 Weak-network performance | Unverified | No benchmark establishes 95/100 product searches below three seconds at 1 Mbps/300 ms on a representative phone. No data-bundle consumption measurement was found. |
| NFR-05 Integrity | Partial | Atomic services, UUID identities, database constraints, stock checks, entry balancing and version checks protect several workflows. Generic replication applies row snapshots using timestamp precedence; it does not demonstrate an offline stock-allocation/conflict-review process preserving two simultaneous attempts to sell the final unit. Numeric display references across independent branch nodes also need the multi-node trial. |
| NFR-06 Security | Gap | Individual accounts, granular profiles, company/branch filtering, session controls and password hashing exist. No application MFA flow or demonstrated external privileged-user MFA enforcement was found. Backups/secrets are encrypted, but that does not encrypt the branch SQLite database and all media. Device identity, expiring offline device access and per-device sync revocation are not demonstrated. Shared sync authorization is not company/site scoped. |
| NFR-07 Backup/recovery | Gap | AES-GCM encrypted archives, integrity verification, restore functionality, legal hold and queued backup jobs exist. Configurable backup frequencies run from daily upward; defaults are weekly data and monthly files. This mechanism alone cannot deliver a fifteen-minute central RPO. No deployed continuous recovery/PITR, off-host isolation, key-escrow drill, quarterly restore evidence, four-hour RTO measurement or protection of all unsynchronized branch data was provided. |
| NFR-08 Usability | Unverified | Compact forms, task manuals, search and a POS workflow exist. The required ten-person training study, nine successful unaided users, and under-thirty-second routine sale are not established by developer walkthroughs. |
| NFR-09 Cost | Unverified | Licensing and commercial package configuration exist. No complete three-year XAF total-cost quotation covering projected volumes, equipment, power, connectivity, support, migration and exit was found. |
| NFR-10 Devices | Partial | Responsive browser interfaces and a workstation print helper exist. Browser/PDF checks do not prove essential workflows on the actual 2 GB Android phones, low-end computers and physical printers intended for deployment. |
| NFR-11 Auditability | Gap | Accounting closing, balanced validation, original-linked reversals, explicit accounting audit emission and application-level append-only audit records exist. However, validated entries can be invalidated back to drafts, and an optional setting permits editing/revalidating them by replacing their lines. This contradicts the document's strict original-preservation expectation. Audit emission generally permits a business action to continue if writing the audit fails. No tamper-evident off-host/database-enforced audit archive or mandatory approval chain for every sensitive correction is demonstrated. |
| NFR-12 FR/EN and XAF | Partial | French/English interface and document translation, XAF handling and timezone-aware rendering are implemented and regression tested. Full parity across every sale/return/error/export/document workflow still needs the document's representative-user and printed-output acceptance trial. |
| NFR-13 Integrations | Gap | MOMO/TRANSFER payment labels and internal payment replay protections exist. No working MTN MoMo/Orange Money collection API, authenticated notification handler, missing-callback status query and provider-linked reversal lifecycle was found. Recording a payment as Mobile Money is not independent provider confirmation. Bank statement reconciliation is also not equivalent to provider retry/reversal integration. |
| NFR-14 Scale | Unverified | PostgreSQL configuration and application-level constraints are present. No twice-peak-user test with simultaneous month-end reports establishes the throughput, loss, duplication and search-latency criteria. SQLite test results do not establish PostgreSQL concurrency behavior. |
| NFR-15 Maintenance/support | Partial | Signed module packages, schema checks, maintenance controls and pre-operation backups support maintenance. A successful isolated update test does not establish a full production code/database rollback without lost transactions. Local-hours support ownership and a thirty-minute critical-incident acknowledgement commitment require operational evidence. |
| NFR-16 Future rule changes | Partial | Administrators can configure payroll rules, rates, tax scales and document/business settings. Payroll calculations retain configuration/version snapshots. General country/company/effective-date scheduling is not implemented for tax scales and rates: the core rule/scale models have current mutable values rather than a complete future-dated selection mechanism. A career-move effective date does not meet this tax-rule requirement. |
| NFR-17 Portability | Partial | CSV/PDF/report exports, audit export and encrypted data/file backups exist. Generic CSV import/export has a small explicit target allowlist, rather than a complete transaction/attachment/audit migration format. No full-month, import-twice migration round trip proves UUIDs, document links and totals survive. Module logical data backups explicitly exclude AuditEvent, so those archives alone are not a complete historical audit export. Generic routine exports also need their intended branch/owner authorization reviewed. |
| NFR-18 Monitoring | Partial | Replication status, pending changes, conflicts, failed backup notifications and job history exist. No separate measured branch/central availability history, monthly 99.9% evidence, external alerting drill, or provider-pending-payment monitor was found. Deployment must also actually supervise workers and schedule backups. |
| NFR-19 Deployment | Partial | Local SQLite and PostgreSQL/server settings support a hybrid design. No selected production deployment was demonstrated against all continuity, recovery, cost and data-location requirements. Architecture instructions describe the intended setup; they do not prove that setup is installed, encrypted and monitored. |
| NFR-20 Accessibility | Partial | The interface contains keyboard/focus handling, form labels and textual statuses in several workflows. No complete keyboard-only, zoom, non-colour payment-state and error-recovery audit proves coverage across the essential workflows. |

## Findings that block an unqualified acceptance claim

### 1. Replication grants broad trusted-peer authority

`apps/sync/views.py` checks one shared bearer token and schema fingerprint. Its snapshot and pull are not authorized per company or branch, and incoming writes are not tied to a peer's permitted site/company/model direction. `apps/sync/apply.py` suppresses local capture/guards while applying supplied rows.

Two disposable diagnostics confirmed the actual behavior:

1. After creating two fictitious companies, a single authenticated peer snapshot returned both companies.
2. A peer push changed a branch configuration record designated as master-owned/DOWN.

These are observations of gaps, not acceptance passes. The normal web user's role checks are a separate boundary. A fully trusted replica can consequently have broader access than an ordinary branch operator. This is especially unsuitable as an assumed isolation boundary for shared hosting or a compromised/revoked branch device.

The required design needs explicit peer/site identities, restricted scopes and directions, revocation, and a decision about which data a branch replica may physically possess.

Evidence: [sync endpoints](../apps/sync/views.py), [apply engine](../apps/sync/apply.py), [direction declarations](../apps/sync/registrations.py), [diagnostic probes](cameroon-requirements-checks/probes.py).

### 2. Backups do not establish the stated disaster-recovery target

The built-in schedule's shortest interval is daily. Running the scheduler every fifteen minutes only checks whether a daily/weekly/monthly backup is due; it does not change the backup interval to fifteen minutes. External continuous database recovery could close this gap, but none was demonstrated.

Encrypted archive creation and a passing disposable restore test are useful foundations. They do not prove production RPO/RTO, an isolated off-host copy, encryption/key custody, media/audit recovery or recovery of sales that have never synchronized.

Evidence: [frequency choices](../apps/plateforme/models.py), [backup scheduling/retention](../apps/plateforme/services/backups.py), [archive encryption](../apps/plateforme/services/archive.py), [operational limits](operations.md).

### 3. Validated-entry corrections are less strict than the requirements

`AccountingSettings.allow_edit_validated` defaults to false, which is a good default. Nevertheless, when enabled, `save_entry` changes a validated entry to draft, deletes/replaces its original lines and revalidates the same entry. There is also an explicit invalidation route in an open year. A reversal linked through `reversal_of` is implemented, but it is not the sole correction mechanism.

For the supplied specification's preservation requirement, verify an immutable posted-entry policy and original-linked corrections with preserved before/after evidence. Do not describe application instance-level audit save/delete guards as storage-level tamper protection. Legal certification of accounting behavior is outside this technical assessment.

Evidence: [accounting settings and models](../apps/accounting/models.py), [save/invalidate/reverse services](../apps/accounting/services.py), [audit model](../apps/audit/models.py), [audit failure behavior](../apps/audit/services.py).

### 4. Internal payment idempotency does not replace Mobile Money confirmation

Tests protect several internal payment, stock, POS and accounting effects against replay. The missing pieces are the actual provider boundaries: independent status lookup, authenticated delayed/duplicate callbacks, persisted provider references and exactly-once linked reversals. The worked branch trial's provider steps cannot be completed with payment-mode labels alone.

Evidence: [payment mode definitions](../apps/ticketing/models.py), [internal payment replay tests](../apps/business/tests/test_payment_replays.py), [request replay tests](../apps/business/tests/test_request_idempotency.py).

### 5. Regulatory and operational evidence remains open

The supplied document calls for long-term readable accounting records, privacy/data-transfer controls, locally validated tax/CNPS settings and applicable payment obligations. Technical features alone cannot establish those operational facts. The backup retention policy preserves recent/monthly archives and explicit legal holds; it does not by itself enforce a ten-year records archive.

No reviewed evidence established a production data-flow/hosting/support inventory, transfer authorizations, accountant sign-off on deployed effective rates/formats, or a ten-year archival readability/migration drill. These are open verification items under the supplied requirements, not a conclusion about the current content of external law.

## Acceptance checklist disposition

No T01–T18 test is marked fully passed by this review. Several contain tested subcomponents, but each also includes a field, hardware, provider, operational or cross-system condition not demonstrated here.

| Tests | Current disposition |
| --- | --- |
| T01–T03 | Local-node/sync foundations exist; full outage, abrupt restart, fifty-sale reconnect timing and reconciliation trial still required. |
| T04 | Offline final-unit allocation/conflict handling is not demonstrated by local stock validation or timestamp-based row replication. |
| T05 | Prescribed network/phone benchmark not run. |
| T06 | Blocked by missing provider confirmation/reversal integration. |
| T07–T09 | Role/session foundations exist; privileged MFA, device/storage protection and per-peer company/site restrictions are incomplete. Hosting/privacy approval evidence remains open. |
| T10 | Accounting safeguards exist, but mutable validated-entry paths conflict with strict preservation. |
| T11 | Ten-year readable ledger/supporting-document retrieval after migration not demonstrated. |
| T12 | Disposable restore path exists; complete timed clean-environment disaster drill and local reconciliation not demonstrated. |
| T13 | French/English developer/regression checks exist; representative ten-person sale/return study not performed. |
| T14 | Status/notifications exist; month of measured availability and support drill not demonstrated. |
| T15 | Exports exist; complete month transaction/document double-import round trip not demonstrated. |
| T16 | Update/backup components exist; no-loss rollback drill and three-year XAF cost evidence remain open. |
| T17 | Prescribed concurrent peak-load/reporting test not run. |
| T18 | General future-dated, isolated country tax-profile scheduling is incomplete. |

## Recommended order before acceptance

1. Restrict synchronization by peer/site/company/direction; add privileged MFA; establish encrypted branch/server storage and device revocation.
2. Define and enforce preservation of posted accounting records and linked corrections; establish durable audit recovery and retention.
3. Establish central point-in-time recovery/off-host backups and protected branch queues, then measure the required recovery drill.
4. Integrate and test each actual Mobile Money provider, including status lookup and reversals.
5. Execute the document's branch trial and T01–T05 with real branch hardware and disrupted connectivity; define offline stock-conflict handling.
6. Complete future-dated tax configuration, full portability checks, accessibility/user trials, peak load, monitoring/support evidence, privacy review and XAF ownership-cost assessment.

The immediate practical next acceptance milestone is the document's worked branch trial: stock 5 units, cash 20,000 XAF, Mobile Money 30,000 XAF, gross sales 50,000 XAF, two completed sales and one confirmed provider payment, with an empty queue. Those figures are specified expected values, not observed results of this review.

## Verification performed

The selected regression run completed with **128 passed, 3 skipped, no failures**. The skipped checks require independent PostgreSQL connections/locks. Two additional diagnostic assertions reproduced the shared-peer authorization gaps; these are findings, not compliance passes.

See [verification evidence](cameroon-requirements-checks/README.md) for the exact test scope, diagnostic interpretation and limits. This review makes no claim to have run live provider calls, a real power cut, an eight-hour outage, a production restore, or a legal certification.
