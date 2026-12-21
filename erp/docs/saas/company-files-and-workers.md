# Work with company files and scheduled jobs

Version: 21 December 2026. Applies to the SaaS feature branch.

## Open an uploaded document

Goal: open a document without exposing it outside its company.

Before you start: sign in through your company's URL. Your role must permit
reading the parent record. Personal mail attachments belong to their mailbox.

1. Open the employee, transaction or message that owns the file.
2. Open its document or attachment link.
3. Sign in again if your session has expired.

Result: the file opens or downloads through your company's `/fichiers/` URL.
Copying that URL does not grant another user permission.

If access is refused: ask your Company Administrator to check your module and
branch permissions. A deleted parent must be recovered before its HR document
can be downloaded. A missing physical file requires recovery from a backup;
changing its URL cannot recover it.

## Schedule work for a company

Goal: run maintenance against the intended database.

Before you start: use the deployed application's configured environment and
service account. Keep database manifests and backup directories private. These
commands are for deployment operators, not ordinary browser users.

1. Check the company URL name in the platform directory.
2. For a single company, use the selector, for example:
   `python manage.py recovery_status --tenant amour-mezam`.
3. Configure `schedule_due_backups` and `run_background_jobs --once` in the
   scheduler. Without a selector these scheduled commands visit ready companies.
4. Review job status in the company's backup interface and worker diagnostics.

Result: company data and audit records stay in its database and private paths.
System jobs do not impersonate the browser user who happened to start them.
A failed company run is reported and does not change the selection to control.

If a command reports a missing company: use a ready company slug or the command's
supported company code. Never supply a database alias obtained from a URL.
Platform-only operations use their explicit `--control` option. Creating a new
platform with `saas_init` is not an upgrade command for an existing database.

## Clear a company's cached results

Before you start: your role must permit the existing cache-maintenance action.

1. Sign in through the intended company URL.
2. Open the maintenance page and use its cache-clearing action.
3. Reload the affected page.

Result: subsequent company requests rebuild cached values. Other companies keep
their entries. Already running requests may finish using their earlier snapshot.

## Recover a missing file

Before you start: locate a successful file backup for the correct module and
company. Database-only backups do not include uploaded file bytes.

1. Check the backup date and whether its file payload is present.
2. Follow the existing backup verification and authorized recovery procedure.
3. Open the original parent record and download the restored attachment.

Result: the file bytes are available under the existing database reference.
A backup path belonging to another company is rejected. Complete native company
export and isolated restore tooling are the next implementation checkpoint.
