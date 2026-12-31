"""General Administrator issuance uses normal licence verification and private storage."""
from datetime import timedelta
import json
from django.contrib.messages.storage.fallback import FallbackStorage
from django.contrib.sessions.backends.signed_cookies import SessionStore
from django.test import RequestFactory, override_settings
from django.utils import timezone
import pytest

from apps.tenancy.context import TenantScope, tenant_scope
from apps.tenancy.tests.test_owner_support import owned_company

pytestmark = pytest.mark.django_db(databases="__all__", transaction=True)


def request_for(actor,method="get",data=None,query=""):
    factory=RequestFactory()
    request=getattr(factory,method)("/companies/00000000-0000-0000-0000-000000000001/manage/"+query,data or {})
    request.user=actor
    request.company=actor.company
    request.session=SessionStore()
    request._messages=FallbackStorage(request)
    return request


def test_general_can_generate_then_retrieve_same_module_code_on_later_visit(owned_company):
    from apps.tenancy.company_admin import manage
    from apps.core.crypto import decrypt
    from apps.plateforme.models import InstalledModule
    from apps.plateforme.services.licences import decode
    from apps.audit.models import AuditEvent
    general,tenant,scope,owner=owned_company
    expires=timezone.localdate()+timedelta(days=45)
    with tenant_scope(TenantScope.control()),override_settings(ROOT_URLCONF="apps.tenancy.control_urls"):
        response=manage(request_for(general,"post",{"action":"generate_licence","module":"BOOKING",
            "expires_on":expires.isoformat(),"max_users":25,"max_branches":3}),tenant.pk)
        assert response.status_code==302
    with tenant_scope(scope):
        module=InstalledModule.objects.get(company=owner.company,code="BOOKING")
        code=decrypt(module.licence_key_enc)
        assert code and code.encode() not in bytes(module.licence_key_enc)
        info=decode(code,"AMOUR","BOOKING")
        assert info['expires_on']==expires
        assert info['max_users']==25 and info['max_branches']==3
        assert module.licence_expires_on==expires
        assert code not in json.dumps(list(AuditEvent.objects.values('params','label')),default=str)
    for _ in range(2):
        with tenant_scope(TenantScope.control()),override_settings(ROOT_URLCONF="apps.tenancy.control_urls"):
            page=manage(request_for(general),tenant.pk)
            assert page.status_code==200
            assert code.encode() in page.content
            assert b'data-copy-licence' in page.content
            assert b'no-store' in page['Cache-Control'].encode()
            assert code not in page.get('Location','')


def test_generation_page_explains_administration_is_free_without_an_expiry(owned_company):
    from apps.tenancy.company_admin import manage
    general,tenant,_,_=owned_company
    with tenant_scope(TenantScope.control()),override_settings(ROOT_URLCONF="apps.tenancy.control_urls"):
        page=manage(request_for(general),tenant.pk)
    assert 'Gratuit' in page.content.decode()
    assert 'permanent' in page.content.decode().lower()
    assert b'value="ADMIN"' not in page.content


@pytest.mark.parametrize('changes',[{'module':'ADMIN'},{'module':'UNKNOWN'},
    {'expires_on':None},{'expires_on':'2001-01-01'},{'max_users':-1},{'max_branches':-1}])
def test_invalid_generation_does_not_install_or_activate_module(owned_company,changes):
    from apps.tenancy.company_admin import manage
    from apps.plateforme.models import InstalledModule
    general,tenant,scope,owner=owned_company
    data={'action':'generate_licence','module':'BUSINESS','expires_on':(timezone.localdate()+timedelta(days=30)).isoformat(),
          'max_users':10,'max_branches':2,**changes}
    # RequestFactory cannot encode None; an omitted required date is equivalent.
    data={key:value for key,value in data.items() if value is not None}
    with tenant_scope(TenantScope.control()),override_settings(ROOT_URLCONF="apps.tenancy.control_urls"):
        response=manage(request_for(general,'post',data),tenant.pk)
        assert response.status_code==200
    with tenant_scope(scope):assert not InstalledModule.objects.filter(company=owner.company,code='BUSINESS').exists()


