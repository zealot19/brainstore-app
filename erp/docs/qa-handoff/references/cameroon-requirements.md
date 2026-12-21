# ERP non-functional requirements for Cameroon and other African markets

**The first acceptance test is whether a branch can keep selling during an internet outage, recover from a power cut and reconcile every sale exactly once.** A cashier should be able to tell which transactions the ERP saved, which still need to sync and which payments still need confirmation.

This specification assumes a small or medium-sized business with physical branches, stock and cash or Mobile Money payments. It applies to a vendor evaluation or a new ERP build. Adapt the branch tests to the operations your organisation actually performs.

## Why these requirements matter in Cameroon

- **Electricity.** In 2024, 93.31% of firms surveyed in Cameroon reported electrical outages. Test recovery on the equipment employees use. [World Bank Enterprise Surveys][power]
- **Connectivity.** Mobile connections accounted for more than 99% of active internet subscriptions in Cameroon in 2024. The telecom regulator has also reported recurring network outages. Test with a weak signal and a limited data bundle. [ART annual report, p. 51][mobile], [ART network audit][audit]
- **Payments.** The CEMAC payment network connects mobile accounts, banks and merchants. MTN documents that its payment platform sends a callback only once. If a notification is lost, the ERP needs another way to verify the transaction. [BEAC payment systems][beac], [MTN MoMo callback guidance][mtn]

## 1. Requirements and acceptance criteria

**Critical** requirements should pass before the affected operation goes live. **High** requirements should be assessed before signing a contract and tested before the relevant rollout. The numerical service targets below are proposed engineering benchmarks. Adjust them to branch volumes, outage duration, operating hours and budget. Section 3 identifies legal requirements separately.

| ID | Quality | Proposed acceptance criterion | Priority |
| --- | --- | --- | --- |
| NFR-01 | Offline availability | A powered branch can record cash sales, issue receipts, consult cached stock and record deliveries for an 8-hour shift without internet. | Critical |
| NFR-02 | Power failure recovery | After an abrupt restart, all confirmed saves remain intact. The cashier can check whether an interrupted sale completed before retrying. | Critical |
| NFR-03 | Synchronisation | After a stable connection returns, 50 queued sales reach headquarters within 5 minutes. Reconnecting twice creates no duplicates. | Critical |
| NFR-04 | Low-bandwidth performance | At least 95 of 100 product searches finish within 3 seconds at 1 Mbps and 300 ms round-trip delay on a representative phone. | Critical |
| NFR-05 | Data integrity | Every transaction has a unique reference. Concurrent edits preserve a history. Conflicting stock movements trigger a defined resolution process. | Critical |
| NFR-06 | Security | Each employee uses an individual account. Permissions restrict access by role and branch. Privileged users require multifactor authentication. Encrypt data in transit and at rest, including offline copies. | Critical |
| NFR-07 | Backup and recovery | Restore central operations within 4 hours with at most 15 minutes of central data loss. Test isolated, encrypted backups quarterly. Protect unsynchronised records separately. | Critical |
| NFR-08 | Usability | After up to 2 hours of training, at least 9 of 10 representative staff complete a sale and a return unaided. Aim for a routine sale in under 30 seconds. | Critical |
| NFR-09 | Affordability | Obtain a 3-year cost in XAF for current and projected usage. Include equipment, backup power, data, hosting, licences, training, support and migration. | Critical |
| NFR-10 | Device compatibility | Run essential tasks on the actual entry-level Android phones, computers, browsers and receipt printers used at the branch. | Critical |
| NFR-11 | Auditability | Preserve validated accounting entries. Link corrections to the original record and capture the user, time, branch, reason and approval. Include administrator actions. | Critical |
| NFR-12 | Localisation | Users can complete the same workflows in French and English. Receipts, errors and exports display correct XAF totals, dates and accented names. | Critical |
| NFR-13 | Interoperability | Mobile Money, bank and file integrations tolerate retries, delayed replies and reversals. Each confirmed payment has one financial effect. | High |
| NFR-14 | Scalability | At twice the expected peak number of concurrent users, month-end reports can run without lost transactions or a breach of the agreed search target. | High |
| NFR-15 | Maintainability | Demonstrate an upgrade and rollback without losing transactions. Provide support during local opening hours and acknowledge critical incidents within 30 minutes. | High |
| NFR-16 | Configurability | An authorised administrator can schedule a tax or business rule change without modifying code or recalculating past transactions. | High |
| NFR-17 | Data portability | Export transactions, attachments and audit history in documented formats. Verify that identifiers, amounts and document links survive migration. | High |
| NFR-18 | Monitoring | Measure central uptime and branch availability separately. Target 99.9% monthly central uptime. Alert staff to stuck uploads, failed backups and unresolved payments. | High |
| NFR-19 | Deployment flexibility | Demonstrate that the chosen cloud, on-premises or hybrid setup meets branch continuity, recovery, cost and data-location requirements. | High |
| NFR-20 | Accessibility | Staff can navigate with a keyboard, enlarge text, interpret payment states without colour and recover from errors using plain-language instructions. | High |

