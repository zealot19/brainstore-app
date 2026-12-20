# Implementation decisions and practical limits

20 December 2026. Ledger rulings in chronological order. The production acceptance gate remains closed; see the current requirements status and final verification report.

1. Ruling: User explicitly said to implement fixes after reviewing the assessment; proceed inline without another plan approval. Standing authorization includes checkpoint commits/pushes. Work stays on existing codex/reference-adoption-20261211 feature branch; preserve unrelated work and the untracked user requirements file.

2. Ruling: Live provider credentials and actual deployment are unspecified; asked two optional questions while proceeding with independent security fixes. Do not invent provider confirmation or claim disk encryption from application secret encryption.

3. Ruling: Preserve existing functional fixtures by setting mandatory-enrollment enforcement false only in config.settings.test; MFA-specific tests explicitly enable the real enforcement. Normal base/production settings enforce it. Mandatory roles include administrators, accounting/payroll processors, and sensitive approval/refund/closing rights. Lost-factor recovery requires audited local console intervention; password-reset links do not disable MFA.

4. Ruling: Replication fails closed for unclassified ownership paths and arbitrary upstream file writes. Provision explicit model graphs and a protected file channel rather than broadening authority. Existing full replicas require controlled rebuild/sanitization; do not delete live user data automatically.

5. Ruling: Freeze an unchanged copy of the local untracked requirements under docs/superpowers/specs so the plan's source travels with Git; preserve the user's original file untouched.

6. Ruling: The supplied strict Cameroon requirements supersede older build-reference behavior that allowed unposting/editing and hiding closing entries. Retain original generated entries and create linked balancing reversals on reopening. Preserve the legacy setting column for migration compatibility but ignore/disable its old behavior.

7. Ruling: A correction prepares an exact inverse plus an editable linked replacement; validating the replacement must post both atomically, with actor/reason audit, so invalid replacements cannot cancel the original alone. Accounting services fail closed and roll back when audit cannot be written. Audited controlled disaster recovery is a separate Task 4 concern.

8. Ruling: Move correction/listing branch authorization into Task 3 because new correction flows must not expose or mutate out-of-branch originals. Full accounting reports/exports retain their broader Task 7 authorization review. Original rows are never automatically undeleted by migration.

9. Ruling: A live module restore may restore missing posted evidence but must reject overwriting or erasing existing posted entries/lines; full disaster replacement belongs in an isolated environment — avoids a broad bypass undermining Task 3. Preserve newer audit, draft and replication work; module snapshots do not establish whole-instance RPO.

10. Task 4 Ruling: Django JSON emits millisecond timestamps; compare protected rows in their canonical archive representation and skip rewriting equal existing rows — preserves original full-precision timestamps while accepting genuine snapshots. New module restores omit MFA secrets; whole-instance recovery must preserve those through native encrypted database backups, not replay credentials into a running installation.

11. Ruling: MTN sandbox uses EUR, whereas Cameroon production uses XAF. Refuse silently substituting currencies or treating sandbox confirmations as live XAF receipts. MTN production endpoint/credential generation must match merchant onboarding; support explicitly selected current/legacy official hosts, no arbitrary endpoint URLs or redirects.

12. Task 5 Ruling: Provider-confirmed refunds must remain recorded even if funds were spent locally meanwhile. The dedicated verified-posting path may show a negative treasury balance, since rejecting that local write cannot undo the provider's actual debit. Ordinary expense balance restrictions remain in their existing service. Watched the spent-funds refund fail in REVIEW before implementing this path.

13. Task 5 Ruling: Merchant intents/configuration are preserved during live module restore; signed snapshots must not rewind confirmed receipt state. Existing posted MOBILE_MONEY operations reject raw restore rewrites/removal; provider source references also have a database uniqueness constraint. MTN callbacks only bring status checks forward, never accept their body as confirmation.

14. Task 6 Ruling: Add explicit scheduled overlays linked to immutable RuleVersion records; do not overwrite the current legacy baseline when scheduling. Select the version using the payroll period start date, including non-calendar pay periods, and retain the exact source/params/effective-window in new run snapshots. Scheduling is future-only and requires configuration edit authority/MFA. This avoids retroactively changing a prior period by merely preparing a future rate.

