"""Explicit assistance is scoped, temporary and attributed to the real operator."""
from datetime import timedelta
import uuid

import pytest
from django.core.exceptions import PermissionDenied, ValidationError
from django.utils import timezone

from apps.core.models import CompanyOwnership
from apps.core.errors import BusinessError
from apps.iam.models import User
from apps.tenancy.context import TenantScope, tenant_scope
from apps.tenancy.tests.test_owner_support import owned_company, colleague

pytestmark = pytest.mark.django_db(databases="__all__", transaction=True)


def issue_support(owned_company):
    from apps.tenancy.support import open_support_session
    general, tenant, scope, owner = owned_company
    with tenant_scope(TenantScope.control()):
        return open_support_session(general, tenant, "Investigate company configuration", expires_minutes=30)


def test_only_general_admin_can_issue_support_and_reason_is_required(owned_company):
    from apps.tenancy.support import open_support_session
    general, tenant, scope, owner = owned_company
    with pytest.raises(PermissionDenied):
        open_support_session(owner, tenant, "Self promotion")
    with tenant_scope(TenantScope.control()), pytest.raises(ValidationError):
        open_support_session(general, tenant, " ")
    with tenant_scope(TenantScope.control()), pytest.raises(ValidationError):
        open_support_session(general, tenant, "Unbounded support", expires_minutes=1440)


def test_support_proof_is_one_use_and_creates_no_second_owner(owned_company):
    from apps.tenancy.support import claim_support_session, valid_support_access
    from apps.tenancy.models import SupportSession
    raw = issue_support(owned_company)
    assert raw not in str(list(SupportSession.objects.values()))
    access = claim_support_session(raw)
    assert access.actor_id == owned_company[0].pk
    assert access.user_id != owned_company[3].pk
    assert not access.user.is_superuser and not access.user.has_usable_password()
    assert valid_support_access(access)
    assert CompanyOwnership.objects.get().owner_id == owned_company[3].pk
    assert User.objects.filter(is_superuser=True).count() == 1
    with pytest.raises(ValidationError):
        claim_support_session(raw)


def test_foreign_company_or_expired_proof_is_refused(owned_company):
    from apps.tenancy.support import claim_support_session
    from apps.tenancy.models import SupportSession
    raw = issue_support(owned_company)
    with tenant_scope(TenantScope(uuid.uuid4(), "moghamo", "tenant_b")), pytest.raises(ValidationError):
        claim_support_session(raw)
    SupportSession.objects.update(expires_at=timezone.now()-timedelta(seconds=1))
    with pytest.raises(ValidationError):
        claim_support_session(raw)
    assert User.objects.count() == 1


def test_revocation_or_general_authority_loss_invalidates_support(owned_company):
    from apps.tenancy.support import claim_support_session, valid_support_access, revoke_support_session
    from apps.plateforme.models import PlatformOperatorGrant
    access = claim_support_session(issue_support(owned_company))
    with tenant_scope(TenantScope.control()):
        revoke_support_session(owned_company[0], access.central_session_id)
    assert not valid_support_access(access)
    access = claim_support_session(issue_support(owned_company))
    with tenant_scope(TenantScope.control()):
        PlatformOperatorGrant.objects.filter(user=owned_company[0]).delete()
    assert not valid_support_access(access)


def test_support_actions_always_audit_real_operator_and_context_resets(owned_company):
    from apps.tenancy.support import claim_support_session, support_scope, current_support
    from apps.audit.services import emit
    access = claim_support_session(issue_support(owned_company))
    assert current_support() is None
    with support_scope(access):
        event = emit("BUSINESS", "articles", "read", user=owned_company[3], company=access.user.company)
        assert event is not None
        assert event.user_id == access.user_id
        assert event.params["support"]["actor_id"] == str(owned_company[0].pk)
        assert event.params["support"]["session_id"] == str(access.central_session_id)
    assert current_support() is None


