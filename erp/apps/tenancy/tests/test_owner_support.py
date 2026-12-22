"""Company ownership cannot be duplicated or silently delegated through IAM."""
import pytest
from django.core.exceptions import PermissionDenied, ValidationError
from django.db import DatabaseError
from django.test import override_settings
from unittest.mock import patch

from apps.core.errors import BusinessError
from apps.core.models import CompanyOwnership
from apps.iam.models import User, UserSession
from apps.tenancy.context import tenant_scope
from apps.tenancy.tests.test_handover import ready_company, issue, PASSWORD

pytestmark = pytest.mark.django_db(databases="__all__", transaction=True)


@pytest.fixture
def owned_company():
    from apps.tenancy.invitations import accept_owner_invite
    with override_settings(SAAS_ENABLED=True):
        general, tenant, scope, owner = ready_company()
        proof = issue(general, tenant)
        with tenant_scope(scope):
            accept_owner_invite(proof, PASSWORD)
            owner.refresh_from_db()
            yield general, tenant, scope, owner


def colleague(owner, username="manager"):
    user = User(company=owner.company, username=username, work_email=username+"@example.test", last_name="Manager")
    user.set_password(PASSWORD)
    user.save()
    return user


def test_a_second_company_super_administrator_is_refused(owned_company):
    owner = owned_company[3]
    other = User(company=owner.company, username="second.admin", work_email="second@example.test", last_name="Other", is_superuser=True)
    with pytest.raises((BusinessError, ValidationError, PermissionDenied)):
        other.save()
    assert User.objects.filter(is_superuser=True).count() == 1


def test_a_normal_user_cannot_reset_or_edit_the_designated_owner(owned_company):
    from apps.iam.services.users import save_user
    owner = owned_company[3]
    manager = colleague(owner)
    owner.work_email = "changed@example.test"
    with pytest.raises((BusinessError, ValidationError, PermissionDenied)):
        save_user(owner, actor=manager, password="Different-Owner-Password@2026")
    owner.refresh_from_db()
    assert owner.check_password(PASSWORD)
    assert owner.work_email != "changed@example.test"


def test_ownership_transfer_is_atomic_and_ends_former_privileged_sessions(owned_company):
    from apps.tenancy.ownership import transfer_ownership
    from apps.tenancy.models import Tenant
    owner = owned_company[3]
    replacement = colleague(owner)
    session = UserSession.objects.create(user=owner, session_key_hash="test-session")
    ownership = transfer_ownership(owner, replacement, reason="New company administrator")
    assert ownership.owner_id == replacement.pk
    owner.refresh_from_db(); replacement.refresh_from_db(); session.refresh_from_db()
    assert not owner.is_superuser and replacement.is_superuser
    assert session.ended_at is not None
    assert User.objects.filter(is_superuser=True).count() == 1
    assert Tenant.objects.get(pk=owned_company[1].pk).owner_id == replacement.pk


def test_normal_user_cannot_transfer_company_ownership(owned_company):
    from apps.tenancy.ownership import transfer_ownership
    owner = owned_company[3]
    manager = colleague(owner)
    with pytest.raises(PermissionDenied):
        transfer_ownership(manager, manager, reason="Self promotion")
    assert CompanyOwnership.objects.get().owner_id == owner.pk


def test_transfer_requires_an_active_password_bearing_local_recipient(owned_company):
    from apps.tenancy.ownership import transfer_ownership
    owner = owned_company[3]
    replacement = colleague(owner)
    replacement.status = User.INACTIVE
    replacement.save()
    with pytest.raises(ValidationError):
        transfer_ownership(owner, replacement, reason="Replacement")
    replacement.status = User.ACTIVE
    replacement.save()
    replacement._state.db = "tenant_b"
    with pytest.raises((PermissionDenied, ValidationError)):
        transfer_ownership(owner, replacement, reason="Foreign instance")
    assert CompanyOwnership.objects.get().owner_id == owner.pk


def test_owner_demotion_requires_explicit_transfer(owned_company):
    owner = owned_company[3]
    owner.is_superuser = False
    with pytest.raises((BusinessError, ValidationError, PermissionDenied)):
        owner.save()
    owner.refresh_from_db()
    assert owner.is_superuser