15. Task 6 Ruling: A later change can close the earlier open-ended schedule on the preceding day; link the predecessor and audit the old open end. Cancel the latest future change to reopen its predecessor. Require later schedules to be cancelled first; never cancel a started or frozen-payroll-used version. This permits successive annual rate changes without rewriting their prior periods.

16. Task7 stock RED: a changed existing StockLot with unknown predecessor silently overwrote quantity; capture omitted the predecessor version; provider merchant/intents still passed generic sync membership (HTTP authorization already failed closed). Wrote explicit conflict/evidence/replay/base-version/membership regressions and a paired stock-movement rollback case. Ruling: keep conflicting stock data and its paired batch queued; do not acknowledge a timestamp winner as resolution. Capture the prior stock version for new writes, preserve both known-schema attempts, expose scoped review evidence and require physical/inventory reconciliation; no automatic last-write stock merge.

17. Task7 Ruling: portability uses documented paged ZIP/NDJSON export plus encrypted, idempotent import into an inspection workspace, never generic live financial reactivation. The binding T17 asks to preserve/verify IDs, amounts, attachments and audit links across migration; blindly deserializing those records into an active ERP would undermine posted-entry preservation and one-effect guarantees. Operational promotion into another system remains an explicit prepared-target migration procedure. Cost if wrong: users expecting one-click live database migration need that separate adapter, which must be stated in the manual/results. Exports require a company administrator and explicit export/audit rights; branch transaction scope and company identity remain enforced, and credential models/fields stay outside bundles.

18. Task8 Ruling: dispatch the required single fresh whole-change reviewer once runtime implementation is committed, while full verification and documentation generation run — Task8 explicitly includes review, so its completion line must follow the review/fix gate rather than precede it. Use the inherited session model because higher-priority agent instructions prohibit choosing another model without user instruction. Cost if wrong: review does not cover final documentation wording generated afterward; author validates links and truth of claims separately. No second review is dispatched.

19. Final Ruling: branch transfers/grant changes require paused/reconciled, revoked, clean-replica cutover and explicit old-copy sanitization; never manufacture destructive financial tombstones merely because current scope changed — incremental filtering cannot erase legitimately delivered old data and auto-deletion risks evidence/unsent work. Cost if wrong: an operator who skips the documented migration retains stale previously authorized data; this is an explicit operational acceptance gap, not a revocation guarantee.

20. Final Ruling: reviewer set aside live merchant onboarding, hardware/power/printers, network/peak measurements, production encryption/offsite/PITR/RPO/RTO, and legal/accountant/support/training/commercial acceptance — retain all as unverified external gates because component tests cannot supply actual equipment, contracts or qualified approvals. Cost if wrong: production readiness would be overstated; report keeps the production acceptance gate closed.

21. Final Ruling: reviewer set aside operational bundle activation under the inspection-only ruling — retain explicit prepared-destination migration requirement; no generic financial deserializer. Cost if wrong: a customer expecting one-click live migration requires a separate reviewed adapter.

22. Final Ruling: reviewer set aside final generated documentation and full-suite outcome — parent owns schema/link validation and the fresh post-fix complete suite, with exact totals in final record. Cost if wrong: documentation or regression claims could be stale; do not claim completion until those commands pass. No deferred minors were raised.

23. Task8 Ruling: reuse the observed completed fresh post-fix full suite rather than run it again merely through task-done — developer requires avoiding repeat verification without new changes; completion command validates its JUnit and that runtime paths have not changed since13946d8. Cost if wrong: stale evidence could be accepted, so explicitly compare runtime diff and require710cases/0errors/0failures/4knownskips. Final evidence is committed separately from source fixes.

24. Final Ruling: retain the existing feature branch/worktree and recovery ledger, with every substantial checkpoint pushed, under the user's standing commit/push instruction; no merge, production deployment, or removal of unrelated working files — the existing workspace is shared with the user and still hosts the LAN demos. Cost if wrong: integration/cleanup remains for a separately authorized step; preserving the user's active test environment takes precedence over a generic finish menu/scratch cleanup.

No Minor findings were deferred by the independent reviewer.
