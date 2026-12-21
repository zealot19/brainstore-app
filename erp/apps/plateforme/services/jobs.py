"""Database queue using compare-and-swap claims on SQLite and PostgreSQL.

A lease fences database completion, not filesystem side effects. A crashed or slow
backup may execute twice. There are deliberately no mail/SMS/import handlers.
"""
import uuid
from datetime import timedelta

from django.db import IntegrityError
from apps.tenancy import db as transaction
from django.db.models import F
from django.utils import timezone

from apps.plateforme.models import BackgroundJob, Backup, InstalledModule

LEASE_SECONDS = 7200


def _validate(company, payload):
    if (not isinstance(payload, dict) or set(payload) != {'module_code', 'kind', 'origin'}
            or payload['kind'] not in (Backup.DATA, Backup.FILES)
            or payload['origin'] not in ('MANUAL', 'SCHEDULED')
            or not InstalledModule.objects.filter(company=company, code=payload['module_code']).exclude(
                status=InstalledModule.UNINSTALLED).exists()):
        raise ValueError('Unsupported backup payload')


def enqueue_backup(company, module_code, kind=Backup.DATA, origin='MANUAL', user=None, max_attempts=3):
    payload = dict(module_code=module_code, kind=kind, origin=origin)
    _validate(company, payload)
    if not 1 <= max_attempts <= 10:
        raise ValueError('max_attempts must be between 1 and 10')
    key = f'BACKUP:{module_code}:{kind}'
    active = BackgroundJob.objects.filter(company=company, dedupe_key=key, status__in=['QUEUED', 'RUNNING'])
    try:
        with transaction.atomic():
            return active.get_or_create(company=company, dedupe_key=key, defaults=dict(task_kind='BACKUP', payload=payload, max_attempts=max_attempts,
                                                       created_by=user))[0]
    except IntegrityError:
        return active.get()


def _record(job, error, now):
    return job.history + [{'attempt': job.attempts, 'at': now.isoformat(), 'error': error}]


def recover_expired(now=None):
    now = now or timezone.now()
    count = 0
    for job in BackgroundJob.objects.filter(status='RUNNING', lease_expires_at__lte=now):
        terminal = job.attempts >= job.max_attempts
        count += BackgroundJob.objects.filter(pk=job.pk, status='RUNNING', lock_token=job.lock_token,
                                              lease_expires_at__lte=now).update(
            status='FAILED' if terminal else 'QUEUED', next_attempt_at=now, lock_token=None,
            lease_expires_at=None, finished_at=now if terminal else None, updated_at=now,
            last_error='LEASE_EXPIRED', history=_record(job, 'LEASE_EXPIRED', now))
    return count


def claim_next(now=None, lease_seconds=LEASE_SECONDS):
    if lease_seconds <= 0:
        raise ValueError('lease_seconds must be positive')
    now = now or timezone.now()
    recover_expired(now)
    candidates = BackgroundJob.objects.filter(status='QUEUED', next_attempt_at__lte=now,
                                              attempts__lt=F('max_attempts')).order_by('next_attempt_at', 'created_at')
    for pk in candidates.values_list('pk', flat=True)[:100]:
        token = uuid.uuid4()
        changed = BackgroundJob.objects.filter(pk=pk, status='QUEUED', next_attempt_at__lte=now,
                                                attempts__lt=F('max_attempts')).update(
            status='RUNNING', attempts=F('attempts') + 1, lock_token=token, started_at=now,
            finished_at=None, lease_expires_at=now + timedelta(seconds=lease_seconds), updated_at=now)
        if changed:
            return BackgroundJob.objects.select_related('company', 'created_by').get(pk=pk, lock_token=token)
    return None


def finish(job, *, result=None, error=''):
    """Only the current, unexpired claim can write completion or retry state."""
    now = timezone.now()
    # Persist only allowlisted codes and identifiers, never exception messages.
    error = error if error in ('BACKUP_FAILED', 'INVALID_TASK', 'LEASE_EXPIRED') else ('BACKUP_FAILED' if error else '')
    terminal = bool(error) and job.attempts >= job.max_attempts
    result = {'backup_id': str(result['backup_id'])} if result and 'backup_id' in result else {}
    return bool(BackgroundJob.objects.filter(pk=job.pk, status='RUNNING', lock_token=job.lock_token,
                                            lease_expires_at__gt=now).update(
        status=('FAILED' if terminal else 'QUEUED') if error else 'SUCCEEDED',
        next_attempt_at=now + timedelta(seconds=min(3600, 30 * 2 ** min(job.attempts - 1, 7))),
        finished_at=now if terminal or not error else None, updated_at=now, lock_token=None,
        lease_expires_at=None, result=result, last_error=error, history=_record(job, error, now)))


def retry_failed(job):
    try:
        with transaction.atomic():
            return bool(BackgroundJob.objects.filter(pk=job.pk, company=job.company, status='FAILED').update(
                status='QUEUED', attempts=0, next_attempt_at=timezone.now(), finished_at=None,
                last_error='', result={}, updated_at=timezone.now()))
    except IntegrityError:  # A newer active backup for the same module already exists.
        return False


def execute(job):
    if not BackgroundJob.objects.filter(pk=job.pk, status='RUNNING', lock_token=job.lock_token,
                                        lease_expires_at__gt=timezone.now()).exists():
        return False
    if job.task_kind != 'BACKUP':
        return finish(job, error='INVALID_TASK')
    try:
        _validate(job.company, job.payload)
    except (ValueError, TypeError):
        return finish(job, error='INVALID_TASK')
    try:
        from apps.plateforme.services.backups import run_backup
        b = run_backup(job.company, job.payload['module_code'], job.payload['kind'],
                       job.payload['origin'], job.created_by)
        if b.status != Backup.DONE:
            return finish(job, error='BACKUP_FAILED')
        return finish(job, result={'backup_id': str(b.pk)})
    except Exception:
        return finish(job, error='BACKUP_FAILED')
