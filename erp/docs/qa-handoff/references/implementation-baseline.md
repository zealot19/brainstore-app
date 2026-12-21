# Cameroon requirements remediation status

20 December 2026 · branch `codex/reference-adoption-20261211`

The concrete controls below improve the original 18 December assessment. **The ERP has not passed full production acceptance.** The [original assessment](cameroon-requirements-assessment-2026-12-18.md) remains a historical baseline; this report supersedes its descriptions of fixed controls. [Operational acceptance runbook](cameroon-acceptance-runbook.md).

## Changes implemented

| Area | Result | Practical limit |
|---|---|---|
| Replica trust | Company/branch/node peer identities, token digests, expiry/revocation, explicit model/direction/FK scopes and bounded payloads | Provision complete schema-compatible graphs; ownership/grant changes and legacy replicas require an approved reconciled, revoked, clean-replica cutover and old-copy sanitization |
| Privileged access | MFA enrollment, replay-safe TOTP, single-use recovery codes, session assurance and audited console reset | Deploy protected keys, operator identity verification and actual device access policy |
| Accounting evidence | Posted originals remain immutable; corrections post a linked inverse and replacement atomically; repeat reopening retains original closings | Application/ORM guards do not prevent a database administrator using arbitrary SQL; legal approval and protected audit storage remain external |
| Recovery | Fifteen-minute scheduling option, audit/draft-inclusive archives, preservation checks on live restore, read-only readiness/inventory commands | Configure actual timers/workers, native encrypted DB/media/key backup, PITR where applicable, off-host storage and witnessed restore trials |
| MTN | Durable provider references, verified status, one linked treasury receipt/full refund, polling and masked phone evidence | Approved credentials/live merchant acceptance absent; generic treasury only, no automatic invoice/ticket allocation; Orange disabled pending contract |
| Payroll | Future scheduled immutable rule versions selected by actual period start; overlap/cancellation/history protections | Covers scripted Regulations; not all salary grids, tax scales, global settings or commercial VAT; no legal rate certification |
| Privacy and stock | Exports/contact ownership and ledger reports respect service-side company/branch scope; conflicting stock batches stay queued with evidence and audited reconciliation | Unknown legacy ownership remains hidden; physical reconciliation and multi-node performance trial still needed |
| Exit and recovery UI | Paged ZIP/NDJSON with IDs/amounts/files/audit; encrypted repeat-safe inspection imports; private saved POS carts and durable checkout lookup/retry | Inspection import is not operational migration. Checkout recovery needs the same powered branch database; it is not offline browser/cloud failover |

## All twenty requirements after remediation

"Partial" means implemented controls still require additional behavior or deployment evidence. "Unverified" means the acceptance measurement has not been performed here.

| Requirement | Current status | Remaining evidence or work |
|---|---|---|
| NFR-01 Offline availability | Partial | Eight-hour branch-local trial with at least fifty sales, receipts/deliveries; real stock/price freshness procedure. A local powered server/LAN is required. |
| NFR-02 Power recovery | Partial | POS saved-cart/retry recovery implemented and tested; actual abrupt power-loss trial, native DB recovery and autosave across other essential forms remain. |
| NFR-03 Synchronization | Partial | Peer scope/replay/quarantine controls implemented; measure fifty-sale reconnect within five minutes and interruption/retry. Large-file resumable/compressed transfer remains outside this patch. |
| NFR-04 Weak-network performance | Unverified | Run phone/render tests at 1 Mbps/300 ms; 95/100 searches under three seconds and actual traffic measurements. HTTP helper is not acceptance evidence. |
| NFR-05 Integrity | Partial | Posted evidence, provider references, checkout requests and stock conflict quarantine tested; verify simultaneous last-unit branch sales, physical reconciliation, display numbering and PostgreSQL concurrency. |
| NFR-06 Security | Partial | MFA and scoped revocable peers implemented; verify disk/media encryption, TLS, key custody, device access expiry and production deployment controls. |
| NFR-07 Backup/recovery | Partial | Fifteen-minute policy/readiness and protected module restore implemented; prove actual RPO/RTO, full native recovery, off-host/key escrow and quarterly drills. |
| NFR-08 Usability | Unverified | Observe ten real users, nine unaided successes and routine sale below thirty seconds. Developer browser checks do not satisfy this. |
| NFR-09 Cost | Unverified | Approved three-year XAF quotation including devices, power, connectivity, fees, support, migration and exit. |
| NFR-10 Devices | Partial | Actual low-memory Android/PC, printer and power-backup qualification remains. |
| NFR-11 Auditability | Partial | Immutable posted evidence and fail-closed audit in newly hardened sensitive paths implemented; other business paths are not universally fail-closed, and off-host/tamper evidence plus approval policy remain. |
| NFR-12 FR/EN and XAF | Partial | Existing bilingual/XAF foundation and targeted checks; complete language parity and printed-output/user trials remain. New task manuals have separate FR/EN sources; printed edition is older. |
| NFR-13 Integrations | Partial | MTN treasury collection/full refund lifecycle implemented; live merchant, settlement, product approval and Orange adapter/contract remain. |
| NFR-14 Scale | Unverified | Twice-peak concurrency plus month-end reports on the intended PostgreSQL deployment; measured latency/loss/duplicates. |
| NFR-15 Maintenance/support | Partial | Existing signed packages/pre-backup controls; witnessed rollback without loss, named local support and thirty-minute critical acknowledgement agreement remain. |
| NFR-16 Future rules | Partial | Scripted payroll Regulations scheduled and snapshotted; extend if required to other rate/scale/settings families and obtain legal validation. |
| NFR-17 Portability | Partial | Component/HTTP roundtrip preserves IDs/amounts/files/audit with repeat-safe inspection; full-month migration and prepared operational destination adapter still required. |
| NFR-18 Monitoring | Partial | Conflict/recovery status and provider pending reconciliation available; supervise jobs, alert on pending/failed work and demonstrate availability/external alert drills. |
| NFR-19 Deployment | Partial | QA and LAN demos are development servers. Production topology, continuity, data-location, privacy, cost and disaster-recovery acceptance remain. |
| NFR-20 Accessibility | Partial | Existing keyboard/textual-state foundation; complete keyboard/zoom/non-colour/error-recovery audit remains across essential tasks. |

## Verification and rollout

See [Task 7 browser evidence](cameroon-requirements-checks/task7/README.md), [MFA](mfa.md), [accounting corrections](accounting-corrections.md), [recovery readiness](recovery-readiness.md), [Mobile Money](mobile-money.md), [payroll scheduling](scheduled-payroll-rules.md), [stock review](stock-replication-review.md), [portability](portability.md) and [checkout recovery](pos-recovery.md). The [independent review and corrections](cameroon-requirements-checks/final-review.md) record two replication boundary fixes. The [final verification record](cameroon-requirements-checks/final/README.md) reports706 passed,4 PostgreSQL-only skips and0 failures across710 cases; earlier suite counts predate later changes.

Migrations were tested/applied on the isolated QA copy. The shared LAN demo at port8784 uses `--noreload`; these Python changes have not been silently deployed there. Schedule the schema/configuration cutover, native backup and controlled restart with its owner before using the new controls on shared data. Do not enable real provider requests without approved merchant configuration.

Updated isolated LAN preview: **http://192.168.1.130:8785/**, verified HTTP200 at the login page from this host. This is the QA database copy, not the shared8784 database or a production deployment. Existing test credentials apply; the owner must enroll their own MFA factor. The old8784 server remains available. Another PC must be on the same reachable LAN and the host must remain awake; remote-PC/firewall reachability has not been witnessed here.
