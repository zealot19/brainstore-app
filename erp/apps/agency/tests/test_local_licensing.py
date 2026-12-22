import base64
import json
import os
import uuid
from types import SimpleNamespace
from datetime import timedelta
import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from django.test import RequestFactory,override_settings
from django.http import HttpResponse
from django.utils import timezone


def signed_fixture(root,**changes):
    # Device verification integration fixture; no vendor issuer material.
    company,branch,node=uuid.uuid4(),uuid.uuid4(),uuid.uuid4()
    payload={'version':1,'company_id':str(company),'branch_id':str(branch),'installation_id':str(node),
             'issued_at':int(timezone.now().timestamp())-10,'expires_at':int((timezone.now()+timedelta(hours=1)).timestamp()),
             'modules':{'BOOKING':{'expires_on':None,'max_users':20,'max_branches':3}}}
    payload.update(changes)
    key=Ed25519PrivateKey.generate()
    pin=base64.b64encode(key.public_key().public_bytes(serialization.Encoding.Raw,serialization.PublicFormat.Raw)).decode()
    encoded=json.dumps(payload,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode('ascii')
    document={'payload':payload,'signature':base64.b64encode(key.sign(encoded)).decode(),'public_key':pin}
    root.chmod(0o700)
    for name,value in [('pinned-public-key.txt',pin),('licence-grant.json',json.dumps(document))]:
        p=root/name;p.write_text(value);p.chmod(0o600)
    settings={'AGENCY_MODE':True,'AGENCY_DATA_DIR':root,'AGENCY_INSTANCE':{'state':'READY'},
              'AGENCY_COMPANY_ID':str(company),'NODE_AGENCY_ID':str(branch),'AGENCY_INSTALLATION_ID':str(node),'SAAS_ENABLED':False}
    return settings,document


@pytest.mark.parametrize('fault',['missing','tampered','expired','identity','pin','permissions'])
def test_bad_local_grant_locks_business_but_authentication_remains_available(tmp_path,fault):
    from apps.plateforme.middleware import BusinessLicenceMiddleware
    config,document=signed_fixture(tmp_path)
    if fault=='missing':(tmp_path/'licence-grant.json').unlink()
    if fault=='tampered':
        document['payload']['modules']['HRPAYROLL']={};(tmp_path/'licence-grant.json').write_text(json.dumps(document))
    if fault=='expired':config,document=signed_fixture(tmp_path,expires_at=int(timezone.now().timestamp())-1)
    if fault=='identity':config['AGENCY_COMPANY_ID']=str(uuid.uuid4())
    if fault=='pin':(tmp_path/'pinned-public-key.txt').write_text('not the pinned key')
    if fault=='permissions':
        if os.name=='nt':pytest.skip('Native Windows ACL validation is installer-owned')
        (tmp_path/'licence-grant.json').chmod(0o666)
    request=RequestFactory().get('/billetterie/');request.user=SimpleNamespace(is_authenticated=True)
    request.company=SimpleNamespace(pk=uuid.UUID(config['AGENCY_COMPANY_ID']))
    middleware=BusinessLicenceMiddleware(lambda request:HttpResponse('allowed'))
    with override_settings(**config):
        assert middleware(request).status_code==423
        request.path_info='/connexion/'
        assert middleware(request).status_code==200


def test_valid_local_pin_allows_business_without_vendor_secret(tmp_path):
    from apps.plateforme.middleware import BusinessLicenceMiddleware
    from apps.agency.licensing import agency_grant
    config,_=signed_fixture(tmp_path)
    request=RequestFactory().get('/billetterie/');request.user=SimpleNamespace(is_authenticated=True)
    request.company=SimpleNamespace(pk=uuid.UUID(config['AGENCY_COMPANY_ID']))
    with override_settings(**config,LICENCE_SECRET='unused-local-placeholder'):
        assert set(agency_grant()['modules'])=={'BOOKING'}
        assert BusinessLicenceMiddleware(lambda request:HttpResponse('allowed'))(request).status_code==200


@pytest.mark.django_db
def test_local_module_status_never_grants_unsigned_installed_flags(tmp_path):
    from apps.core.models import Company
    from apps.plateforme.models import InstalledModule
    from apps.iam.services.privileges import _module_status
    from apps.tenancy.context import TenantScope,tenant_scope
    company=Company.objects.create(code='LOCAL')
    for code in ('ADMIN','BOOKING','HRPAYROLL'):
        InstalledModule.objects.create(company=company,code=code,name=code,semver='1',is_system=code=='ADMIN')
    config,_=signed_fixture(tmp_path,company_id=str(company.pk))
    config['AGENCY_COMPANY_ID']=str(company.pk)
    with override_settings(**config),tenant_scope(TenantScope.agency()):
        statuses=_module_status(company.pk)
        assert statuses['ADMIN']=='ACTIVE'
        assert statuses['BOOKING']=='ACTIVE'
        assert statuses['HRPAYROLL']=='UNINSTALLED'
        (tmp_path/'licence-grant.json').unlink()
        assert _module_status(company.pk)['BOOKING']=='UNINSTALLED'


def test_unpaired_without_company_exposes_only_setup(tmp_path):
    from apps.plateforme.middleware import BusinessLicenceMiddleware
    request=RequestFactory().get('/setup/');request.company=None
    middleware=BusinessLicenceMiddleware(lambda request:HttpResponse('setup allowed'))
    with override_settings(AGENCY_MODE=True,AGENCY_INSTANCE={'state':'UNPAIRED'}):
        assert middleware(request).status_code==200
        request.path_info='/billetterie/'
        assert middleware(request).status_code==423


@pytest.mark.django_db
def test_agency_privilege_cache_cannot_outlive_deleted_grant(tmp_path,seeded):
    from apps.iam.models import User
    from apps.iam.services.privileges import effective
    from apps.tenancy.context import TenantScope,tenant_scope
    user=User.objects.get(company=seeded,username='admin')
    config,_=signed_fixture(tmp_path,company_id=str(seeded.pk))
    config['AGENCY_COMPANY_ID']=str(seeded.pk)
    with override_settings(**config),tenant_scope(TenantScope.agency()):
        assert any(code.startswith('BOOKING.') for code in effective(user))
        (tmp_path/'licence-grant.json').unlink()
        assert not any(code.startswith('BOOKING.') for code in effective(user))



def test_valid_agency_booking_grant_does_not_unlock_accounting_url(tmp_path):
    from apps.plateforme.middleware import BusinessLicenceMiddleware
    config,_=signed_fixture(tmp_path)
    request=RequestFactory().get('/comptabilite/')
    request.company=SimpleNamespace(pk=uuid.UUID(config['AGENCY_COMPANY_ID']))
    gate=BusinessLicenceMiddleware(lambda request:HttpResponse('allowed'))
    with override_settings(**config):
        assert gate(request).status_code==403
        request.path_info='/transport/billetterie/client/'
        assert gate(request).status_code==200


@pytest.mark.parametrize('path',['/comptabilite/','/comptabilite','/comptabilite/ecritures/'])
def test_even_licensed_agency_cannot_show_incomplete_accounting_ledger(tmp_path,path):
    from apps.plateforme.middleware import BusinessLicenceMiddleware
    config,_=signed_fixture(tmp_path,modules={'ACCOUNTING':{'expires_on':None,'max_users':20,'max_branches':3}})
    request=RequestFactory().get(path)
    request.company=SimpleNamespace(pk=uuid.UUID(config['AGENCY_COMPANY_ID']))
    with override_settings(**config):
        response=BusinessLicenceMiddleware(lambda request:HttpResponse('incomplete ledger'))(request)
    assert response.status_code==503
    assert response['Cache-Control']=='no-store'
    assert 'version en ligne' in response.content.decode()
    assert b'incomplete ledger' not in response.content


def test_agency_accounting_unavailable_has_machine_readable_reason(tmp_path):
    from apps.plateforme.middleware import BusinessLicenceMiddleware
    config,_=signed_fixture(tmp_path,modules={'ACCOUNTING':{'expires_on':None,'max_users':20,'max_branches':3}})
    request=RequestFactory().get('/comptabilite/',HTTP_X_REQUESTED_WITH='fetch')
    request.company=SimpleNamespace(pk=uuid.UUID(config['AGENCY_COMPANY_ID']))
    with override_settings(**config):
        response=BusinessLicenceMiddleware(lambda request:HttpResponse('incomplete ledger'))(request)
    assert response.status_code==503
    assert json.loads(response.content)['code']=='AGENCY_MODULE_UNAVAILABLE'