## 2. Operating during disruptions

### Offline work and recovery

A practical design gives each branch encrypted local storage and a queue of changes awaiting upload. Each transaction keeps the same identifier throughout retries. The central ERP acknowledges a transaction only after saving it durably.

```mermaid
flowchart TD
    A["Central ERP"] <--> B["Synchronisation service"]
    A --> C["Isolated encrypted backups"]
    B <--> D["Douala branch storage"]
    B <--> E["Yaoundé branch storage"]
    B <--> F["Bertoua branch storage"]
    D <--> G["Douala terminals"]
    E <--> H["Yaoundé terminals"]
    F <--> I["Bertoua terminals"]
```

| Condition | Required behaviour |
| --- | --- |
| Internet is unavailable | Keep authorised local tasks available. Show the last successful sync, outstanding uploads and age of stock or price information. |
| Power cuts out during a sale | Recover confirmed sales. Mark unfinished drafts clearly. Save drafts every 15–30 seconds where practical. |
| Two devices try to sell the last unit | Enforce offline stock allocations or flag the conflict for review. Preserve both attempts and prevent silent overwrites. |
| The connection returns briefly | Resume from the last acknowledged record. Transfer only changed data, compress uploads and resume interrupted files. |
| A branch device is lost | Keep local data encrypted, limit the duration of offline access and reject a revoked device when it reconnects. |
| The central database is restored | Compare central records against local transaction IDs and provider statements before reprocessing missing entries. |

For a prolonged power cut, the branch also needs a battery-powered terminal, an uninterruptible power supply or another power source. Include the router, local server and printer when estimating runtime.

The **recovery time objective (RTO)** is the target time to restore service. The **recovery point objective (RPO)** is the maximum period of data the business is prepared to lose in a disaster. A central backup cannot recover a sale that has never left the branch. Protect local records until headquarters confirms receipt. [Backup and recovery guidance][backup]

### Mobile Money and bank payments

Test each provider separately, including MTN MoMo and Orange Money where used. **Idempotency** means that repeating the same request or notification has only one financial effect.

| Event | Expected ERP response |
| --- | --- |
| The customer reports a debit but confirmation is missing | Keep the payment pending. Check the original provider reference before requesting another payment. |
| A success message arrives twice | Record one payment and link both notifications to the same transaction. |
| Connectivity drops during payment | Preserve the reference and resume verification when the connection returns. |
| The provider reverses the payment | Record one linked reversal and retain the original payment. |
| The customer presents a screenshot | Verify payment independently through an authorised channel. |
| The provider is unavailable | Allow unaffected business operations to continue and make the unresolved payment visible to staff. |

### Shared devices and fraud prevention

- Allow fast user switching while keeping every transaction attributable to an individual.
- Prevent staff from approving their own sensitive refunds or accessing payroll without permission.
- Lock inactive sessions and apply branch restrictions to exports as well as on-screen records.
- Record privileged actions and permission changes in a log protected from alteration.

## 3. Legal and regulatory requirements

