from datetime import timedelta
from unittest.mock import patch

import pytest
from django.core.management import call_command
from django.utils import timezone

from apps.plateforme.models import Backup
from conftest import H


def queue(company, **kw):
    from apps.plateforme.services import jobs
    return jobs.enqueue_backup(company, 'ADMIN', **kw)


def test_queue_deduplicates_active_then_allows_after_completion(seeded):
    from apps.plateforme.services import jobs
    a = queue(seeded)
    assert queue(seeded).pk == a.pk
    claimed = jobs.claim_next()
    assert claimed.pk == a.pk and claimed.attempts == 1
    assert jobs.claim_next() is None
    assert jobs.finish(claimed, result={'backup_id': 'safe'})
    a.refresh_from_db()
    assert a.status == 'SUCCEEDED'
    assert queue(seeded).pk != a.pk


def test_failure_backoff_terminal_and_manual_retry(seeded):
    from apps.plateforme.services import jobs
    a = queue(seeded, max_attempts=2)
    first = jobs.claim_next()
    assert jobs.finish(first, error='BACKUP_FAILED')
    a.refresh_from_db()
    assert a.status == 'QUEUED' and a.next_attempt_at > timezone.now()
    assert a.history[0]['error'] == 'BACKUP_FAILED'
    assert jobs.claim_next() is None
    assert not jobs.retry_failed(a)
    a.next_attempt_at = timezone.now() - timedelta(seconds=1)
    a.save(update_fields=['next_attempt_at'])
    assert jobs.finish(jobs.claim_next(), error='BACKUP_FAILED')
    a.refresh_from_db()
    assert a.status == 'FAILED'
    assert jobs.retry_failed(a)
    a.refresh_from_db()
    assert a.attempts == 0 and a.status == 'QUEUED' and len(a.history) == 2


def test_stale_completion_cannot_overwrite_new_claim(seeded):
    from apps.plateforme.services import jobs
    a = queue(seeded)
    first = jobs.claim_next()
    type(a).objects.filter(pk=a.pk).update(lease_expires_at=timezone.now() - timedelta(seconds=1))
    second = jobs.claim_next()
    assert second.pk == first.pk and second.lock_token != first.lock_token
    assert not jobs.finish(first, result={'backup_id': 'obsolete'})
    assert jobs.finish(second, result={'backup_id': 'current'})
    a.refresh_from_db()
    assert a.result == {'backup_id': 'current'}
    assert a.history[0]['error'] == 'LEASE_EXPIRED'


def test_expired_last_attempt_is_terminal(seeded):
    from apps.plateforme.services import jobs
    a = queue(seeded, max_attempts=1)
    jobs.claim_next()
    type(a).objects.filter(pk=a.pk).update(lease_expires_at=timezone.now() - timedelta(seconds=1))
    assert jobs.claim_next() is None
    a.refresh_from_db()
    assert a.status == 'FAILED' and a.last_error == 'LEASE_EXPIRED'


def test_worker_executes_backup_and_does_not_store_exception_secrets(seeded):
    from apps.plateforme.services import jobs
    a = queue(seeded, max_attempts=1)
    with patch('apps.plateforme.services.backups.run_backup', side_effect=RuntimeError('password=secret')):
        call_command('run_background_jobs', once=True)
    a.refresh_from_db()
    assert a.status == 'FAILED' and a.last_error == 'BACKUP_FAILED'
    assert 'secret' not in str(a.history)
    jobs.retry_failed(a)
    b = Backup.objects.create(company=seeded, module_code='ADMIN', status=Backup.DONE)
    with patch('apps.plateforme.services.backups.run_backup', return_value=b):
        call_command('run_background_jobs', once=True)
    a.refresh_from_db()
    assert a.status == 'SUCCEEDED' and a.result == {'backup_id': str(b.pk)}


def test_rejects_unsupported_payload_and_other_tenant(seeded):
    from apps.core.models import Company
    from apps.plateforme.services import jobs
    other = Company.objects.create(code='OTHER')
    with pytest.raises(ValueError):
        jobs.enqueue_backup(other, 'ADMIN')
    with pytest.raises(ValueError):
        jobs.enqueue_backup(seeded, 'ADMIN', kind='EXEC')
    assert queue(seeded).company_id == seeded.pk


def test_create_backup_enqueues_and_jobs_visibility_is_tenant_scoped(admin_client, seeded):
    from apps.core.models import Company
    from apps.plateforme.models import BackgroundJob
    with patch('apps.plateforme.services.backups.run_backup') as run:
        r = admin_client.post('/securite/sauvegardes/nouveau/', {'module_code': 'ADMIN', 'kind': 'DATA'}, **H)
    assert r.status_code == 200, r.content
    assert not run.called
    a = BackgroundJob.objects.get(company=seeded)
    assert a.status == 'QUEUED'
    other = Company.objects.create(code='OTHER')
    hidden = BackgroundJob.objects.create(company=other, task_kind='BACKUP', payload={}, dedupe_key='hidden')
    r = admin_client.get('/securite/sauvegardes/taches/')
    assert r.status_code == 200 and str(a.pk) in r.content.decode() and str(hidden.pk) not in r.content.decode()
    assert admin_client.post(f'/securite/sauvegardes/taches/{hidden.pk}/relancer/').status_code == 404
    assert admin_client.post(f'/securite/sauvegardes/taches/{a.pk}/relancer/').status_code == 409


