# Export a company and verify recovery

Version: 21 December 2026. SaaS feature branch.

## Download your company's complete current state

Goal: obtain the company's database, uploaded files and recovery metadata.

Before you start: sign in as the current designated Company Administrator.
Complete MFA and have your current password available. Ask agencies to reconnect
and finish synchronization if you need their latest work in the cloud snapshot.
A connected indicator alone does not prove that an agency has sent every change.

1. Open **Mon compte**.
2. Click **Exporter l’entreprise**.
3. Enter **Votre mot de passe**.
4. Click **Préparer l'export** once.
5. Wait while the status is **QUEUED** or **RUNNING**. The page refreshes itself.
6. When the status is **COMPLETE**, enter your password again.
7. Click **Télécharger l'export** and save the `.bsc` package.
8. Click **Télécharger le fichier de récupération** and save the recovery JSON
   separately in your approved confidential vault.
9. Give the two files to your authorized recovery operator using separate secure
   channels. Ask for the verification report before relying on the backup.

Result: you have an encrypted native database snapshot, every referenced uploaded
file, row/file checksums and application/country metadata. Business and audit
history stored in the company database is included. Other companies, platform
credentials, database connection passwords, technical logs and older backup
artifact files are excluded. Older backup records remain in the database; their
historical artifact files must be retained through your existing backup process.

The package explicitly states that work not yet received from an agency is not
included. It lists registered sites and whether agency reconciliation is needed.
This feature does not claim that a cloud snapshot contains unsent offline sales.

If a download is blocked: allow downloads for your company site in your browser,
then use the button again. If your password is refused, return to the export page
and enter the current password. If status is **FAILED**, give the export reference
to your deployment operator; do not treat a partial capture as a valid backup.
Missing referenced files or unreadable configured secrets cause capture failure.

## Export a company as General Administrator

Before you start: sign in through `/platform/`, complete MFA and select the
intended company's provisioning record.

1. Click **Exporter l’entreprise** on that company's page.
2. Follow the password, preparation and download steps above.
3. Record the selected company and export reference in your handover procedure.

Result: the platform records the real General Administrator. Company capture
audit records the operator's identifier and kind without impersonating its owner.
An employee, former owner or temporary support identity cannot obtain the export.

## Verify the package in a clean destination

Goal: prove the exported state can be recovered without overwriting live data.

Before you start: use the matching application environment, the legitimate
recovery JSON and a new directory that does not already exist. Restrict the
recovery file to its owner (mode `0600` on Unix). The verifier is an offline
operator command; it does not register a company URL or launch the recovered app.

1. Place the package and recovery JSON in private operator locations.
2. Run, adjusting paths for your server:

   ```text
   python manage.py saas_verify_export company.bsc /private/recovery/new-copy --recovery-file /private/vault/company-recovery.json
   ```

3. For PostgreSQL packages, also provide `--postgres-config` with a private JSON
   definition for a dedicated verification server. The definition uses `NAME`,
   `USER`, `PASSWORD`, `HOST`, `PORT` and optional `OPTIONS` keys. Configure the
   matching native executables using `SAAS_PG_DUMP` and `SAAS_PG_RESTORE` when they
   are not available in the service account's path.
4. Check that the output says `verified: true` and inspect `verification.json`.
5. Check agency completeness and retain the report with the export reference.
6. Keep the restored destination isolated. A live recovery requires a separate
   authorized activation procedure, session/support invalidation, connection/key
   installation and agency reconciliation. Do not launch this verification copy.

Result: every table's columns, row count and row digest match the snapshot;
referenced files match their lengths and SHA-256 values. SQLite also passes
integrity and foreign-key checks. Exactly one company and no platform tables are
accepted. PostgreSQL restoration creates a random new database and restricted
role; it never accepts an existing live destination database name.

If verification fails: preserve the isolated output for diagnosis and choose a
new destination for the next attempt. An existing directory is always refused.
A failed verification is not an approval to replace a live company database.

## Run exports from the deployment console

1. Queue an owner request:
   `python manage.py saas_export --tenant amour-mezam --username admin`.
2. For the General Administrator use `--control`, the explicit company selector
   and the General Administrator's username.
3. Run `python manage.py saas_worker --once` or the managed worker service.
4. Download through the authorized browser page.

The operator console uses its trusted service-account environment. It never
prints company keys or database passwords. A request identifier can be supplied
with `--request-key` for safe retry of the same queue request.

## Capture consistency and operating limits

Normal company requests, scoped commands and worker cycles share a capture gate.
An export takes exclusive ownership while it snapshots the database and reads
files; other companies use separate gates. PostgreSQL gates are database-local
advisory locks, and native `pg_dump` shares the inventory transaction's consistent
snapshot. SQLite preview uses the backup API and an OS gate. External maintenance
that bypasses the application must be stopped for capture.

The default uncompressed payload limit is 512 MiB, configurable with
`SAAS_EXPORT_MAX_BYTES`. This implementation stages the package in memory; size
and operator capacity must be reviewed before increasing that limit. The default
gate wait is 45 seconds; busy requests receive a retryable response. PostgreSQL
is required for hosted production. SQLite on Windows uses exclusive byte locks
and is a preview fallback, not the production concurrency implementation.