def test_company_owner_cannot_use_general_licence_generation(owned_company):
    from apps.tenancy.company_admin import manage
    from django.core.exceptions import PermissionDenied
    _,tenant,scope,owner=owned_company
    with tenant_scope(scope),pytest.raises(PermissionDenied):
        manage(request_for(owner,'post',{'action':'generate_licence','module':'BOOKING',
            'expires_on':(timezone.localdate()+timedelta(days=30)).isoformat()}),tenant.pk)


def test_generating_for_one_agency_does_not_activate_other_agencies_or_company(owned_company):
    from apps.tenancy.company_admin import manage
    from apps.agency.models import BranchModuleLicence
    from apps.core.models import Branch
    from apps.plateforme.models import InstalledModule
    from apps.plateforme.services import bundled
    general,tenant,scope,owner=owned_company
    with tenant_scope(scope):
        first=Branch.objects.create(company=owner.company,code='DLA',name='Douala',city='Douala')
        second=Branch.objects.create(company=owner.company,code='YDE',name='Yaoundé',city='Yaoundé')
    with tenant_scope(TenantScope.control()),override_settings(ROOT_URLCONF="apps.tenancy.control_urls"):
        response=manage(request_for(general,'post',{'action':'generate_licence','module':'BOOKING',
            'expires_on':(timezone.localdate()+timedelta(days=30)).isoformat(),'max_users':10,'max_branches':1},
            '?agency='+str(first.pk)),tenant.pk)
        assert response.status_code==302
    with tenant_scope(scope):
        assert BranchModuleLicence.objects.filter(branch=first,code='BOOKING').exists()
        assert not BranchModuleLicence.objects.filter(branch=second,code='BOOKING').exists()
        assert not InstalledModule.objects.get(company=owner.company,code='BOOKING').licence_key_enc
        assert not any(row['active'] for row in bundled.catalogue(owner.company) if row['code']=='BOOKING')


@pytest.mark.parametrize('changes',[{'module':'ADMIN'},{'expires_on':'2001-01-01'},{'expires_on':''}])
def test_issuance_service_rejects_invalid_data_before_any_change(owned_company,changes):
    from apps.tenancy.licence_issuance import generate_company_licence
    from django.core.exceptions import ValidationError
    from apps.plateforme.models import InstalledModule
    general,tenant,scope,owner=owned_company
    data={'module':'BOOKING','expires_on':(timezone.localdate()+timedelta(days=30)).isoformat(),**changes}
    with tenant_scope(TenantScope.control()),pytest.raises(ValidationError):
        generate_company_licence(general,tenant.pk,data)
    with tenant_scope(scope):assert not InstalledModule.objects.filter(company=owner.company,code='BOOKING').exists()


def test_company_owner_cannot_issue_or_retrieve_codes_through_service(owned_company):
    from apps.tenancy.licence_issuance import generate_company_licence,saved_company_licences
    from django.core.exceptions import PermissionDenied
    _,tenant,scope,owner=owned_company
    with tenant_scope(scope):
        with pytest.raises(PermissionDenied):generate_company_licence(owner,tenant.pk,{'module':'BOOKING'})
        with pytest.raises(PermissionDenied):saved_company_licences(owner,tenant.pk)


def test_each_business_module_has_its_own_expiry_and_retrievable_code(owned_company):
    from apps.tenancy.licence_issuance import generate_company_licence,saved_company_licences
    from apps.plateforme.services.licences import decode
    general,tenant,_,_=owned_company
    expected={}
    with tenant_scope(TenantScope.control()):
        for code,days in [('BOOKING',30),('BUSINESS',60),('HRPAYROLL',90),('ACCOUNTING',120)]:
            expiry=timezone.localdate()+timedelta(days=days)
            key=generate_company_licence(general,tenant.pk,{'module':code,'expires_on':expiry.isoformat()})
            expected[code]=(key,expiry)
        rows=saved_company_licences(general,tenant.pk)['issued_licences']
    assert len(expected)==4
    for row in rows:
        if row['code']=='ADMIN':
            # The permanent software licence an offline agency asks for at pairing.
            assert row['active'] and row['licence_code'] and row['expires_on'] is None
            assert decode(row['licence_code'],'AMOUR','ADMIN')['expires_on'] is None
        else:
            key,expiry=expected[row['code']]
            assert row['licence_code']==key and row['expires_on']==expiry and row['active']
            assert decode(key,'AMOUR',row['code'])['expires_on']==expiry


