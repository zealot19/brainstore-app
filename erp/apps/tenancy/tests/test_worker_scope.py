"""Workers and maintenance cannot inherit another request or clear its cache."""
from types import SimpleNamespace

import pytest
from django.core.cache import cache
from django.core.management import call_command
from django.test import override_settings

from apps.core import context
from apps.core.models import Company
from apps.iam.models import User
from apps.tenancy.context import TenantScope, tenant_scope, current_scope
from apps.tenancy.tests.test_tenant_requests import companies
from apps.tenancy.tests.test_owner_support import owned_company

pytestmark = pytest.mark.django_db(databases="__all__", transaction=True)


def test_worker_enters_each_ready_company_and_restores_the_caller(companies):
    from apps.tenancy.workers import for_each_tenant
    caller = SimpleNamespace(is_authenticated=True, username="caller")
    request = SimpleNamespace(user=caller, company=object())
    seen = []
    def handle(tenant):
        seen.append((tenant.slug, current_scope().database, context.get_user(), context.get_request()))
        return Company.objects.get().code
    with context.request_context(request):
        result = for_each_tenant(handle)
        assert context.get_user() is caller and context.get_request() is request
    assert result == ["AMOUR", "MOGHAMO"]
    assert seen == [("amour-mezam", "tenant_a", None, None), ("moghamo", "tenant_b", None, None)]
    assert current_scope() is None


def test_worker_error_restores_control_context_and_original_actor(companies):
    from apps.tenancy.workers import for_each_tenant
    caller = object()
    def fail(tenant):
        raise RuntimeError("synthetic worker failure")
    with tenant_scope(TenantScope.control()), context.acting_as(caller, None):
        with pytest.raises(RuntimeError):
            for_each_tenant(fail)
        assert current_scope().mode == "control" and context.get_user() is caller


def test_worker_does_not_inherit_an_authorized_support_visit(owned_company):
    from apps.tenancy.workers import for_each_tenant
    from apps.tenancy.support import open_support_session, claim_support_session, support_scope, current_support
    general, tenant, scope, owner = owned_company
    with tenant_scope(TenantScope.control()):
        proof = open_support_session(general, tenant, "Inspect background queue")
    access = claim_support_session(proof)
    with support_scope(access):
        result = for_each_tenant(lambda tenant: (current_support(), context.get_user(), context.get_request()))
        assert current_support() is access
    assert result == [(None, None, None)]


def test_saas_scheduler_and_job_runner_process_company_queues_without_control_rows(companies, tmp_path):
    from apps.plateforme.models import BackgroundJob, Backup, InstalledModule
    from apps.plateforme import manifests
    from apps.plateforme.services.catalogue import sync_catalog
    from unittest.mock import patch
    for scope, tenant in companies:
        with tenant_scope(scope):
            user = User.objects.get(username="manager")
            manifest = manifests.get("ADMIN")
            sync_catalog(manifest)
            InstalledModule.objects.create(company=user.company, code="ADMIN", name=manifest["name"],
                                           semver=manifest["version"], manifest=manifest, is_system=True)
    with override_settings(BACKUP_ROOT=tmp_path/"backups"):
        with patch("apps.plateforme.management.commands.schedule_due_backups.due_backups", return_value=[("ADMIN", Backup.DATA)]):
            call_command("schedule_due_backups", verbosity=0)
        call_command("run_background_jobs", once=True, verbosity=0)
        for scope, tenant in companies:
            with tenant_scope(scope):
                job = BackgroundJob.objects.get()
                assert job.status == BackgroundJob.SUCCEEDED
                assert job.created_by_id is None
                backup = Backup.objects.get()
                assert backup.status == Backup.DONE
                assert scope.tenant_id.hex in backup.file_path
    assert BackgroundJob.objects.using("default").count() == 0
    assert current_scope() is None


