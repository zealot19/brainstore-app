"""Tenant selection is explicit, isolated and compatible with standalone mode."""
import asyncio
import uuid
from types import SimpleNamespace

import pytest
from django.test import override_settings
from apps.core.models import Company

A=uuid.UUID('aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa')
B=uuid.UUID('bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb')


def api():
    from apps.tenancy.context import TenantScope,tenant_scope,current_scope,database_alias,TenantContextError
    return TenantScope,tenant_scope,current_scope,database_alias,TenantContextError


def test_standalone_database_alias_remains_default():
    _,_,current,database,_=api()
    with override_settings(SAAS_ENABLED=False):
        assert current() is None and database()=='default'


def test_saas_has_no_implicit_business_database():
    _,_,_,database,error=api()
    with override_settings(SAAS_ENABLED=True):
        with pytest.raises(error):database()


def test_scope_restores_on_nested_context_and_exception():
    Scope,scope,current,database,_=api()
    with override_settings(SAAS_ENABLED=True):
        first=Scope(A,'amour-mezam','tenant_a');second=Scope(B,'moghamo','tenant_b')
        with scope(first):
            assert database()=='tenant_a'
            with pytest.raises(ValueError),scope(second):
                assert current()==second
                raise ValueError('simulated request failure')
            assert current()==first and database()=='tenant_a'
        assert current() is None


def test_async_requests_do_not_share_company_context():
    Scope,scope,current,database,_=api()
    async def work(value):
        with scope(value):
            await asyncio.sleep(0)
            return database(),current().tenant_id
    async def run():
        return await asyncio.gather(work(Scope(A,'amour-mezam','tenant_a')),work(Scope(B,'moghamo','tenant_b')))
    with override_settings(SAAS_ENABLED=True):
        assert asyncio.run(run())==[('tenant_a',A),('tenant_b',B)]
        assert current() is None


@pytest.mark.parametrize('database,slug',[('default','amour-mezam'),('tenant/other','amour-mezam'),('tenant_a','../other'),('tenant_a','MOGHAMO')])
def test_unsafe_or_control_tenant_scope_is_rejected(database,slug):
    Scope,_,_,_,error=api()
    with pytest.raises((error,ValueError)):Scope(A,slug,database)


def test_router_routes_orm_and_rejects_unscoped_access():
    Scope,scope,_,_,error=api()
    from apps.tenancy.router import TenantRouter
    router=TenantRouter()
    with override_settings(SAAS_ENABLED=True):
        with pytest.raises(error):router.db_for_read(Company)
        with scope(Scope(A,'amour-mezam','tenant_a')):
            assert router.db_for_read(Company)=='tenant_a'
            assert router.db_for_write(Company)=='tenant_a'


def test_router_rejects_object_from_another_tenant():
    Scope,scope,_,_,error=api()
    from apps.tenancy.router import TenantRouter
    router=TenantRouter();old=Company(code='A');old._state.db='tenant_a'
    with override_settings(SAAS_ENABLED=True),scope(Scope(B,'moghamo','tenant_b')):
        with pytest.raises(error):router.db_for_write(Company,instance=old)
        with pytest.raises(error):router.db_for_read(Company,instance=old)


def test_router_denies_cross_database_relations():
    _,_,_,_,_=api()
    from apps.tenancy.router import TenantRouter
    a=Company(code='A');a._state.db='tenant_a'
    b=Company(code='B');b._state.db='tenant_b'
    with override_settings(SAAS_ENABLED=True):assert TenantRouter().allow_relation(a,b) is False


def test_control_metadata_is_always_routed_to_control_database():
    Scope,scope,_,_,_=api()
    from apps.tenancy.router import TenantRouter
    model=SimpleNamespace(_meta=SimpleNamespace(app_label='tenancy',model_name='tenant'))
    with override_settings(SAAS_ENABLED=True),scope(Scope(A,'amour-mezam','tenant_a')):
        assert TenantRouter().db_for_read(model)=='default'


def test_control_scope_does_not_expose_business_models():
    Scope,scope,_,_,error=api()
    from apps.tenancy.router import TenantRouter
    from apps.business.models import Article
    with override_settings(SAAS_ENABLED=True),scope(Scope.control()):
        assert TenantRouter().db_for_read(Company)=='default'
        with pytest.raises(error):TenantRouter().db_for_read(Article)


@pytest.mark.parametrize("name", ["NumberSequence", "Currency", "ExchangeRate", "Attachment", "Draft"])
def test_control_scope_rejects_operational_core_records(name):
    Scope, scope, _, _, error = api()
    from apps.core import models
    from apps.tenancy.router import TenantRouter
    with override_settings(SAAS_ENABLED=True), scope(Scope.control()):
        with pytest.raises(error):
            TenantRouter().db_for_write(getattr(models, name))


def test_explicit_scope_keeps_orm_and_transactions_aligned_even_without_saas_http():
    Scope, scope, _, database, _ = api()
    from apps.tenancy.router import TenantRouter
    with override_settings(SAAS_ENABLED=False), scope(Scope(A, "amour-mezam", "tenant_a")):
        assert TenantRouter().db_for_write(Company) == database() == "tenant_a"



def test_activation_password_confirmation_is_redacted_from_audit_parameters():
    from apps.audit.services import sanitize
    assert sanitize({"confirm": "Test-Only-Confirmation@2026"}) == {"confirm": "***"}


def test_control_schema_preserves_only_the_required_sync_site_dependency():
    Scope, scope, _, _, error = api()
    from apps.tenancy.router import TenantRouter
    from apps.sync.models import Site
    router = TenantRouter()
    with override_settings(SAAS_ENABLED=True), scope(Scope.control()):
        assert router.allow_migrate("default", "sync", "site") is True
        assert router.allow_migrate("default", "sync", "changelog") is False
        with pytest.raises(error):
            router.db_for_read(Site)