def test_failed_required_audit_rolls_back_generation(owned_company,monkeypatch):
    from apps.tenancy.licence_issuance import generate_company_licence
    from django.core.exceptions import ValidationError
    from apps.plateforme.models import InstalledModule
    general,tenant,scope,owner=owned_company
    def unavailable(*args,**kwargs):raise ValidationError('Audit unavailable')
    monkeypatch.setattr('apps.tenancy.company_admin._audit',unavailable)
    with tenant_scope(TenantScope.control()),pytest.raises(ValidationError):
        generate_company_licence(general,tenant.pk,{'module':'BOOKING',
            'expires_on':(timezone.localdate()+timedelta(days=30)).isoformat()})
    with tenant_scope(scope):assert not InstalledModule.objects.filter(company=owner.company,code='BOOKING').exists()


def test_expiration_still_locks_business_but_general_can_retrieve_lost_code(owned_company,monkeypatch):
    from apps.tenancy.licence_issuance import generate_company_licence,saved_company_licences
    from apps.plateforme.services.entitlements import valid_business_licence
    general,tenant,scope,owner=owned_company
    expiry=timezone.localdate()+timedelta(days=1)
    with tenant_scope(TenantScope.control()):
        key=generate_company_licence(general,tenant.pk,{'module':'BOOKING','expires_on':expiry.isoformat()})
    monkeypatch.setattr(timezone,'localdate',lambda:expiry+timedelta(days=1))
    with tenant_scope(scope):assert not valid_business_licence(owner.company)
    with tenant_scope(TenantScope.control()):
        row=next(row for row in saved_company_licences(general,tenant.pk)['issued_licences'] if row['code']=='BOOKING')
    assert row['licence_code']==key and row['expired'] and not row['active']


def test_generation_and_existing_code_forms_have_distinct_field_ids(owned_company):
    from html.parser import HTMLParser
    from apps.tenancy.company_admin import manage
    general,tenant,_,_=owned_company
    class Fields(HTMLParser):
        def __init__(self):super().__init__();self.ids=[]
        def handle_starttag(self,tag,attrs):
            attributes=dict(attrs)
            if 'id' in attributes:self.ids.append(attributes['id'])
    with tenant_scope(TenantScope.control()),override_settings(ROOT_URLCONF="apps.tenancy.control_urls"):
        response=manage(request_for(general),tenant.pk)
    fields=Fields();fields.feed(response.content.decode())
    assert len(fields.ids)==len(set(fields.ids)), 'Field labels must point to a unique control'


def test_general_switches_company_two_step_verification_off_by_default(owned_company):
    from apps.tenancy.company_admin import manage
    from apps.core.models import CompanySettings
    from apps.iam.mfa import requires_mfa
    general,tenant,scope,owner=owned_company
    with tenant_scope(scope),override_settings(REQUIRE_PRIVILEGED_MFA=True):
        assert not CompanySettings.objects.get(company=owner.company).require_mfa
        assert not requires_mfa(owner)
    with tenant_scope(TenantScope.control()),override_settings(ROOT_URLCONF="apps.tenancy.control_urls"):
        assert "Rendre obligatoire".encode() in manage(request_for(general),tenant.pk).content
        assert manage(request_for(general,"post",{"action":"mfa","required":"1"}),tenant.pk).status_code==302
    with tenant_scope(scope),override_settings(REQUIRE_PRIVILEGED_MFA=True):
        assert CompanySettings.objects.get(company=owner.company).require_mfa
        assert requires_mfa(owner)
    with tenant_scope(TenantScope.control()),override_settings(ROOT_URLCONF="apps.tenancy.control_urls"):
        assert manage(request_for(general,"post",{"action":"mfa","required":"0"}),tenant.pk).status_code==302
    with tenant_scope(scope):
        assert not CompanySettings.objects.get(company=owner.company).require_mfa
