import pytest
import uuid
from django.core.exceptions import PermissionDenied, ValidationError
from django.test import RequestFactory, override_settings
from django.http import HttpResponse
from apps.tenancy.tests.test_owner_support import owned_company, colleague
from apps.tenancy.context import tenant_scope, TenantScope
from apps.core.models import Branch
from apps.plateforme.models import InstalledModule

pytestmark = pytest.mark.django_db(databases='__all__', transaction=True)


def test_general_creates_only_explicit_tenant_branch_without_owner_impersonation(owned_company):
    from apps.tenancy.company_admin import create_agency
    from apps.audit.models import AuditEvent
    general, tenant, scope, owner = owned_company
    with tenant_scope(TenantScope.control()):
        agency = create_agency(general, tenant.pk, {'code':'DLA','name':'Douala','city':'Douala'})
    with tenant_scope(scope):
        agency.refresh_from_db()
        assert agency.company_id == owner.company_id
        assert agency.created_by_id is None
        event = AuditEvent.objects.get(action='company_agency_create')
        assert event.user_id is None
        assert event.params['global_actor_id'] == str(general.pk)
        assert event.params['tenant_id'] == str(tenant.pk)
    with tenant_scope(TenantScope(uuid.uuid4(),'other','tenant_b')):
        assert not Branch.objects.filter(code='DLA').exists()


def test_staff_cannot_create_global_agency_or_assign_licence(owned_company):
    from apps.tenancy.company_admin import create_agency, assign_company_licence
    _, tenant, scope, owner = owned_company
    with tenant_scope(scope):
        staff=colleague(owner)
        with pytest.raises(PermissionDenied):
            create_agency(staff, tenant.pk, {'code':'BAD','name':'Bad','city':'Douala'})
        with pytest.raises(PermissionDenied):
            assign_company_licence(staff, tenant.pk, 'BOOKING', 'invalid')


def test_invalid_license_never_changes_installed_module(owned_company):
    from apps.tenancy.company_admin import assign_company_licence
    from apps.core.errors import BusinessError
    general,tenant,scope,owner=owned_company
    with tenant_scope(scope):
        mod=InstalledModule.objects.create(company=owner.company,code='BOOKING',name='Transport',semver='1')
    with tenant_scope(TenantScope.control()):
        with pytest.raises((BusinessError,ValidationError)):
            assign_company_licence(general,tenant.pk,'BOOKING','invalid')
    with tenant_scope(scope):
        mod.refresh_from_db()
        assert not mod.licence_key_enc


def test_no_signed_business_license_locks_business_but_owner_recovery_survives(owned_company):
    from apps.plateforme.middleware import BusinessLicenceMiddleware
    _,tenant,scope,owner=owned_company
    middleware=BusinessLicenceMiddleware(lambda request: HttpResponse('allowed'))
    with tenant_scope(scope):
        InstalledModule.objects.create(company=owner.company,code='BOOKING',name='Transport',semver='1',status='ACTIVE')
        request=RequestFactory().get('/billetterie/');request.user=owner;request.company=owner.company
        with override_settings(SAAS_ENABLED=True):
            assert middleware(request).status_code==423
            request.path_info='/configuration/licences/'
            assert middleware(request).status_code==200
            request.user=colleague(owner)
            assert middleware(request).status_code==423


def test_control_plane_not_locked(owned_company):
    from apps.plateforme.middleware import BusinessLicenceMiddleware
    general,_,_,_=owned_company
    request=RequestFactory().get('/companies/');request.user=general;request.company=general.company
    with tenant_scope(TenantScope.control()),override_settings(SAAS_ENABLED=True):
        assert BusinessLicenceMiddleware(lambda request:HttpResponse('allowed'))(request).status_code==200


@pytest.mark.parametrize('issuer_company,issuer_module,expired',[
    ('OTHER','BOOKING',False),('AMOUR','BUSINESS',False),('AMOUR','BOOKING',True)])
