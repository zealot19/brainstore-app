"""Control-plane authorization and durable company provisioning contracts."""
from types import SimpleNamespace
import uuid

import pytest
from django.core.exceptions import PermissionDenied, ValidationError
from django.test import override_settings
from django.utils import timezone

from apps.core import context
from apps.core.models import Company, CompanySettings
from apps.iam.models import User
from apps.tenancy.context import TenantScope, tenant_scope
from apps.tenancy.models import Tenant


def test_system_provisioning_actor_does_not_inherit_control_request_user():
    actor = SimpleNamespace(is_authenticated=True, pk=uuid.uuid4())
    request = SimpleNamespace(user=actor, company="platform")
    context.set_request(request)
    try:
        with context.acting_as(None, "new company"):
            assert context.get_user() is None
            assert context.get_company() == "new company"
        assert context.get_user() is actor
        with context.acting_as(None, None):
            assert context.get_company() is None
    finally:
        context.clear()


@pytest.mark.django_db
def test_control_records_are_not_captured_into_company_sync_outbox():
    from apps.sync.models import ChangeLog
    with override_settings(SAAS_ENABLED=True, SYNC_ENABLED=True), tenant_scope(TenantScope.control()):
        Company.objects.create(code="PLATFORM")
    assert ChangeLog.objects.count() == 0


@pytest.fixture
def operator(db):
    from apps.plateforme.models import PlatformOperatorGrant
    company = Company.objects.create(code="CONTROL")
    CompanySettings.objects.create(company=company, name="Platform", legal_name="Platform")
    user = User(company=company, username="general", work_email="general@example.test", last_name="ADMIN", is_superuser=True,
                must_change_password=False, password_changed_at=timezone.now())
    user.set_password("Test-Only-Admin@2026")
    user.save()
    PlatformOperatorGrant.bind_credentials(user)
    return user


def payload(**changes):
    data = dict(name="Amour Mezam", code="AMOUR", slug="amour-mezam", country="CM", language="fr-FR",
                city="Douala", admin_username="admin", admin_email="admin@amour.example.test",
                admin_last_name="Administrator", modules=["ADMIN"])
    data.update(changes)
    return data


def establish_authority(operator):
    from apps.tenancy.models import PlatformAuthority
    return PlatformAuthority.objects.create(user_id=operator.pk)


@pytest.mark.django_db
def test_general_administrator_queues_one_company_without_operational_data(operator):
    from apps.tenancy.provisioning import provision_company
    with override_settings(SAAS_ENABLED=True), tenant_scope(TenantScope.control()):
        establish_authority(operator)
        job = provision_company(operator, payload(), str(uuid.uuid4()))
        assert job.status == "QUEUED"
        assert job.tenant.status == Tenant.Status.PROVISIONING
        assert job.tenant.slug == "amour-mezam"
        assert job.tenant.company_code == "AMOUR"
        assert Company.objects.count() == 1  # Only the technical platform identity.


@pytest.mark.django_db
def test_retrying_same_request_reuses_job_but_changed_payload_is_rejected(operator):
    from apps.tenancy.provisioning import provision_company
    request_key = str(uuid.uuid4())
    with override_settings(SAAS_ENABLED=True), tenant_scope(TenantScope.control()):
        establish_authority(operator)
        first = provision_company(operator, payload(), request_key)
        second = provision_company(operator, payload(), request_key)
        assert first.pk == second.pk and Tenant.objects.count() == 1
        with pytest.raises(ValidationError):
            provision_company(operator, payload(name="Different"), request_key)


@pytest.mark.django_db
@pytest.mark.parametrize("slug", ["platform", "static", "media", "api", "connexion", "../other"])
def test_reserved_or_unsafe_company_url_is_refused(operator, slug):
    from apps.tenancy.provisioning import provision_company
    with override_settings(SAAS_ENABLED=True), tenant_scope(TenantScope.control()):
        establish_authority(operator)
        with pytest.raises(ValidationError):
            provision_company(operator, payload(slug=slug), str(uuid.uuid4()))
        assert Tenant.objects.count() == 0


