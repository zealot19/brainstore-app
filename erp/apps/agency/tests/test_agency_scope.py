"""A managed local database has its own realm and never acquires platform authority."""
import uuid
import pytest
from django.test import override_settings
from apps.tenancy.context import TenantScope,TenantContextError,tenant_scope,database_alias

NODE=uuid.uuid4()


@override_settings(AGENCY_MODE=True,AGENCY_INSTALLATION_ID=str(NODE),AGENCY_COMPANY_SLUG="amour-mezam")
def test_local_agency_scope_is_explicit_and_bound_to_the_installed_node():
    with pytest.raises(TenantContextError):database_alias()
    scope=TenantScope.agency()
    assert scope.mode=="agency" and scope.database=="default" and scope.tenant_id==NODE
    with tenant_scope(scope):assert database_alias()=="default"
    with pytest.raises(TenantContextError):TenantScope(uuid.uuid4(),"amour-mezam","default",mode="agency")
    with pytest.raises(TenantContextError):TenantScope.control()


@override_settings(AGENCY_MODE=True,AGENCY_INSTALLATION_ID=str(NODE),AGENCY_COMPANY_SLUG="amour-mezam")
def test_local_cookies_and_cache_have_node_realms_and_local_urls():
    from apps.tenancy.cookies import cookie_names
    from apps.tenancy.cache import tenant_cache_key
    from apps.tenancy.urls import scoped_url
    scope=TenantScope.agency()
    assert all(NODE.hex in value for value in cookie_names(scope).values())
    with tenant_scope(scope):
        assert str(NODE) in tenant_cache_key("permissions","",1)
        assert scoped_url("/connexion/")=="/connexion/"


@pytest.mark.django_db(databases="__all__",transaction=True)
@override_settings(AGENCY_MODE=True,AGENCY_INSTALLATION_ID=str(NODE),AGENCY_COMPANY_SLUG="amour-mezam")
def test_local_operational_access_cannot_read_central_directory():
    from apps.iam.models import User
    from apps.tenancy.models import Tenant
    with tenant_scope(TenantScope.agency()):
        assert User.objects.count()==0
        with pytest.raises(TenantContextError):Tenant.objects.count()