def test_support_account_cannot_be_repurposed_or_use_normal_authentication(owned_company):
    from apps.tenancy.support import claim_support_session
    from apps.iam.backends import UsernameOrEmailBackend
    from apps.iam.services.users import save_user
    access = claim_support_session(issue_support(owned_company))
    assert UsernameOrEmailBackend().get_user(access.user_id) is None
    with pytest.raises((PermissionDenied, ValidationError, BusinessError)):
        save_user(access.user, actor=owned_company[3], password="Cannot-Persist-Support@2026")
    access.user.refresh_from_db()
    assert not access.user.has_usable_password()
    from apps.iam.services import passwords
    with pytest.raises(PermissionDenied):
        passwords.make_token(access.user)


def test_opening_support_requires_general_mfa_when_privileged_mfa_is_enabled(owned_company):
    from django.test import override_settings
    from apps.core.models import CompanySettings
    from apps.tenancy.support import open_support_session
    with tenant_scope(TenantScope.control()), override_settings(REQUIRE_PRIVILEGED_MFA=True), pytest.raises(PermissionDenied):
        CompanySettings.objects.filter(company_id=owned_company[0].company_id).update(require_mfa=True)
        open_support_session(owned_company[0], owned_company[1], "Requires source MFA")


def test_platform_mfa_is_off_by_default_and_switched_by_the_general_administrator(owned_company):
    from django.test import override_settings
    from apps.core.models import CompanySettings
    from apps.iam.mfa import requires_mfa
    from apps.tenancy.control_views import platform_mfa
    from apps.tenancy.support import open_support_session
    from apps.tenancy.tests.test_licence_issuance import request_for
    general = owned_company[0]
    with tenant_scope(TenantScope.control()), override_settings(REQUIRE_PRIVILEGED_MFA=True):
        assert not requires_mfa(general)
        assert open_support_session(general, owned_company[1], "No MFA required by default")
    with tenant_scope(TenantScope.control()), override_settings(ROOT_URLCONF="apps.tenancy.control_urls"):
        assert platform_mfa(request_for(general, "post", {"required": "1"})).status_code == 302
    with tenant_scope(TenantScope.control()), override_settings(REQUIRE_PRIVILEGED_MFA=True):
        assert CompanySettings.objects.get(company_id=general.company_id).require_mfa
        assert requires_mfa(general)


def test_support_browser_entry_is_explicit_scoped_and_revocable(owned_company):
    import re
    from html import unescape
    from django.test import Client
    from apps.core.models import Branch
    from apps.plateforme import manifests
    from apps.plateforme.models import InstalledModule
    from apps.plateforme.services.catalogue import sync_catalog
    from apps.tenancy.models import SupportSession
    from apps.tenancy.tests.test_handover import PASSWORD
    from apps.tenancy.tests.licence_fixtures import license_company
    license_company(owned_company[3].company)
    general, tenant, scope, owner = owned_company
    Branch.objects.create(company=owner.company, code="HQ", name="Head office", city="Douala")
    manifest = manifests.get("ADMIN")
    sync_catalog(manifest)
    InstalledModule.objects.create(company=owner.company, code="ADMIN", name=manifest["name"], semver=manifest["version"], manifest=manifest, is_system=True)
    platform = Client()
    assert platform.post("/platform/connexion/", {"username": "general", "password": PASSWORD}).status_code == 302
    url = f"/platform/companies/{tenant.pk}/support/"
    assert platform.get(url).status_code == 200
    response = platform.post(url, {"reason": "Help with company settings", "expires_minutes": 30})
    assert response.status_code == 200
    assert "no-store" in response["Cache-Control"]
    assert response["Referrer-Policy"] == "same-origin"
    match = re.search(r'id="support-link"[^>]*>([^<]+)</textarea>', response.content.decode())
    assert match is not None
    link = unescape(match.group(1))
    assert "/amour-mezam/assistance/entrer/#" in link
    raw = link.split("#", 1)[1]
    company = Client(enforce_csrf_checks=True)
    response = company.get("/amour-mezam/assistance/entrer/")
    assert response.status_code == 200
    assert response["Referrer-Policy"] == "same-origin"
    assert b"Commencer l'assistance" in response.content
    csrf = next(c.value for c in response.cookies.values() if c.key.startswith("csrftoken_"))
    response = company.post("/amour-mezam/assistance/entrer/", {"support_token": raw, "csrfmiddlewaretoken": csrf}, HTTP_ORIGIN="http://testserver")
    assert response.status_code == 302 and response["Location"].startswith("/amour-mezam/")
    response = company.get("/amour-mezam/administration/")
    assert response.status_code == 200
    assert b"Assistance temporaire" in response.content and b"general" in response.content
    from apps.audit.models import AuditEvent
    assert AuditEvent.objects.filter(function="support_request").exists()
    with tenant_scope(TenantScope.control()):
        assert AuditEvent.objects.filter(user=general, function="support_request").exists()
    from unittest.mock import patch
    with patch("apps.tenancy.support_middleware.record_support_request", return_value=False):
        unavailable = company.get("/amour-mezam/administration/")
    assert unavailable.status_code == 503 and owner.company.settings.name.encode() not in unavailable.content
    csrf = next(c.value for c in company.cookies.values() if c.key.startswith("csrftoken_"))
    blocked = company.post("/amour-mezam/configuration/parametrage/", {"name": "Must not change", "csrfmiddlewaretoken": csrf}, HTTP_ORIGIN="http://testserver")
    assert blocked.status_code == 403
    assert AuditEvent.objects.filter(function="support_request", params__response_status=403).exists()
    session = SupportSession.objects.get()
    assert platform.post(f"/platform/support/{session.pk}/revoke/").status_code == 302
    response = company.get("/amour-mezam/administration/")
    assert response.status_code == 302 and response["Location"].startswith("/amour-mezam/connexion/")
    assert CompanyOwnership.objects.get().owner_id == owner.pk