def test_scheduler_deduplicates(seeded):
    from apps.plateforme.models import BackgroundJob
    call_command('schedule_due_backups')
    count = BackgroundJob.objects.count()
    assert count > 0
    call_command('schedule_due_backups')
    assert BackgroundJob.objects.count() == count


def test_jobs_require_read_and_retry_requires_create(admin_client, seeded):
    from apps.iam.models import User
    a = queue(seeded)
    with patch.object(User, 'has_priv', return_value=False):
        assert admin_client.get('/securite/sauvegardes/taches/').status_code == 403
    with patch.object(User, 'has_priv', side_effect=lambda code: code != 'ADMIN.sauvegardes.create'):
        assert admin_client.post(f'/securite/sauvegardes/taches/{a.pk}/relancer/').status_code == 403
    assert admin_client.get(f'/securite/sauvegardes/taches/{a.pk}/relancer/').status_code == 405


def test_jobs_are_excluded_from_restoration_payload(seeded):
    from apps.plateforme.models import BackgroundJob
    from apps.plateforme.services.backups import module_models
    assert BackgroundJob not in module_models('ADMIN')


def test_unknown_database_task_cannot_execute_callable(seeded):
    from apps.plateforme.services import jobs
    a = queue(seeded, max_attempts=1)
    type(a).objects.filter(pk=a.pk).update(task_kind='os.system', payload={'command': 'unsafe'})
    assert jobs.execute(jobs.claim_next())
    a.refresh_from_db()
    assert a.status == 'FAILED' and a.last_error == 'INVALID_TASK'


def test_retry_cannot_create_duplicate_active_backup(seeded):
    from apps.plateforme.services import jobs
    a = queue(seeded, max_attempts=1)
    jobs.finish(jobs.claim_next(), error='BACKUP_FAILED')
    newer = queue(seeded)
    assert newer.pk != a.pk
    assert not jobs.retry_failed(a)


def test_failed_backup_record_is_retried_and_expired_owner_cannot_finish(seeded):
    from apps.plateforme.services import jobs
    a = queue(seeded)
    failed = Backup.objects.create(company=seeded, module_code='ADMIN', status=Backup.FAILED)
    with patch('apps.plateforme.services.backups.run_backup', return_value=failed):
        jobs.execute(jobs.claim_next())
    a.refresh_from_db()
    assert a.status == 'QUEUED' and a.last_error == 'BACKUP_FAILED'
    a.next_attempt_at = timezone.now()
    a.save(update_fields=['next_attempt_at'])
    claim = jobs.claim_next()
    type(a).objects.filter(pk=a.pk).update(lease_expires_at=timezone.now() - timedelta(seconds=1))
    assert not jobs.finish(claim, result={'backup_id': 'expired'})


def test_obsolete_claim_does_not_start_an_external_backup(seeded):
    from apps.plateforme.services import jobs
    a = queue(seeded)
    claim = jobs.claim_next()
    type(a).objects.filter(pk=a.pk).update(lease_expires_at=timezone.now() - timedelta(seconds=1))
    jobs.claim_next()
    with patch('apps.plateforme.services.backups.run_backup') as run:
        assert not jobs.execute(claim)
    assert not run.called


@pytest.mark.django_db(transaction=True)
def test_postgresql_concurrent_workers_claim_job_once():
    from concurrent.futures import ThreadPoolExecutor
    from threading import Barrier
    from django.db import close_old_connections, connection
    from apps.core.models import Company
    from apps.plateforme.models import InstalledModule
    from apps.plateforme.services import jobs
    if connection.vendor != 'postgresql':
        pytest.skip('Independent PostgreSQL connection contention check')
    company = Company.objects.create(code='QUEUE-CONTENTION')
    InstalledModule.objects.create(company=company, code='ADMIN', name='Administration', semver='1.0.0')
    job = queue(company)
    barrier = Barrier(2)

    def claim():
        close_old_connections()
        try:
            barrier.wait(timeout=10)
            found = jobs.claim_next()
            return str(found.pk) if found else None
        finally:
            close_old_connections()

    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(lambda _: claim(), range(2)))
    assert results.count(str(job.pk)) == 1 and results.count(None) == 1
    job.refresh_from_db()
    assert job.attempts == 1 and job.status == 'RUNNING'
