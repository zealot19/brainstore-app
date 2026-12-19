# Correct a posted accounting entry

Validated entries are preserved. You can edit drafts, but cannot reopen, overwrite, hide or delete a posted entry. The former setting allowing edits to validated entries is disabled, including on installations where it used to be enabled.

## Replace an incorrect entry

You need entry **Modifier** and **Contre-passer** rights and access to its branch/journal. Posting still needs **Valider**. Privileged accounting access requires MFA.

1. Open **Equilibra → Saisies comptables → Opérations**.
2. Find the validated entry. Choose **Actions → Corriger**.
3. Enter a **Motif de correction**, then confirm.
4. The ERP prepares an exact reversal and opens a separate replacement draft linked to the original. Check its date: it must be in an open fiscal year. If the original period is closed, the default uses the current open year.
5. Edit the replacement's label, accounts and amounts, then save it. Add any required supporting documents.
6. Review the replacement and choose **Valider**.

**Result:** the exact reversal and replacement are posted in one transaction. If the replacement is invalid or audit recording fails, the transaction rolls back. The original number, amounts, lines and validation evidence remain unchanged. The correction retains the original link, reason and actor/approval history.

Repeated submission cannot create a second live replacement for the same original. To correct a posted replacement later, correct that replacement so the chain remains explicit.

## Cancel an entry without a replacement

Use **Contre-passer**, supply the correction reason, review the new inverse draft and validate it. The original remains available. Reversal amounts/accounts must exactly invert the original; inverse drafts are not editable through the normal editor.

A deleted old inverse must be reviewed/restored before preparing another correction. The application never silently reuses the original reference to post a second transaction.

## Correct an imported batch

The former batch invalidation action is replaced by **Préparer les contre-passations**. It creates inverse drafts linked to the original posted entries while retaining the original batch and its source identity. Validate the resulting drafts after review. Repeating preparation does not create extra inverses.

The original source period remains protected against duplicate import even after its effects are reversed. Use explicit replacement/correction entries for changes; do not delete posted import history to make a period appear new.

## Reopen a fiscal year

The existing authorized reopening procedure still requires an open next year without other posted activity and a reason. Instead of hiding the generated closing/opening entries, the ERP retains them and posts linked balancing reversals. Reopening records the prior closing snapshot and correction identifiers in audit. Reclosing/reopening again creates another traceable cycle without changing the original entries.

## Retention and recovery

Historical deleted records are not automatically undeleted or reposted. Existing reversal rows whose original reason was never stored are labeled **Correction historique : motif non enregistré**; the migration does not invent a reason.

The model/ORM guards protect normal application paths, including bulk updates and line reassignment. Database administrator access and disaster restoration require separate controls. This is not a claim that arbitrary privileged SQL is physically impossible.