def test_saas_worker_alone_runs_a_queued_company_backup(companies, tmp_path):
    """The single supervised SaaS worker must not leave company backups queued (QA DEF-20)."""
    from apps.plateforme.models import BackgroundJob, Backup, InstalledModule
    from apps.plateforme import manifests
    from apps.plateforme.services.catalogue import sync_catalog
    from apps.plateforme.services.jobs import enqueue_backup
    scope, tenant = companies[0]
    with tenant_scope(scope):
        user = User.objects.get(username="manager")
        manifest = manifests.get("ADMIN")
        sync_catalog(manifest)
        InstalledModule.objects.create(company=user.company, code="ADMIN", name=manifest["name"],
                                       semver=manifest["version"], manifest=manifest, is_system=True)
        enqueue_backup(user.company, "ADMIN", Backup.DATA, user=user)
    with override_settings(BACKUP_ROOT=tmp_path/"backups", SAAS_ENABLED=True):
        call_command("saas_worker", once=True, verbosity=0)
    with tenant_scope(scope):
        assert BackgroundJob.objects.get().status == BackgroundJob.SUCCEEDED
        assert Backup.objects.get().status == Backup.DONE
    assert current_scope() is None


def test_clearing_one_company_cache_preserves_other_company_entries(companies):
    from apps.plateforme.services.maintenance import clear_cache
    a, b = (value[0] for value in companies)
    with tenant_scope(a):
        cache.set("business-dashboard", "amour-cached")
    with tenant_scope(b):
        cache.set("business-dashboard", "moghamo-cached")
    with tenant_scope(a):
        user = User.objects.get(username="manager")
        clear_cache(user.company, user)
        assert cache.get("business-dashboard") is None
    with tenant_scope(b):
        assert cache.get("business-dashboard") == "moghamo-cached"


def test_unscoped_cache_maintenance_fails_before_flushing_other_companies(companies):
    from apps.plateforme.services.maintenance import clear_cache
    from apps.tenancy.context import TenantContextError
    a, b = (value[0] for value in companies)
    with tenant_scope(a):
        user = User.objects.get(username="manager")
        company = user.company
    with tenant_scope(b):
        cache.set("must-survive-invalid-call", "moghamo")
    with pytest.raises(TenantContextError):
        clear_cache(company, user)
    with tenant_scope(b):
        assert cache.get("must-survive-invalid-call") == "moghamo"


def test_company_console_command_resolves_company_code_without_default_business_queries(companies):
    import io, json
    for scope, tenant in companies:
        tenant.company_code = tenant.name
        tenant.save(update_fields=["company_code"])
    output = io.StringIO()
    call_command("recovery_status", company="AMOUR", stdout=output)
    report = json.loads(output.getvalue())
    assert report["company_id"] == str(companies[0][1].company_id)
    assert current_scope() is None


def test_unselected_replica_command_has_a_clear_error_before_any_write(companies):
    from django.core.management.base import CommandError
    with pytest.raises(CommandError, match="tenant|entreprise|company"):
        call_command("sync_peer", node="synthetic-unused-node", revoke=True)
    assert current_scope() is None


def test_scheduled_hr_command_uses_each_company_context(companies):
    from unittest.mock import patch
    seen = []
    def apply():
        seen.append((current_scope().slug if current_scope() else None, context.get_user()))
        return 0
    with patch("apps.hr.management.commands.hr_daily.apply_scheduled", side_effect=apply):
        call_command("hr_daily")
    assert seen == [("amour-mezam", None), ("moghamo", None)]


def test_saas_cannot_activate_paid_modules_through_legacy_seed_commands(companies):
    from django.core.management.base import CommandError
    with pytest.raises(CommandError, match="licen|verified"):
        call_command("enable_hr")


def test_worker_releases_idle_company_connections_after_success_and_failure(companies):
    from django.db import connections
    from unittest.mock import patch
    from apps.tenancy.workers import for_each_tenant
    connection = connections["tenant_a"]
    with patch.object(connection, "close", wraps=connection.close) as closed:
        for_each_tenant(lambda tenant: Company.objects.get().pk, slug="amour-mezam")
        assert closed.call_count == 1
        def fail(tenant):
            raise RuntimeError("Synthetic job failure")
        with pytest.raises(RuntimeError):
            for_each_tenant(fail, slug="amour-mezam")
        assert closed.call_count == 2
    # Nested callers retain their transaction; closing here would roll it back.
    from apps.tenancy import db
    with tenant_scope(companies[0][0]), db.atomic():
        with patch.object(connection, "close", wraps=connection.close) as closed:
            for_each_tenant(lambda tenant: Company.objects.get().pk, slug="amour-mezam")
            assert not closed.called
            assert Company.objects.count() == 1