@pytest.mark.django_db
def test_unsupported_country_is_not_silently_created_with_cameroon_settings(operator):
    from apps.tenancy.provisioning import provision_company
    with override_settings(SAAS_ENABLED=True), tenant_scope(TenantScope.control()):
        establish_authority(operator)
        with pytest.raises(ValidationError):
            provision_company(operator, payload(country="FR"), str(uuid.uuid4()))
        assert Tenant.objects.count() == 0


@pytest.mark.django_db
def test_operator_grant_without_designated_general_authority_cannot_create_company(operator):
    from apps.tenancy.provisioning import provision_company
    with override_settings(SAAS_ENABLED=True), tenant_scope(TenantScope.control()):
        with pytest.raises(PermissionDenied):
            provision_company(operator, payload(), str(uuid.uuid4()))
        assert Tenant.objects.count() == 0


@pytest.mark.django_db(databases="__all__")
def test_company_context_never_has_platform_operator_authority():
    from apps.plateforme.models import PlatformOperatorGrant
    with override_settings(SAAS_ENABLED=True), tenant_scope(TenantScope(uuid.uuid4(), "amour-mezam", "tenant_a")):
        company = Company.objects.create(code="LOCAL")
        CompanySettings.objects.create(company=company, name="Local", legal_name="Local")
        local = User(company=company, username="local", work_email="local@example.test", last_name="Local", is_superuser=True)
        local.set_password("Test-Only-Local@2026")
        local.save()
        PlatformOperatorGrant.bind_credentials(local)  # A copied/deployment grant must confer no global authority.
        assert local.is_platform_operator is False


@pytest.mark.django_db
def test_general_console_creates_a_queued_company_with_country_preview(operator):
    from django.test import Client
    with override_settings(SAAS_ENABLED=True):
        with tenant_scope(TenantScope.control()):
            establish_authority(operator)
        client = Client()
        response = client.post("/platform/connexion/", {"username": "general", "password": "Test-Only-Admin@2026"})
        assert response.status_code == 302
        response = client.get("/platform/")
        assert response.status_code == 200
        assert b"/platform/companies/new/" in response.content
        response = client.get("/platform/companies/new/")
        assert response.status_code == 200
        assert b"+237" in response.content and b"XAF" in response.content
        data = payload()
        data["request_key"] = str(uuid.uuid4())
        response = client.post("/platform/companies/new/", data)
        assert response.status_code == 302
        assert response["Location"].startswith("/platform/")
        response = client.get(response["Location"])
        assert response.status_code == 200
        assert b"Amour Mezam" in response.content
        assert Tenant.objects.get().status == Tenant.Status.PROVISIONING
        assert "no-store" in response["Cache-Control"]
        assert "base-uri" in response["Content-Security-Policy"]
        assert b"saas_worker" not in response.content
        from datetime import timedelta
        from django.utils import timezone
        from apps.tenancy.models import ProvisioningJob
        job = ProvisioningJob.objects.get(tenant=Tenant.objects.get())
        ProvisioningJob.objects.filter(pk=job.pk).update(updated_at=timezone.now() - timedelta(minutes=3))
        delayed = client.get(f"/platform/companies/jobs/{job.pk}/")
        assert b"saas_worker" in delayed.content
        missing = client.get("/platform/commerce/")
        assert missing.status_code == 404 and "Retour à l’accueil" in missing.content.decode()


@pytest.mark.django_db
def test_revoked_general_authority_fails_queued_job_before_database_creation(operator):
    from apps.tenancy.provisioning import provision_company, run_provisioning
    from apps.tenancy.models import PlatformAuthority
    with override_settings(SAAS_ENABLED=True), tenant_scope(TenantScope.control()):
        establish_authority(operator)
        job = provision_company(operator, payload(), str(uuid.uuid4()))
        PlatformAuthority.objects.all().delete()
        result = run_provisioning(job)
        assert result.status == "FAILED" and result.phase == "AUTH"
        result.tenant.refresh_from_db()
        assert result.tenant.status == Tenant.Status.FAILED
