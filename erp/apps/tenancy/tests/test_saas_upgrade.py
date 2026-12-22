import importlib
import uuid
from io import StringIO
from unittest.mock import patch
import pytest
from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import override_settings,RequestFactory
from apps.core import context
from apps.tenancy.context import TenantScope,tenant_scope,current_scope
from apps.tenancy.models import Tenant,PlatformAuthority
from apps.tenancy.tests.test_owner_support import owned_company

pytestmark=pytest.mark.django_db(databases='__all__',transaction=True)


@pytest.fixture(autouse=True)
def cli_control_context(owned_company):
    with tenant_scope(TenantScope.control()):
        yield


def test_explicit_tenant_uses_existing_privileged_upgrade_in_clean_context(owned_company):
    command=importlib.import_module('apps.tenancy.management.commands.saas_migrate')
    general,tenant,_,_=owned_company
    seen=[]
    def migrate(selected,record):
        assert selected.pk==tenant.pk and record=={'verified':'deployment manifest'}
        assert current_scope().database=='tenant_a'
        assert context.get_user() is None and context.get_request() is None
        from apps.tenancy.support import current_support
        assert current_support() is None
        seen.append(selected.pk)
    with tenant_scope(TenantScope.control()),context.acting_as(general,general.company),\
         patch.object(command,'read_manifest',return_value={'verified':'deployment manifest'}),\
         patch.object(command,'migrate_company_schema',side_effect=migrate):
        call_command('saas_migrate','--tenant',tenant.slug,'--backup-confirmed',stdout=StringIO())
    assert seen==[tenant.pk]


def test_missing_backup_confirmation_refuses_before_privileged_changes(owned_company):
    command=importlib.import_module('apps.tenancy.management.commands.saas_migrate')
    with patch.object(command,'migrate_company_schema') as migrate,pytest.raises(CommandError,match='backup'):
        call_command('saas_migrate','--all-tenants',stdout=StringIO())
    migrate.assert_not_called()


def test_foreign_physical_company_identity_refuses_migration(owned_company):
    command=importlib.import_module('apps.tenancy.management.commands.saas_migrate')
    tenant=owned_company[1]
    Tenant.objects.filter(pk=tenant.pk).update(company_id=uuid.uuid4())
    with patch.object(command,'migrate_company_schema') as migrate,pytest.raises(CommandError):
        call_command('saas_migrate','--tenant',tenant.slug,'--backup-confirmed',stdout=StringIO())
    migrate.assert_not_called()


def test_control_upgrade_does_not_load_user_rows_or_tenant_connections(owned_company):
    command=importlib.import_module('apps.tenancy.management.commands.saas_migrate')
    calls=[]
    def migrate(*args,**kwargs):
        assert current_scope().mode=='control'
        calls.append((args,kwargs))
    with patch.object(command,'call_command',side_effect=migrate),patch.object(command,'register_database') as register:
        call_command('saas_migrate','--control',stdout=StringIO())
    assert calls==[(('migrate',),{'database':'default','interactive':False,'verbosity':0})]
    register.assert_not_called()


def test_tenant_and_http_scope_cannot_start_upgrade(owned_company):
    scope=owned_company[2]
    with tenant_scope(scope),pytest.raises(CommandError):
        call_command('saas_migrate','--control',stdout=StringIO())
    with context.request_context(RequestFactory().get('/platform/')),pytest.raises(CommandError):
        call_command('saas_migrate','--control',stdout=StringIO())


def test_requires_existing_platform_authority_and_dedicated_saas_mode(owned_company):
    with override_settings(SAAS_ENABLED=False),pytest.raises(CommandError):
        call_command('saas_migrate','--control',stdout=StringIO())
    with override_settings(AGENCY_MODE=True),pytest.raises(CommandError):
        call_command('saas_migrate','--control',stdout=StringIO())
    PlatformAuthority.objects.all().delete()
    with pytest.raises(CommandError):
        call_command('saas_migrate','--control',stdout=StringIO())
