# Inspect and prepare an existing company for SaaS

Version: 21 December 2026. Inventory checkpoint; isolated copy and activation
steps are being implemented. Do not interpret an inventory as approval to cut over.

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
- `UNKNOWN_TABLE`: a nonempty source table has no installed model mapping. Add and
  verify its migration mapping before claiming the company copy is complete.

Result: unresolved ownership cannot silently activate a company. The inventory
always sets `activation_allowed` to false. It does not change roles, stop source
services, allocate a public URL or claim to complete a migration.

## Preserve the cutover boundary

The planned sequence is source backup, inventory, isolated copy, row/file and
financial reconciliation, owner/role review, then an explicitly approved cutover
window. Freeze old application and worker writes for the final snapshot. Retain
the source and rollback path. Do not run old and new writable instances for the
same agency while calling that synchronization. Pairing and agency authority
must be reviewed before activating the new company URL.