| Framework | Implication for an ERP in Cameroon |
| --- | --- |
| OHADA accounting law and SYSCOHADA | For entities in scope, protect validated accounting entries, preserve the audit trail and support period closing. Keep accounting books or equivalent records and supporting documents for **10 years**. [AUDCIF, Articles 22 and 24][ohada] |
| Cameroon Law No. 2024/017 of 23 December 2024 | Map personal data in production, logs, backups and support arrangements. Article 32 requires prior authorisation for international transfers of personal data. Verify the applicable procedure before enabling transfers. [Official law][law], [Article 32][transfer] |
| Tax rules and CNPS | Where applicable, have a local accountant validate reporting formats, contribution rules and effective dates. Test changes without altering historical results. |
| CEMAC and BEAC payment rules | Confirm which requirements apply to the business and its payment providers. Document who verifies payments, retains evidence and resolves disputes. |

Confirm sector-specific obligations and hosting arrangements with qualified local advisers before production deployment. Apply retention rules by record type.

## 4. Infrastructure, costs and regional expansion

### Suggested equipment for a pilot

| Resource | Starting point for testing |
| --- | --- |
| Client computer | 4 GB RAM and a supported browser on Windows, Linux or macOS |
| Android phone | 2 GB RAM for essential tasks, tested on a model employees actually use |
| Connectivity | 1 Mbps test connection with 300 ms round-trip delay, followed by a complete outage |
| Peripherals | The branch's existing office and thermal printers |
| Data consumption | Measure megabytes per shift and per user per month against the actual data plan |
| Support | French and English instructions available offline, with a local-hours escalation contact |

### Expansion to other African markets

Keep country-specific rules separate from the common ERP code. Before opening another market, validate the local requirements independently.

- Configure currencies such as XAF, XOF, NGN, GHS, KES, USD and EUR with their own rounding and reporting rules.
- Translate labels, error messages, forms and receipts without rewriting business logic.
- Apply accounting, tax and payroll rules by country, company and effective date.
- Use documented interfaces so payment providers, banks and government services can change independently.
- For shared hosting, test that one customer cannot access another customer's data. Confirm permitted data locations for each deployment.
- Add capacity and modules as branches grow. Verify the cost at projected volumes before committing.

## 5. Implementation priorities

| Stage | What to demonstrate before proceeding |
| --- | --- |
| Foundation | Offline operation, safe recovery, transaction integrity, security, basic compliance and bilingual usability on branch hardware. |
| Commercial rollout | Reliable payment verification, monitoring, acceptable performance, successful restore tests, support coverage and predictable ownership costs. |
| Regional expansion | Independent country settings, additional currencies and languages, local provider integrations, customer isolation and performance at peak load. |

## 6. Vendor acceptance checklist

**Vendor** __________  **Branch** __________  **Test date** __________  **Tester** __________

Use a copy for each vendor or branch. Mark a box after the test passes. For failures, record the evidence and action needed. For an inapplicable test, document the reason. A core test stays open until it passes or the exclusion is justified.

### Core tests

- [ ] **T01 — Offline work.** Disconnect for 8 hours and record 50 cash sales. Verify receipts, the unsent count and the time of the last stock update.

- [ ] **T02 — Power loss.** Interrupt a test terminal during a save. Restart offline and check every confirmed transaction and the interrupted sale.

- [ ] **T03 — Safe synchronisation.** Reconnect twice during upload. Confirm that all 50 sales appear once within 5 minutes of stable connectivity and that stock and cash match.

- [ ] **T04 — Stock conflicts.** Attempt to sell the last unit from two offline devices. Check the allocation or review process and the history of both attempts.

- [ ] **T05 — Mobile performance.** Run 100 product searches under the NFR-04 conditions. Verify that at least 95 finish within 3 seconds and record data consumption.

- [ ] **T06 — Mobile Money.** Test a missing confirmation, a delayed reply, a duplicate notification and a reversal. Verify that each transaction affects the ledger once.

- [ ] **T07 — Access control.** Switch cashiers on a shared terminal. Confirm that a cashier cannot open payroll or approve their own refund. Verify administrator multifactor authentication.

- [ ] **T08 — Data protection.** Inspect encryption on devices, connections, servers and backups. Simulate a lost device and test access expiry and revocation.

- [ ] **T09 — Hosting and privacy.** Map live data, logs, backups and support access. Verify authorisations and demonstrate that a restricted export is blocked.

- [ ] **T10 — Audit trail.** Try to overwrite a validated entry. Correct it and retrieve the original evidence, user, timestamp and reason.