def test_support_is_read_only_and_cannot_create_credentials(owned_company):
    from apps.tenancy.support import claim_support_session, support_scope
    from apps.iam.services import passwords
    from apps.iam.services.privileges import effective
    from apps.plateforme import manifests
    from apps.plateforme.models import InstalledModule
    from apps.plateforme.services.catalogue import sync_catalog
    owner = owned_company[3]
    manifest = manifests.get("ADMIN")
    sync_catalog(manifest)
    InstalledModule.objects.create(company=owner.company, code="ADMIN", name=manifest["name"], semver=manifest["version"], manifest=manifest, is_system=True)
    access = claim_support_session(issue_support(owned_company))
    with support_scope(access):
        codes = effective(access.user)
        assert "ADMIN.utilisateurs.read" in codes
        assert "ADMIN.utilisateurs.create" not in codes
        assert "ADMIN.utilisateurs.edit" not in codes
        assert "ADMIN.profils.edit_privileges" not in codes
        with pytest.raises(PermissionDenied):
            passwords.make_token(owner)
    assert not effective(access.user)


def test_company_support_can_read_all_its_branches_without_write_privileges(owned_company):
    from types import SimpleNamespace
    from apps.core.models import Branch
    from apps.tenancy.support import claim_support_session, support_scope
    from apps.transport.scope import scope
    from apps.iam.services.privileges import effective
    owner = owned_company[3]
    first = Branch.objects.create(company=owner.company, code="HQ", name="Head office", city="Douala")
    second = Branch.objects.create(company=owner.company, code="AGENCY", name="Agency", city="Bamenda")
    access = claim_support_session(issue_support(owned_company))
    with support_scope(access):
        rows = scope(Branch.objects.filter(company=owner.company), SimpleNamespace(user=access.user), field="pk")
        assert set(rows.values_list("pk", flat=True)) == {first.pk, second.pk}
        assert not any(code.endswith(".create") or code.endswith(".edit") for code in effective(access.user))


def test_failed_local_claim_revokes_consumed_authorization(owned_company, monkeypatch):
    from apps.tenancy import support
    from apps.tenancy.models import SupportSession

    raw = issue_support(owned_company)

    def fail(scope, session):
        raise ValidationError("Local session creation failed")

    monkeypatch.setattr(support, "_create_local_access", fail)
    with pytest.raises(ValidationError):
        support.claim_support_session(raw)
    assert SupportSession.objects.filter(used_at__isnull=False, revoked_at__isnull=False).exists()
