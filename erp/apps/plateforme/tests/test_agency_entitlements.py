import copy
import uuid
from datetime import timedelta
import pytest
from django.core.exceptions import PermissionDenied
from django.test import override_settings
from django.utils import timezone
from apps.agency.tests.test_pairing import agency,offer,identity
from apps.tenancy.tests.test_owner_support import owned_company

pytestmark=pytest.mark.django_db(databases='__all__',transaction=True)


def enrolled(agency):
    from apps.agency.pairing import redeem_pairing
    return redeem_pairing('https://erp.example.test/amour-mezam/',offer(agency).code,identity()).installation


def install_fixture_licence(company):
    from apps.core.crypto import encrypt
    from apps.plateforme.models import InstalledModule
    from apps.plateforme.services.licences import issue
    key=issue(company.code,'BOOKING',timezone.localdate()+timedelta(days=30),max_users=20,max_branches=3)
    return InstalledModule.objects.create(company=company,code='BOOKING',name='Transport',semver='3.1.0',
                                           licence_key_enc=encrypt(key))


def test_device_grant_requires_real_license_and_active_peer(agency):
    from apps.plateforme.services.agency_entitlements import issue_agency_grant
    installation=enrolled(agency)
    with pytest.raises(PermissionDenied):
        issue_agency_grant(installation.peer)
    install_fixture_licence(agency[0])
    installation.peer.revoked_at=timezone.now();installation.peer.save()
    with pytest.raises(PermissionDenied):
        issue_agency_grant(installation.peer)


def test_pinned_library_verification_binds_identity_caps_and_offline_expiry(agency,tmp_path):
    from apps.plateforme.services.agency_entitlements import issue_agency_grant,verify_agency_grant
    installation=enrolled(agency)
    with override_settings(TENANT_KEY_ROOT=tmp_path):
        install_fixture_licence(agency[0])
        document=issue_agency_grant(installation.peer)
        assert document==issue_agency_grant(installation.peer) or document['public_key']==issue_agency_grant(installation.peer)['public_key']
    payload=verify_agency_grant(document,agency[0].pk,agency[1].pk,installation.pk,document['public_key'])
    assert payload['modules']['BOOKING']['max_users']==20
    assert payload['modules']['BOOKING']['max_branches']==3
    assert 0<payload['expires_at']-payload['issued_at']<=installation.offline_hours*3600
    for slot in ('company_id','branch_id','installation_id'):
        expected=[agency[0].pk,agency[1].pk,installation.pk]
        expected[('company_id','branch_id','installation_id').index(slot)]=uuid.uuid4()
        with pytest.raises(PermissionDenied):
            verify_agency_grant(document,*expected,document['public_key'])
    changed=copy.deepcopy(document);changed['payload']['modules']['BOOKING']['max_users']=9999
    with pytest.raises(PermissionDenied):
        verify_agency_grant(changed,agency[0].pk,agency[1].pk,installation.pk,document['public_key'])
    with pytest.raises(PermissionDenied):
        verify_agency_grant(document,agency[0].pk,agency[1].pk,installation.pk,'invalid pin')
    from unittest.mock import patch
    with patch('django.utils.timezone.now',return_value=timezone.now()+timedelta(hours=installation.offline_hours+1)):
        with pytest.raises(PermissionDenied):
            verify_agency_grant(document,agency[0].pk,agency[1].pk,installation.pk,document['public_key'])
    keys=list(tmp_path.rglob('*.pem'))
    assert len(keys)==1 and keys[0].stat().st_mode & 0o077==0
