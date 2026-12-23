"""Initial company ownership activation is tenant-bound and one-use locally."""
import uuid

import pytest
from django.core.exceptions import ValidationError
from django.test import override_settings
from django.utils import timezone

from apps.core.models import Company, CompanySettings
from apps.iam.models import User
from apps.tenancy.context import TenantScope, tenant_scope
from apps.tenancy.models import Tenant

pytestmark = pytest.mark.django_db(databases="__all__", transaction=True)
PASSWORD = "Test-Only-Owner@2026"


def ready_company():
    from apps.core.models import CompanyOwnership
    from apps.plateforme.models import PlatformOperatorGrant
    from apps.tenancy.models import PlatformAuthority
    from apps.tenancy.countries import apply_country
    with tenant_scope(TenantScope.control()):
        control = Company.objects.create(code="CONTROL")
        CompanySettings.objects.create(company=control, name="Platform", legal_name="Platform")
        general = User(company=control, username="general", work_email="general@example.test", last_name="General", is_superuser=True)
        general.set_password(PASSWORD)
        general.save()
        PlatformOperatorGrant.bind_credentials(general)
        PlatformAuthority.objects.create(user_id=general.pk)
        tenant = Tenant.objects.create(slug="amour-mezam", name="Amour Mezam", database_alias="tenant_a",
                                       company_code="AMOUR", company_id=uuid.uuid4(), owner_id=uuid.uuid4(), status=Tenant.Status.READY)
    scope = TenantScope(tenant.pk, tenant.slug, tenant.database_alias)
    with tenant_scope(scope):
        company = Company.objects.create(id=tenant.company_id, code="AMOUR")
        CompanySettings.objects.create(company=company, name="Amour Mezam", legal_name="Amour Mezam")
        apply_country(company, initial=True)
        owner = User(id=tenant.owner_id, company=company, username="admin", work_email="admin@amour.example.test",
                     last_name="Owner", status=User.INACTIVE, is_superuser=True)
        owner.set_unusable_password()
        owner.save()
        CompanyOwnership.objects.create(company=company, owner=owner)
    return general, tenant, scope, owner


def issue(general, tenant):
    from apps.tenancy.invitations import issue_owner_invite
    with tenant_scope(TenantScope.control()):
        return issue_owner_invite(tenant, general)


def test_owner_invitation_activates_only_local_owner_once():
    from apps.tenancy.invitations import accept_owner_invite
    from apps.tenancy.models import OwnerInvitation
    from apps.core.models import OwnerActivationReceipt
    with override_settings(SAAS_ENABLED=True):
        general, tenant, scope, owner = ready_company()
        raw = issue(general, tenant)
        assert raw not in str(list(OwnerInvitation.objects.values()))
        with tenant_scope(scope):
            assert not owner.has_usable_password() and not owner.is_active
            from apps.core.errors import BusinessError
            for rejected in ("12345678", "password", "485709632154"):
                with pytest.raises(BusinessError, match="."):
                    accept_owner_invite(raw, rejected)
                owner.refresh_from_db()
                assert not owner.is_active and not owner.has_usable_password()
            accepted = accept_owner_invite(raw, PASSWORD)
            assert accepted.pk == owner.pk and accepted.is_active
            owner.refresh_from_db()
            assert owner.check_password(PASSWORD)
            assert OwnerActivationReceipt.objects.count() == 1
            with pytest.raises(ValidationError):
                accept_owner_invite(raw, "Different-Password@2026")
            owner.refresh_from_db()
            assert owner.check_password(PASSWORD)
            assert owner.is_platform_operator is False


def test_expired_or_wrong_company_invitation_never_changes_password():
    from apps.tenancy.invitations import accept_owner_invite
    from apps.tenancy.models import OwnerInvitation
    with override_settings(SAAS_ENABLED=True):
        general, tenant, scope, owner = ready_company()
        raw = issue(general, tenant)
        other = TenantScope(uuid.uuid4(), "moghamo", "tenant_b")
        with tenant_scope(other), pytest.raises(ValidationError):
            accept_owner_invite(raw, PASSWORD)
        OwnerInvitation.objects.update(expires_at=timezone.now())
        with tenant_scope(scope), pytest.raises(ValidationError):
            accept_owner_invite(raw, PASSWORD)
        with tenant_scope(scope):
            owner.refresh_from_db()
            assert not owner.has_usable_password() and not owner.is_active


def test_reissuing_invitation_revokes_previous_proof():
    from apps.tenancy.invitations import accept_owner_invite
    with override_settings(SAAS_ENABLED=True):
        general, tenant, scope, owner = ready_company()
        previous = issue(general, tenant)
        current = issue(general, tenant)
        with tenant_scope(scope):
            with pytest.raises(ValidationError):
                accept_owner_invite(previous, PASSWORD)
            assert accept_owner_invite(current, PASSWORD).pk == owner.pk


def test_local_activation_receipt_blocks_replay_if_central_acknowledgement_was_lost():
    from apps.tenancy.invitations import accept_owner_invite
    from apps.tenancy.models import OwnerInvitation
    with override_settings(SAAS_ENABLED=True):
        general, tenant, scope, owner = ready_company()
        raw = issue(general, tenant)
        with tenant_scope(scope):
            accept_owner_invite(raw, PASSWORD)
        # Recreate the last durable central state after a failed acknowledgement.
        OwnerInvitation.objects.update(status="CLAIMED", used_at=None)
        with tenant_scope(scope), pytest.raises(ValidationError):
            accept_owner_invite(raw, "Attacker-Cannot-Reset@2026")
        with tenant_scope(scope):
            owner.refresh_from_db()
            assert owner.check_password(PASSWORD)



def test_owner_handover_page_accepts_proof_in_post_body_and_redirects_to_company_login():
    from django.test import Client
    with override_settings(SAAS_ENABLED=True):
        general, tenant, scope, owner = ready_company()
        raw = issue(general, tenant)
        client = Client(enforce_csrf_checks=True)
        response = client.get("/amour-mezam/activer/")
        assert response.status_code == 200
        assert raw.encode() not in response.content
        # no-referrer makes browser form POST Origin null and Django rejects it.
        assert response["Referrer-Policy"] == "same-origin"
        csrf = next(c.value for c in response.cookies.values() if c.key.startswith("csrftoken_"))
        response = client.post("/amour-mezam/activer/", {
            "activation_token": raw, "password": PASSWORD, "confirm": PASSWORD, "csrfmiddlewaretoken": csrf,
        }, HTTP_ORIGIN="http://testserver")
        assert response.status_code == 302
        assert response["Location"] == "/amour-mezam/connexion/"
        assert "no-store" in response["Cache-Control"]
        with tenant_scope(scope):
            owner.refresh_from_db()
            assert owner.check_password(PASSWORD)



def test_password_confirmation_is_not_written_to_activation_audit():
    from django.test import Client
    from apps.audit.models import AuditEvent
    with override_settings(SAAS_ENABLED=True):
        general, tenant, scope, owner = ready_company()
        raw = issue(general, tenant)
        response = Client().post("/amour-mezam/activer/", {
            "activation_token": raw, "password": PASSWORD, "confirm": PASSWORD,
        })
        assert response.status_code == 302
        with tenant_scope(scope):
            event = AuditEvent.objects.get(function="activate")
            assert event.params["confirm"] == "***"
            assert PASSWORD not in str(event.params)
