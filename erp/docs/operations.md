# Background jobs and recovery

The database queue currently supports **BACKUP** only. Payloads contain an installed module code, DATA/FILES and MANUAL/SCHEDULED origin. They cannot name Python callables. Mail, SMS and imports remain outside this queue: their existing lifecycles have not been proven safe for automatic replay.

## Deployment and workers

Deploy the code and apply the reviewed `plateforme.0002_backgroundjob` migration using the normal deployment procedure. This change does not apply migrations or start a worker itself. The application database must support partial unique constraints (SQLite and PostgreSQL do).

Run a worker under a supervisor, using the same settings, database, media/backup storage and encryption key as the web application:

```sh
python manage.py run_background_jobs --once
python manage.py run_background_jobs --max-seconds 60 --poll-seconds 2
python manage.py schedule_due_backups
```

`--once` claims at most one due job. Otherwise polling stops after the bound **between jobs**; an executing backup can run longer. A supervisor can restart bounded workers. Schedule `schedule_due_backups` periodically, every minute when using the fifteen-minute data policy; it enqueues due DATA and FILES jobs for active companies according to module settings. It never executes backups itself. Repeated scheduling and manual requests reuse the active company/module/type job. Run only one scheduler to simplify operations; the database uniqueness constraint also protects concurrent enqueueing.

Backup creation in the UI now queues work. Follow **Sauvegardes → Tâches en arrière-plan** and refresh for status, attempts, next retry, outcome and attempt history. Reading requires `ADMIN.sauvegardes.read`; manual retry also requires `ADMIN.sauvegardes.create`. All displayed jobs and retry lookups are limited to the current company. A failed job may be retried only when no newer active backup with the same module/type exists. A manual retry resets the attempt budget and preserves history.

## Claims, errors and delivery limits

Claims use an atomic conditional UPDATE rather than relying on SQLite's ineffective `SELECT FOR UPDATE`. A random lock token and two-hour lease identify the current owner. Completion requires the same token and an unexpired lease. A worker also verifies ownership before starting its handler. An expired lease is recovered on the next claim: it becomes queued or terminally failed if its budget is exhausted. Each failure/expiry/success appends timestamped history. Handler errors expose only fixed safe codes; raw exceptions, credentials and tracebacks are not stored in queue results. Inspect existing backup records separately for archive-level diagnosis.

Failures retry after 30, 60, 120… seconds, capped at one hour, with three attempts by default. Terminal failures remain visible until an authorized operator relaunches them. Check the backup records and filesystem before replaying a crashed attempt.

Delivery is **at least once**, not exactly once. Lease fencing protects queue records, not filesystem writes or the synchronous backup service's side effects. A process can die after writing an archive but before reporting completion, or continue running after its lease expires. A retry may therefore create a second archive; existing RUNNING backup records can temporarily block the retry. No lease heartbeat is provided. Choose a deployment that keeps each backup comfortably below two hours and monitor slow/expired jobs and disk quota. Do not enable automatic external delivery handlers without explicit idempotency at their delivery boundaries. Supervisor logs must not contain secrets.

Queue records are excluded from ADMIN backup/restore payloads so restoring business/module data cannot replay or remove worker ownership state. This is an operational queue, not an audit ledger; preserve database backups for its durable history.

Generated and imported archive filenames include a unique identifier. Backups produced within the same second retain independent files, including pre-restore safety snapshots.

## Backup and restoration verification

Keep encrypted `.bsk` archives **and** their matching `BACKUP_ENCRYPTION_KEY` (or the original `SECRET_KEY` when no dedicated backup key is configured). Keep the keys separately protected. Losing the key makes archives unrecoverable. Replicate archives off-host and monitor space, failed jobs and successful backup age. A completed queue job only confirms the backup service returned a successful backup; it is not proof of recoverability.

The automated disposable test `test_backup_restore_roundtrip` creates a real encrypted ADMIN backup in temporary storage, mutates a branch and adds another branch, restores the snapshot, verifies original values and removal of later data, verifies the pre-restore safety backup, and verifies download/import and tamper rejection:

```sh
.venv/bin/pytest apps/plateforme/tests/test_platform.py::test_backup_restore_roundtrip --nomigrations
```

The pytest settings select an in-memory SQLite database and temporary media/backups. This test never restores the live database. It verifies the application restoration path; it does **not** certify an actual production archive, PostgreSQL disaster recovery, off-host storage, or key escrow.

For an operational drill, provision an isolated installation with a fresh disposable database, private temporary media and backup directories, the matching archive key and the exact application/module versions. Disable workers, scheduled tasks and external mail/SMS/network delivery. Import a copy of the intended `.bsk` through the existing backup UI; the archive must belong to that installation's company UUID and code. Preserve the source archive. Restore only in the isolated installation, confirming the module name, then verify expected company/branch ownership, representative records and balances, attached media, module status and application login. Record archive hash, module versions, key ID, elapsed time, expected record counts and checks. Destroy the disposable installation afterwards. A module snapshot is not a complete database/server disaster recovery image: also maintain and rehearse native database backups, configuration and media recovery using infrastructure-specific procedures.

Do not point a drill at production settings, storage or credentials. No standalone command that restores an arbitrary archive into the running application's database was added.

For fifteen-minute scheduling, audit/draft preservation, immutable accounting restore checks, read-only recovery inventories and central PITR/off-host prerequisites, follow [Recovery readiness](recovery-readiness.md).
