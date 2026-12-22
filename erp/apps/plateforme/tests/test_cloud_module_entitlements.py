from datetime import timedelta
from unittest.mock import patch
import pytest
from django.http import HttpResponse
from django.test import Client,override_settings
from django.urls import path
from django.utils import timezone
from apps.iam.decorators import require_priv
from apps.tenancy.tests.test_owner_support import owned_company,colleague

pytestmark=pytest.mark.django_db(databases='__all__',transaction=True)


@require_priv('BOOKING.qa.read')
def booking(request):return HttpResponse('licensed booking')


@require_priv('ACCOUNTING.qa.read')
def accounting(request):return HttpResponse('licensed accounting')


urlpatterns=[path('licensed-booking/',booking),path('licensed-accounting/',accounting)]


@pytest.fixture
def role_user(owned_company):
    from apps.iam.models import Profile
    from apps.iam.services.privileges import grant_full,save_profile_tree
    from apps.plateforme.services.catalogue import sync_catalog
    from apps.plateforme.models import InstalledModule
    from apps.core.crypto import encrypt
    from apps.plateforme.services.licences import issue
    owner=owned_company[3]
    profile=Profile.objects.create(company=owner.company,name='Both module role')
    for code in ('BOOKING','ACCOUNTING'):
        sync_catalog({'code':code,'name':code,'functions':[{'code':'qa','label':'QA',
                      'privileges':[{'code':'read','label':'Read','is_read':True}]}]})
        InstalledModule.objects.create(company=owner.company,code=code,name=code,semver='1')
    booking_module=InstalledModule.objects.get(company=owner.company,code='BOOKING')
    booking_module.licence_key_enc=encrypt(issue(owner.company.code,'BOOKING'))
    booking_module.save()
    user=colleague(owner,'module.viewer')
    save_profile_tree(profile,grant_full(profile,['BOOKING','ACCOUNTING']),owner)
    user.profiles.add(profile)
    return user


def test_valid_booking_never_unseals_unsigned_accounting_role_or_route(role_user):
    from apps.iam.services.privileges import effective
    from apps.plateforme.services.entitlements import valid_business_licence
    assert valid_business_licence(role_user.company)
    assert 'BOOKING.qa.read' in effective(role_user)
    assert 'ACCOUNTING.qa.read' not in effective(role_user)
    # The tenant scope is supplied by the fixture; retain real session/auth,
    # request-company and global licence middleware for this isolated route test.
    middleware=['django.contrib.sessions.middleware.SessionMiddleware',
                'django.contrib.auth.middleware.AuthenticationMiddleware',
                'apps.core.middleware.RequestContextMiddleware',
                'apps.plateforme.middleware.BusinessLicenceMiddleware']
    with override_settings(ROOT_URLCONF=__name__,MIDDLEWARE=middleware):
        client=Client();client.force_login(role_user)
        assert client.get('/licensed-booking/').status_code==200
        assert client.get('/licensed-accounting/').status_code==403


def test_cloud_module_rights_cannot_outlive_code_expiry_while_other_module_valid(role_user):
    from apps.iam.services.privileges import effective
    from apps.plateforme.models import InstalledModule
    from apps.plateforme.services.licences import issue
    from apps.plateforme.services.entitlements import valid_business_licence
    from apps.core.crypto import encrypt
    expiry=timezone.localdate()+timedelta(days=1)
    module=InstalledModule.objects.get(company=role_user.company,code='ACCOUNTING')
    module.licence_key_enc=encrypt(issue(role_user.company.code,'ACCOUNTING',expiry))
    module.save()
    assert 'ACCOUNTING.qa.read' in effective(role_user)
    with patch('django.utils.timezone.localdate',return_value=expiry+timedelta(days=1)):
        assert valid_business_licence(role_user.company)
        assert 'BOOKING.qa.read' in effective(role_user)
        assert 'ACCOUNTING.qa.read' not in effective(role_user)


@pytest.mark.parametrize('issuer_company,issuer_module',[('OTHER','ACCOUNTING'),('AMOUR','BOOKING')])
def test_wrong_company_or_module_code_cannot_grant_active_accounting(role_user,issuer_company,issuer_module):
    from apps.iam.services.privileges import effective
    from apps.plateforme.models import InstalledModule
    from apps.plateforme.services.licences import issue
    from apps.core.crypto import encrypt
    module=InstalledModule.objects.get(company=role_user.company,code='ACCOUNTING')
    module.licence_key_enc=encrypt(issue(issuer_company,issuer_module));module.save()
    assert 'ACCOUNTING.qa.read' not in effective(role_user)


def test_navigation_and_functional_module_helpers_ignore_unsigned_status(role_user):
    from apps.ui.registry import Entry,module_installed
    from apps.iam.services.role_templates import installed_modules
    from apps.accounting.imports import module_installed as import_module
    from apps.plateforme.models import InstalledModule
    InstalledModule.objects.create(company=role_user.company,code='HRPAYROLL',name='HR',semver='1')
    assert module_installed(role_user,'BOOKING')
    assert not module_installed(role_user,'HRPAYROLL')
    entry=Entry('qa-self','perso','Self payroll','espace:my_payslips',needs_module='HRPAYROLL')
    assert not entry.allowed(role_user)
    assert 'HRPAYROLL' not in installed_modules(role_user.company)
    assert not import_module(role_user.company,'G_HR')


@pytest.mark.parametrize('view_name',['my_payslips','my_payslip','my_leaves'])
def test_direct_selfservice_routes_refuse_unlicensed_hr(role_user,view_name):
    import uuid
    from django.core.exceptions import PermissionDenied
    from django.test import RequestFactory
    from apps.espace import views
    from apps.plateforme.models import InstalledModule
    InstalledModule.objects.create(company=role_user.company,code='HRPAYROLL',name='HR',semver='1')
    request=RequestFactory().get('/moi/');request.user=role_user;request.company=role_user.company
    args=[uuid.uuid4()] if view_name=='my_payslip' else []
    with pytest.raises(PermissionDenied):
        getattr(views,view_name)(request,*args)


@pytest.mark.parametrize('actor',['staff','owner','anonymous'])
def test_central_module_path_gate_blocks_unlicensed_module_even_with_other_valid_code(role_user,owned_company,actor):
    from types import SimpleNamespace
    from django.test import RequestFactory
    from django.contrib.auth.models import AnonymousUser
    from apps.plateforme.middleware import BusinessLicenceMiddleware
    user={'staff':role_user,'owner':owned_company[3],'anonymous':AnonymousUser()}[actor]
    request=RequestFactory().get('/comptabilite/');request.user=user
    request.company=None if actor=='anonymous' else role_user.company
    request.tenant=SimpleNamespace(company_id=role_user.company_id)
    gate=BusinessLicenceMiddleware(lambda request:HttpResponse('allowed'))
    assert gate(request).status_code in (403,423)
    request.path_info='/transport/billetterie/client/'
    assert gate(request).status_code==200



def test_standalone_keeps_existing_unsigned_installation_semantics(role_user):
    from apps.ui.registry import module_installed
    from apps.iam.services.privileges import effective
    with override_settings(SAAS_ENABLED=False,AGENCY_MODE=False):
        assert module_installed(role_user,'ACCOUNTING')
        assert 'ACCOUNTING.qa.read' in effective(role_user)
