# Recovery and evidence preservation

Version 1 — 19 December 2026

## Configure scheduled module backups

1. Open **Pilotis → Modules**, then the module's **Configuration**.
2. Set **Sauvegarder les données** to **Toutes les 15 minutes**. Choose a suitable file schedule too.
3. Save. Run the scheduler every minute and keep a background worker running.
4. Check **Sauvegardes → Tâches en arrière-plan** for failures, attempts and delays.

Reviewed Linux supervisor examples are in `deploy/systemd/`. Adapt the service user, installation and environment-file paths before installation. Both processes require the web application's database/storage/key settings. The timer queues work; it does not execute the backup. A stopped worker, long backup, quota or unavailable disk can exceed the target. Do not infer a 15-minute recovery point from the schedule.

Module archives are encrypted using the existing authenticated archive format. Configure a separate `BACKUP_ENCRYPTION_KEY`; escrow it outside the application host with tested, restricted recovery access. Preserve old keys while archives depend on them. Encryption of archives does not encrypt database disks, branch devices or active media.

## What a restore preserves

New DATA archives include audit events for their module; ADMIN includes the company's audit history. New ADMIN archives also include saved form drafts. A module restore:

- retains newer audit records and drafts; it cannot replace an existing audit identity with different content;
- rejects overwriting/removing existing posted accounting headers or lines, including raw serializer paths;
- verifies signed archive company identity, module, kind and version before creating a safety backup;
- takes a PRE_RESTORE archive and requires a successful audit write before changing data;
- preserves replication outboxes/cursors, peer ownership and background-job leases, which are instance state outside module restoration;
- excludes live MFA factors, sessions and password-reset tokens from module restoration. Recover the full instance separately if these must be recovered.

Legacy archives without `company_id` remain readable when their signed company code matches; newer archives bind both UUID and code. Same-key archives from another instance may have colliding numeric audit IDs; restoration refuses those conflicts. This is not a cross-instance data migration tool.

A live module restore is deliberately conservative. Restore older accounting backups to an isolated instance for reconciliation instead of erasing newer posted evidence. Audit events are not automatically purged by backup retention. Existing retention keeps monthly archives for one year; it does not establish ten-year legal retention. Apply protected retention/holds for books and supporting records according to the organization's approved schedule.

## Whole-instance recovery

Use native PostgreSQL base backups plus continuous WAL archiving/PITR on the central deployment. Configure an established backup system such as pgBackRest for the installed PostgreSQL version, an independent encrypted repository and off-host copies with protected deletion/retention. Review the chosen tool's current deployment instructions before enabling it. Application `.bsk` module snapshots are supplementary and not a transactionally consistent whole-instance recovery image.

Back up media, application/module versions, deployment configuration and encryption keys separately. Branch devices need encrypted durable storage and independent local backups; a central backup cannot include unsent branch transactions. Never restore a central queue snapshot over a branch's newer outbox. Reconcile branch transaction IDs before retrying payments or sales.

Keep production backups disconnected from disposable tests. On the recovery target, disable outgoing mail/SMS, provider requests, replication, workers and scheduler until reconciliation is approved. Restore PostgreSQL to an explicit recovery timestamp and restore matching media/configuration with the original company UUID. Keep the source host and its backups unchanged. Follow the native backup tool's restore/verify procedure in that isolated target.

## Record a timed quarterly drill

1. Record incident/reference time and the time recovery work begins, in UTC.
2. With writes paused for the reference capture, run:

   ```sh
   python manage.py recovery_inventory --company COMPANY_CODE --output /secure/drill-before.json
   ```

3. Preserve this inventory alongside the native backup/media recovery point. It contains digests and file names; restrict access. It does not export record content, passwords or encryption keys.
4. Time the actual isolated native restore with `/usr/bin/time -p`, retaining its logs. Resume no external delivery.
5. On the isolated target, run:

   ```sh
   python manage.py recovery_inventory --company COMPANY_CODE --output /secure/drill-after.json --compare /secure/drill-before.json
   ```

6. This read-only check compares serialized record digests and referenced file hashes. Existing audit evidence may grow but cannot disappear. Missing/changed records or files produce a nonzero exit. Different module/configuration state may need explicit review; never edit evidence to manufacture a pass.
7. Verify login, role/branch access, representative balances, a receipt with attachments, pending payment references and branch queues. Record the latest independently known committed central transaction and the latest transaction actually recovered.
8. Record the time usable service passes those checks. RTO is elapsed time from incident to usable service; compare with **240 minutes**. RPO is the gap between the incident/reference point and latest recovered central write; compare with **15 minutes**. Restore-command duration alone omits investigation and functional validation.
9. Save actual measured times, counts, mismatches, reconciliation decisions, operator and independent reviewer. Rehearse at least quarterly and after material infrastructure changes.

## Monitor readiness

```sh
python manage.py recovery_status --company COMPANY_CODE
python manage.py recovery_status --company COMPANY_CODE --strict
```

The strict command exits nonzero for missing/old DATA archives, latest failed backups, unavailable archive files, missing dedicated key, absent operator evidence and unsupported central database recovery configuration. Evidence paths are configured with `RECOVERY_OFFSITE_EVIDENCE`, `RECOVERY_PITR_EVIDENCE` and `RECOVERY_RESTORE_DRILL_EVIDENCE`. Readability is an indicator only; an independent reviewer must check contents, timestamps and measured results. A file's existence cannot certify encryption, PITR, off-site durability or a four-hour restore.

Run this command from monitoring under the application environment. Route nonzero exits to the named operations contact. Keep independent central and branch availability probes, incident history and monthly uptime calculations; a local readiness invocation does not measure 99.9% uptime. Check branch queues and unresolved provider payments separately. No production infrastructure, monitoring destination, encryption-at-rest control or successful disaster drill is provisioned by this change.
