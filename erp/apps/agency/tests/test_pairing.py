"""Pairing proof is company/branch/schema bound and grants one scoped writer."""
import uuid
from datetime import timedelta
from apps.plateforme.services.licences import issue as issue_test_licence
import pytest
from django.core.exceptions import PermissionDenied,ValidationError
from django.test import override_settings
from django.utils import timezone
from apps.core.models import Branch
from apps.iam.models import User
from apps.sync.models import SyncPeer
from apps.sync.schema import schema_fingerprint
from apps.tenancy.tests.test_owner_support import owned_company,colleague
from apps.tenancy.context import TenantScope,tenant_scope

pytestmark=pytest.mark.django_db(databases="__all__",transaction=True)
URL="https://erp.example.test/amour-mezam/"


@pytest.fixture
def agency(owned_company):
    owner=owned_company[3]
    branch=Branch.objects.create(company=owner.company,code="DLA",name="Douala agency",city="Douala")
    return owner.company,branch,owner


def identity(**changes):
    return dict(node_id=str(uuid.uuid4()),label="Douala server",version="3.0.0",schema=schema_fingerprint(),**changes)


def offer(agency,**options):
    from apps.agency.pairing import issue_pairing
    return issue_pairing(*agency,company_url=URL,**options)


def test_pairing_redeems_once_for_one_company_branch_and_scoped_peer(agency):
    from apps.agency.pairing import redeem_pairing
    from apps.agency.models import PairingCode,AgencyInstallation
    proof=offer(agency)
    enrollment=redeem_pairing(URL,proof.code,identity(), software_key=issue_test_licence(agency[0].code,"ADMIN"))
    installation=enrollment.installation
    peer=installation.peer
    assert peer.company_id==agency[0].pk and peer.branch_id==agency[1].pk
    assert peer.node_id==str(installation.pk) and peer.token_digest!=enrollment.credential
    assert len(enrollment.credential)>=48
    assert not hasattr(installation,"password")
    assert PairingCode.objects.get().consumed_at is not None
    assert not any(enrollment.credential in str(v) or proof.code in str(v) for v in PairingCode.objects.values().get().values())
    assert enrollment.credential not in repr(enrollment) and proof.code not in repr(proof)
    with pytest.raises((PermissionDenied,ValidationError)):
        redeem_pairing(URL,proof.code,identity(), software_key=issue_test_licence(agency[0].code,"ADMIN"))
    assert AgencyInstallation.objects.count()==SyncPeer.objects.count()==1


def test_cashier_cannot_issue_pairing_or_register_a_replica(agency):
    from apps.agency.pairing import issue_pairing
    company,branch,owner=agency
    cashier=colleague(owner,"cashier")
    with pytest.raises(PermissionDenied):
        issue_pairing(company,branch,cashier,company_url=URL)
    assert not SyncPeer.objects.exists()


@pytest.mark.parametrize("case",["wrong-code","expired","foreign-url","foreign-branch","foreign-company","schema"])
def test_invalid_pairing_inputs_do_not_consume_authority(agency,case):
    from apps.agency.pairing import redeem_pairing
    from apps.agency.models import PairingCode
    proof=offer(agency)
    code=proof.code;url=URL;node=identity()
    if case=="wrong-code":code="A"*32
    if case=="expired":PairingCode.objects.filter(pk=proof.record.pk).update(expires_at=timezone.now()-timedelta(seconds=1))
    if case=="foreign-url":url="https://erp.example.test/moghamo/"
    if case=="foreign-branch":node["branch_id"]=str(uuid.uuid4())
    if case=="foreign-company":node["company_id"]=str(uuid.uuid4())
    if case=="schema":node["schema"]="incompatible"
    with pytest.raises((PermissionDenied,ValidationError)):
        redeem_pairing(url,code,node, software_key=issue_test_licence(agency[0].code,"ADMIN"))
    assert not SyncPeer.objects.exists()
    assert PairingCode.objects.get().consumed_at is None


def test_new_pairing_code_supersedes_unused_code_and_cannot_add_second_writer(agency):
    from apps.agency.pairing import redeem_pairing
    first=offer(agency);second=offer(agency)
    with pytest.raises((PermissionDenied,ValidationError)):
        redeem_pairing(URL,first.code,identity(), software_key=issue_test_licence(agency[0].code,"ADMIN"))
    redeem_pairing(URL,second.code,identity(), software_key=issue_test_licence(agency[0].code,"ADMIN"))
    with pytest.raises((PermissionDenied,ValidationError)):
        offer(agency)
    assert SyncPeer.objects.count()==1


