# Posted-ledger preservation verification — 19 December 2026

## Behavior

Posted headers and lines retain their original identity/data. Model and queryset guards reject mutation, hiding, bulk posting without the validation workflow, bulk line movement and adding/removing posted lines. The old edit-validated setting no longer permits rewriting a posted entry.

A correction prepares an exact inverse and a linked replacement. Posting the replacement posts both atomically; an invalid replacement or failed audit leaves the original's financial effect intact. A reversal requires a reason and must invert the original's accounts/amounts exactly. Reopening/reclosing preserves generated entries and uses linked balancing reversals.

Entry listing, editor branch choices and correction/validation services enforce the actor's assigned branches. Broader reporting/export review is tracked separately in the remediation plan.

## Tests

The accounting/payment-replay/MFA regression run completed with **61 passed, 1 skipped** after the branch-boundary cases. The 22 preservation cases also passed with historical migrations enabled. A further English correction-link regression was observed failing and then passed after the label fix. The skip requires independent PostgreSQL locking connections. Preservation tests also cover repeated reopen cycles, an inactive legacy edit flag, loss of a correction reason, original line identities, one active replacement and the failure rollback path. Later task completion evidence records the final expanded run.

Three older tests expected mutable unposting or removal of closing entries. They were updated to require preserved originals, linked reversals, and continued duplicate-import protection, as required by the supplied Cameroon specification.

## Browser

A separate QA database was copied using SQLite's backup API with the source opened read-only. Browser checks use `127.0.0.1:8783` and do not change the Amour Mezam database used by the LAN server.

1. Completed MFA on the QA copy.
2. Used a service-created fictitious original of **10,000 XAF**, accounts **5711 / 7061**, reference **00040/2026**.
3. Opened **Equilibra → Saisies comptables → Opérations**, searched **QA Cameroon**, then chose **Corriger** and entered a reason.
4. The replacement editor opened. Changed its income account to **7063** and chose **Enregistrer et valider**.
5. Verified original **00040/2026**, inverse **00041/2026** and replacement **00042/2026** all remain validated. The original still uses **5711 / 7061**; the replacement uses **5711 / 7063**. Original records were not overwritten or hidden.

No authenticator QR key or recovery code is included in evidence. These are isolated application checks, not a claim of PostgreSQL concurrency certification or protection against arbitrary privileged SQL.

The original detail was also checked in English; posted rows expose Detail, Reverse, Correct, Print and Duplicate, with no Edit action.