- [ ] **T11 — Record retention.** Where the OHADA accounting act applies, retrieve an archived ledger and supporting records. Verify that ten years of records remain readable after migration.

- [ ] **T12 — Disaster recovery.** Restore an isolated backup in a clean environment. Compare measured recovery time and data loss against the 4-hour and 15-minute targets. Reconcile local records.

- [ ] **T13 — Usability.** Have 10 staff complete a sale and return in their preferred language. Check that at least 9 succeed unaided and that receipts display correct XAF amounts.

- [ ] **T14 — Support and uptime.** Review a month of monitoring. Simulate a blocked branch and check the alert, the 30-minute response target and the monthly uptime target.

- [ ] **T15 — Data portability.** Export a month of transactions and documents. Import the transactions twice in a test system. Check for duplicate records, broken links or changed totals.

- [ ] **T16 — Maintenance and cost.** Demonstrate a rollback and review 3-year quotes in XAF at current and projected volumes. Include training, backup power, data and exit costs.

### Expansion tests

- [ ] **T17 — Peak workload.** Double the expected peak concurrent users while month-end reports run. Recheck search speed, missing records and duplicate postings.

- [ ] **T18 — Country settings.** Schedule a future tax change in a test company. Verify that earlier records and other country profiles are unchanged.

### Test log

Copy the row for each test you run. Use *Untested*, *Pass*, *Fail* or *N/A*.

| Test ID | Result | Evidence or reason for N/A | Corrective action | Owner | Retest date |
| --- | --- | --- | --- | --- | --- |
| T01 | Untested | | | | |

## 7. Worked branch trial

Use fictitious records in a test environment. Start the shift with 10 units of one product, no earlier sales, an empty cash drawer and no Mobile Money receipts. The final price is **10,000 XAF per unit**, including applicable taxes. Compare gross receipts before provider fees.

1. **Disconnect.** Turn off internet access and sell 2 units for cash. Restart the terminal while it is still offline.
2. **Recover.** Confirm the cash sale is visible. Reconnect twice during upload and verify that headquarters records one sale.
3. **Delay confirmation.** Sell 3 units by Mobile Money. Simulate a successful provider payment with a missing notification. Verify that the ERP keeps the payment pending.
4. **Verify.** Query the provider for the final status. Replay the success message twice and confirm that the ERP records exactly one payment.
5. **Reconcile.** Compare the branch records, physical stock, central ledger and provider statement. Fill in the observed figures below.

| Measure | Calculation | Expected | Observed | Result |
| --- | --- | ---: | ---: | --- |
| Closing stock | 10 − 2 − 3 | 5 units | | Untested |
| Cash received | 2 × 10,000 | 20,000 XAF | | Untested |
| Mobile Money received | 3 × 10,000 | 30,000 XAF | | Untested |
| Gross sales | 20,000 + 30,000 | 50,000 XAF | | Untested |
| Completed sales | One cash sale and one Mobile Money sale | 2 | | Untested |
| Confirmed Mobile Money payments | One unique provider reference | 1 | | Untested |

**Pass condition.** All six figures match, the offline queue is empty, and the audit trail connects each sale with its payment. If anything differs, trace the transaction ID and provider reference before retrying.

The checklist and trial are manual in Markdown. The expected figures above use the stated quantities and price.

[power]: https://data.worldbank.org/indicator/IC.ELC.OUTG.ZS?locations=CM
[mobile]: https://www.art.cm/sites/default/files/documents/Observatoire%20annuel%202024%20du%20marche%CC%81%20des%20communications%20%C3%A9lectroniques%20au%20Cameroun%20.pdf#page=52
[audit]: https://www.art.cm/fr/node/247063
[beac]: https://www.beac.int/systemes-paiement/systeme-de-monetique-interbancaire/
[mtn]: https://momodeveloper.mtn.com/content/html_widgets/nqxho.html
[backup]: https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf#page=5
[ohada]: https://justice.sec.gouv.sn/wp-content/uploads/textes-reglements/OHADA/Acte-uniforme-relatif-droit-comptable-information-financiere-JAN-2017-JO.pdf#page=24
[law]: https://www.prc.cm/en/news/the-acts/laws/7602
[transfer]: https://prc.cm/files/2b/9f/21/1055fa3c2251b4c4248fd301f584daaf.pdf#page=13
