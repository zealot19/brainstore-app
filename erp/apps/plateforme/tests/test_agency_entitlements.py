import copy
import uuid
from datetime import timedelta
from apps.plateforme.services.licences import issue as issue_test_licence
import pytest
from django.core.exceptions import PermissionDenied
from django.test import override_settings
from django.utils import timezone
from apps.agency.tests.test_pairing import agency,offer,identity
from apps.tenancy.tests.test_owner_support import owned_company

pytestmark=pytest.mark.django_db(databases='__all__',transaction=True)


def enrolled(agency):
    from apps.agency.pairing import redeem_pairing
    installation=redeem_pairing('https://erp.example.test/amour-mezam/',offer(agency).code,identity(), software_key=issue_test_licence(agency[0].code,"ADMIN")).installation
    # These cases cover company grants for installations predating branch licensing.
    installation.branch_licensing=False
    installation.save(update_fields=["branch_licensing"])
    return installation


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


def test_concurrent_first_delegations_publish_one_complete_key(owned_company,tmp_path,monkeypatch):
    from concurrent.futures import ThreadPoolExecutor
    from threading import Event,Lock
    from apps.plateforme.services import agency_entitlements as service
    from apps.tenancy.context import tenant_scope
    from cryptography.hazmat.primitives import serialization
    original=service.Ed25519PrivateKey.generate
    pending=Event();release=Event();guard=Lock();calls=[]
    class DelayedKey:
        def __init__(self):self.key=original()
        def private_bytes(self,*args,**kwargs):
            pending.set()
            if not release.wait(5):raise AssertionError("Concurrent key test timed out")
            return self.key.private_bytes(*args,**kwargs)
    def generate():
        with guard:
            first=not calls;calls.append(True)
        return DelayedKey() if first else original()
    monkeypatch.setattr(service.Ed25519PrivateKey,"generate",staticmethod(generate))
    def signer():
        with tenant_scope(owned_company[2]):return service._signer()
    with override_settings(TENANT_KEY_ROOT=tmp_path),ThreadPoolExecutor(max_workers=2) as pool:
        first=pool.submit(signer)
        try:
            assert pending.wait(3)
            second=pool.submit(signer).result(timeout=3)
        finally:release.set()
        first=first.result(timeout=3)
    def public(key):return key.public_key().public_bytes(serialization.Encoding.Raw,serialization.PublicFormat.Raw)
    assert public(first)==public(second)
    assert len(list(tmp_path.iterdir()))==1