def test_foreign_database_scope_cannot_redeem_a_company_proof(agency):
    from apps.agency.pairing import redeem_pairing
    proof=offer(agency)
    with tenant_scope(TenantScope(uuid.uuid4(),"moghamo","tenant_b")),pytest.raises((PermissionDenied,ValidationError)):
        redeem_pairing(URL,proof.code,identity(), software_key=issue_test_licence(agency[0].code,"ADMIN"))
    assert not SyncPeer.objects.exists()


def test_rotation_retains_installation_and_revokes_old_credential_then_device_revoke(agency):
    from apps.agency.pairing import redeem_pairing,issue_rotation,revoke_installation
    original=redeem_pairing(URL,offer(agency).code,identity(), software_key=issue_test_licence(agency[0].code,"ADMIN"))
    previous=original.installation.peer.token_digest
    proof=issue_rotation(original.installation,agency[2])
    node=identity();node["node_id"]=str(original.installation.pk)
    rotated=redeem_pairing(URL,proof.code,node, software_key=issue_test_licence(agency[0].code,"ADMIN"))
    assert rotated.installation.pk==original.installation.pk
    assert rotated.installation.peer.token_digest!=previous
    assert SyncPeer.objects.count()==1
    revoke_installation(rotated.installation,agency[2],reason="Server replacement approved")
    rotated.installation.peer.refresh_from_db()
    assert rotated.installation.peer.revoked_at is not None
    assert offer(agency).code


def test_former_owner_cannot_leave_an_unconsumed_pairing_approval(agency):
    from apps.agency.pairing import redeem_pairing
    from apps.tenancy.ownership import transfer_ownership
    from apps.agency.models import PairingCode
    proof=offer(agency)
    replacement=colleague(agency[2],"replacement")
    transfer_ownership(agency[2],replacement,reason="Approved owner replacement")
    with pytest.raises(PermissionDenied):
        redeem_pairing(URL,proof.code,identity(), software_key=issue_test_licence(agency[0].code,"ADMIN"))
    assert not SyncPeer.objects.exists() and PairingCode.objects.get().consumed_at is None


def test_explicit_installation_grant_is_limited_to_assigned_branches(agency):
    from apps.agency.pairing import issue_pairing
    from apps.plateforme.services.catalogue import sync_catalog
    from apps.plateforme.manifests import get
    from apps.iam.models import Profile,FunctionCatalog,PrivilegeCatalog,ProfileModule,ProfileFunction,ProfilePrivilege
    sync_catalog(get("ADMIN"))
    from apps.plateforme.models import InstalledModule
    InstalledModule.objects.get_or_create(company=agency[0],code="ADMIN",defaults={"name":"Administration","semver":"2.0.5","is_system":True,"manifest":get("ADMIN")})
    manager=colleague(agency[2],"installation.manager")
    profile=Profile.objects.create(company=agency[0],name="Local installation manager")
    manager.profiles.add(profile)
    function=FunctionCatalog.objects.get(module_code="ADMIN",code="installations")
    privilege=PrivilegeCatalog.objects.get(function=function,code="provision")
    ProfileModule.objects.create(profile=profile,module_code="ADMIN")
    ProfileFunction.objects.create(profile=profile,function=function)
    ProfilePrivilege.objects.create(profile=profile,privilege=privilege)
    with pytest.raises(PermissionDenied):issue_pairing(agency[0],agency[1],manager,company_url=URL)
    manager.branches.add(agency[1])
    assert issue_pairing(agency[0],agency[1],manager,company_url=URL).code


def test_pairing_read_scope_includes_profile_revocation_links(agency):
    from apps.agency.pairing import redeem_pairing
    from apps.iam.models import Profile
    from apps.sync.capture import m2m_object_id
    from apps.sync.security import readable_entry
    staff=colleague(agency[2],"assigned.cashier")
    staff.branches.add(agency[1])
    profile=Profile.objects.create(company=agency[0],name="Cashier")
    staff.profiles.add(profile)
    peer=redeem_pairing(URL,offer(agency).code,identity(), software_key=issue_test_licence(agency[0].code,"ADMIN")).installation.peer
    assert "iam.user_profiles" in peer.read_entities
    staff.profiles.remove(profile)
    payload={"user_id":str(staff.pk),"profile_id":str(profile.pk)}
    assert readable_entry(peer,{"entity":"iam.user_profiles","op":"delete","payload":payload,
        "object_id":m2m_object_id("iam.user_profiles",payload),"version":timezone.now().isoformat()})
