# Inspect and prepare an existing company for SaaS

Version: 21 December 2026. Inventory and isolated-copy checkpoint; explicit activation is being implemented. Do not interpret an inventory as approval to cut over.

## Produce a read-only inventory

Goal: identify the company's records and issues before copying anything.

Before you start: use the deployment service account and the intended source
company UUID. Keep a verified native source backup, its uploaded files and its
legitimate recovery material. Use a dedicated SaaS control environment; never
initialize that environment on top of the source application's database.

1. Create a private connection JSON with a `database` definition. Use Django's
   `ENGINE`, `NAME`, `USER`, `PASSWORD`, `HOST`, `PORT` and optional `OPTIONS` keys.
   For SQLite, `NAME` is the existing source filename. Keep mode `0600` on Unix.
2. Run:

   ```text
   python manage.py saas_inventory --source-config /private/legacy-source.json --company COMPANY-UUID --output /private/new-inventory.json
   ```

3. Open the new report and check company identity, counts, `owned_ids`, owner
   candidates, encrypted-field count and every item in `blockers`.
4. Reconcile the report with the company's accounting, HR, stock, payroll,
   provider and synchronization records before preparing a destination.

Result: the report is a new private JSON file. The command cannot overwrite an
existing report. SQLite sources open read-only and queries additionally use
`query_only`; PostgreSQL inspection uses a repeatable-read read-only transaction.
Inspection restores the connection's previous settings. No source migration or
business write occurs. Report data contains identities, counts and fingerprints,
not employee password hashes or configured provider secrets.

An explicitly deployment-configured legacy alias can be used with
`--source-alias` instead. In SaaS mode the control `default` alias is refused as a
legacy source. A source that already contains SaaS directory records must use
native company export and recovery instead.

## Review blockers

- `OWNER_REVIEW`: no unique active administrator can be proposed. Select the
  intended owner and review the remaining privileged accounts before activation.
- `CROSS_COMPANY_REFERENCE`: a selected record depends on another company's row.
  Do not copy that company's account or credentials to make the FK disappear.
  Preserve the source and obtain an explicit historical-identity resolution.
- `UNATTRIBUTED_OUTBOX`: a pending deletion/change cannot be attributed using its
  company payload, existing record or company audit evidence. Reconcile it before
  assuming the company has no unsent work.
- `CONFLICTING_OUTBOX_OWNER`: the declared company conflicts with the existing
  object/audit ownership. Investigate the source; the contradictory row is refused.
- `UNATTRIBUTED_RECORD`: a nullable-company record, such as an old synchronization
  cursor, has no safe company attribution. Review it before copying.
- `UNKNOWN_COLUMN`: an older source field has no verified target mapping. Preserve
  the source and add a reviewed transformation before proceeding.
- `UNKNOWN_TABLE`: a nonempty source table has no installed model mapping. Add and
  verify its migration mapping before claiming the company copy is complete.

Result: unresolved ownership cannot silently activate a company. The inventory
always sets `activation_allowed` to false. It does not change roles, stop source
services, allocate a public URL or claim to complete a migration.

## Prepare and verify an unpublished company copy

Goal: reconcile a complete company copy before approving any live change.

Before you start: resolve inventory blockers, provide the original uploaded-media
root and keep legitimate field-recovery material available for encrypted columns.
Run this command with dedicated SaaS settings and private tenant data directories.
It allocates a fresh database and does not publish a company directory entry.

1. Choose a new private report directory that does not already exist.
2. Run, adapting paths:

   ```text
   python manage.py saas_migrate_company --source-config /private/legacy-source.json --company COMPANY-UUID --destination /private/review/amour-dry-run --source-media-root /legacy/media --legacy-field-key-file /private/vault/legacy-field-key.txt
   ```

3. Omit the field-key option only when no selected encrypted columns need it.
   The file contains the legitimately configured Fernet field key, not a new
   target platform secret. Keep it private (`0600` on Unix). It is never copied
   into the company report or shared as a platform-wide recovery export.
4. Inspect `migration-report.json` and its `verification` table counts/digests,
   file hashes, source checksums and owner/role review results.
5. Confirm `VERIFIED_AWAITING_APPROVAL`. `activation_allowed` remains false.
6. Preserve the report, allocated database and private key/connection directories.
   Run the same command against the same destination only for an unchanged source
   and identical review decisions. It verifies the existing copy before reuse.

Result: UUIDs, integer child IDs, foreign keys, memberships, existing timestamps,
posted accounting evidence, provider references, drafts and scoped outbox state
are reconciled. Legitimate encrypted columns are converted only in the target to
its own recovery key. Referenced uploaded bytes are copied into its private root.
Older source columns can be absent when the new field has a verified default;
unknown source columns require a mapping instead of silent loss. Source data is
read-only. Failure leaves an unpublished target/report for diagnosis and never
replaces a live destination.

`source_quiesced` is an operator attestation, not a tool that stops old services.
Use `--source-quiesced` only for a final copy after stopping the company's old
writes. A changed source invalidates that final-copy attestation. An earlier
active-source dry run still requires a final quiesced copy and explicit activation.

## Select the owner and review former super administrators

Goal: arrive at one designated administrator without changing old source accounts.

1. Copy the exact company UUID and fingerprint from the current inventory.
2. Create a private owner-review JSON with this shape:

   ```json
   {
     "format": "brainstore-owner-review/1",
     "company_id": "COMPANY-UUID",
     "source_fingerprint": "EXACT-INVENTORY-FINGERPRINT",
     "owner_id": "ACTIVE-LOCAL-USER-UUID",
     "accounts": {
       "OTHER-LEGACY-SUPER-USER-UUID": {
         "status": "INACTIVE",
         "profiles": []
       }
     }
   }
   ```

3. Include every other legacy super administrator, including inactive accounts.
   Choose explicit statuses and profiles that exist in the same company. You can
   leave an account inactive without profiles until its new owner assigns a role.
4. Pass `--owner-review-file /private/owner-review.json` when preparing a new copy.
5. Compare `copy_counts` and `reviewed_accounts` with the original source counts.

Result: the copy plan contains one selected administrator and only the reviewed
former-administrator profile assignments. Original flags, passwords and memberships
remain unchanged in the source. A stale fingerprint, foreign profile or incomplete
review is refused. Ordinary employee memberships are preserved.

## Preserve the cutover boundary

The planned sequence is source backup, inventory, isolated copy, row/file and
financial reconciliation, owner/role review, then an explicitly approved cutover
window. Freeze old application and worker writes for the final snapshot. Retain
the source and rollback path. Do not run old and new writable instances for the
same agency while calling that synchronization. Pairing and agency authority
must be reviewed before activating the new company URL.