def test_lost_directory_acknowledgement_preserves_transfer_and_reconciles(owned_company):
    from apps.tenancy.ownership import transfer_ownership, acknowledge_transfer
    from apps.core.models import OwnershipTransferReceipt
    from apps.tenancy.models import Tenant
    owner = owned_company[3]
    replacement = colleague(owner)
    with patch("apps.tenancy.ownership.acknowledge_transfer", side_effect=DatabaseError("test interruption")):
        transfer_ownership(owner, replacement, reason="Approved handover")
    assert CompanyOwnership.objects.get().owner_id == replacement.pk
    receipt = OwnershipTransferReceipt.objects.get()
    assert receipt.central_acknowledged_at is None
    assert Tenant.objects.get(pk=owned_company[1].pk).owner_id == owner.pk
    acknowledge_transfer(receipt)
    receipt.refresh_from_db()
    assert receipt.central_acknowledged_at is not None
    assert Tenant.objects.get(pk=owned_company[1].pk).owner_id == replacement.pk
    acknowledge_transfer(receipt)
    assert CompanyOwnership.objects.get().owner_id == replacement.pk


def test_owner_transfer_form_requires_password_and_logs_out_former_owner(owned_company):
    from django.test import Client
    from apps.core.models import Branch, OwnershipTransferReceipt
    from apps.tenancy.tests.licence_fixtures import license_company
    license_company(owned_company[3].company)
    owner = owned_company[3]
    branch = Branch.objects.create(company=owner.company, code="HQ", name="Head office", city="Douala")
    owner.default_branch = branch
    owner.save(update_fields=["default_branch"])
    replacement = colleague(owner)
    replacement.default_branch = branch
    replacement.save(update_fields=["default_branch"])
    client = Client()
    assert client.post("/amour-mezam/connexion/", {"username": "admin", "password": PASSWORD}).status_code == 302
    response = client.get("/amour-mezam/moi/administration/transferer/")
    assert response.status_code == 200
    assert b"Nouvel administrateur" in response.content
    data = {"replacement": str(replacement.pk), "current_password": "wrong", "reason": "Planned company handover"}
    assert client.post("/amour-mezam/moi/administration/transferer/", data).status_code == 200
    assert not OwnershipTransferReceipt.objects.exists()
    data["current_password"] = PASSWORD
    response = client.post("/amour-mezam/moi/administration/transferer/", data)
    assert response.status_code == 302
    assert response["Location"] == "/amour-mezam/connexion/"
    assert CompanyOwnership.objects.get().owner_id == replacement.pk
    assert client.get("/amour-mezam/moi/administration/transferer/").status_code == 302


def test_failed_transfer_audit_rolls_back_owner_roles_and_sessions(owned_company):
    from apps.tenancy.ownership import transfer_ownership
    from apps.core.models import OwnershipTransferReceipt
    owner = owned_company[3]
    replacement = colleague(owner)
    session = UserSession.objects.create(user=owner, session_key_hash="before-failed-handover")
    with patch("apps.audit.services.emit", return_value=None), pytest.raises(BusinessError):
        transfer_ownership(owner, replacement, reason="Must be audited")
    owner.refresh_from_db(); replacement.refresh_from_db(); session.refresh_from_db()
    assert CompanyOwnership.objects.get().owner_id == owner.pk
    assert owner.is_superuser and not replacement.is_superuser
    assert session.ended_at is None
    assert not OwnershipTransferReceipt.objects.exists()


def test_delayed_old_transfer_ack_cannot_restore_a_previous_owner(owned_company):
    from apps.tenancy.ownership import transfer_ownership, acknowledge_transfer
    from apps.core.models import OwnershipTransferReceipt
    from apps.tenancy.models import Tenant
    owner = owned_company[3]
    second = colleague(owner, "second")
    third = colleague(owner, "third")
    with patch("apps.tenancy.ownership.acknowledge_transfer", side_effect=DatabaseError("test interruption")):
        transfer_ownership(owner, second, reason="First handover")
    old_receipt = OwnershipTransferReceipt.objects.get()
    second.refresh_from_db()
    transfer_ownership(second, third, reason="Second handover")
    acknowledge_transfer(old_receipt)
    assert CompanyOwnership.objects.get().owner_id == third.pk
    assert Tenant.objects.get(pk=owned_company[1].pk).owner_id == third.pk


def test_platform_company_page_shows_the_current_owner_after_transfer(owned_company):
    import uuid
    from django.test import Client
    from apps.tenancy.models import ProvisioningJob
    from apps.tenancy.ownership import transfer_ownership
    general, tenant, scope, owner = owned_company
    job = ProvisioningJob.objects.create(tenant=tenant, request_key=uuid.uuid4(), actor_id=general.pk,
        payload={"admin_username": "admin", "admin_email": owner.work_email, "admin_last_name": owner.last_name},
        status="READY", phase="READY")
    replacement = colleague(owner, "new.manager")
    transfer_ownership(owner, replacement, reason="Show current administrator")
    client = Client()
    assert client.post("/platform/connexion/", {"username": "general", "password": PASSWORD}).status_code == 302
    response = client.get(f"/platform/companies/jobs/{job.pk}/")
    assert response.status_code == 200
    assert b"new.manager@example.test" in response.content