def test_issuer_test_fixture_wrong_company_module_expiry_rejected(owned_company,issuer_company,issuer_module,expired):
    # Existing issuer is used solely for ephemeral unit-test fixtures, never production issuance.
    from datetime import timedelta
    from django.utils import timezone
    from apps.plateforme.services import licences
    from apps.tenancy.company_admin import assign_company_licence
    from apps.core.errors import BusinessError
    general,tenant,scope,owner=owned_company
    with tenant_scope(scope):
        mod=InstalledModule.objects.create(company=owner.company,code='BOOKING',name='Transport',semver='1')
    expiry=timezone.localdate()+timedelta(days=-1 if expired else 30)
    key=licences.issue(issuer_company,issuer_module,expiry)
    with tenant_scope(TenantScope.control()),pytest.raises((BusinessError,ValidationError)):
        assign_company_licence(general,tenant.pk,'BOOKING',key)
    with tenant_scope(scope):
        mod.refresh_from_db()
        assert not mod.licence_key_enc


def test_authentic_test_fixture_unlocks_then_expiry_relocks(owned_company):
    from datetime import timedelta
    from django.utils import timezone
    from unittest.mock import patch
    from apps.plateforme.services import licences
    from apps.tenancy.company_admin import assign_company_licence
    from apps.plateforme.services.entitlements import valid_business_licence
    general,tenant,scope,owner=owned_company
    expiry=timezone.localdate()+timedelta(days=1)
    key=licences.issue('AMOUR','BOOKING',expiry)
    with tenant_scope(scope):
        InstalledModule.objects.create(company=owner.company,code='BOOKING',name='Transport',semver='1')
    with tenant_scope(TenantScope.control()):
        assign_company_licence(general,tenant.pk,'BOOKING',key)
    with tenant_scope(scope):
        assert valid_business_licence(owner.company)
        with patch('django.utils.timezone.localdate',return_value=expiry+timedelta(days=1)):
            assert not valid_business_licence(owner.company)


def test_general_agency_creation_preserves_existing_branch_licence_limit(owned_company):
    from apps.tenancy.company_admin import create_agency
    from apps.core.errors import BusinessError
    general,tenant,scope,owner=owned_company
    with tenant_scope(scope):
        InstalledModule.objects.create(company=owner.company,code='ADMIN',name='Admin',semver='1',licence_max_branches=1)
        Branch.objects.create(company=owner.company,code='HQ',name='Head office',city='Douala')
    with tenant_scope(TenantScope.control()),pytest.raises(BusinessError):
        create_agency(general,tenant.pk,{'code':'DLA','name':'Douala','city':'Douala'})


def test_general_invalid_module_package_creates_no_entitlement(owned_company):
    from django.core.files.uploadedfile import SimpleUploadedFile
    from apps.core.errors import BusinessError
    from apps.tenancy import company_admin
    general,tenant,scope,owner=owned_company
    assert hasattr(company_admin,'install_company_module')
    with tenant_scope(TenantScope.control()),pytest.raises(BusinessError):
        company_admin.install_company_module(general,tenant.pk,SimpleUploadedFile('invalid.zip',b'not a signed package'))
    with tenant_scope(scope):
        assert not InstalledModule.objects.filter(company=owner.company).exists()


def test_missing_recovery_key_keeps_business_locked(owned_company,tmp_path):
    from apps.core.crypto import encrypt
    from apps.plateforme.services.licences import issue
    from apps.plateforme.services.entitlements import valid_business_licence
    _,_,scope,owner=owned_company
    with tenant_scope(scope):
        key=issue('AMOUR','BOOKING')
        InstalledModule.objects.create(company=owner.company,code='BOOKING',name='Transport',semver='1',licence_key_enc=encrypt(key))
        with override_settings(TENANT_KEY_ROOT=tmp_path):
            assert not valid_business_licence(owner.company)
