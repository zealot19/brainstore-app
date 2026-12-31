"""Cutover is explicit, freshly authenticated and separate from verification."""
import pytest
from django.core.exceptions import PermissionDenied,ValidationError
from django.test import override_settings
from apps.tenancy.context import TenantScope,tenant_scope
from apps.tenancy.tests.test_owner_support import owned_company
from apps.tenancy.tests.test_handover import PASSWORD

pytestmark=pytest.mark.django_db(databases="__all__",transaction=True)


def options():
    return dict(source_alias="unused-legacy",slug="amour-mezam",confirmation="AMOUR",reason="Approved maintenance cutover",password=PASSWORD,source_quiesced=True)


def test_company_owner_cannot_activate_a_saas_migration(owned_company,tmp_path):
    from apps.tenancy.adoption import activate_migration
    owner=owned_company[3]
    with pytest.raises(PermissionDenied):
        activate_migration(tmp_path/"not-read.json",owner,**options())


def test_general_activation_requires_a_fresh_correct_password_before_reading_report(owned_company,tmp_path):
    from apps.tenancy.adoption import activate_migration
    general=owned_company[0]
    params=options();params["password"]="wrong"
    with tenant_scope(TenantScope.control()),pytest.raises(PermissionDenied):
        activate_migration(tmp_path/"not-read.json",general,**params)


def test_general_activation_requires_source_freeze_attestation(owned_company,tmp_path):
    from apps.tenancy.adoption import activate_migration
    general=owned_company[0]
    params=options();params["source_quiesced"]=False
    with tenant_scope(TenantScope.control()),pytest.raises(ValidationError,match="quiesc|frozen|maintenance"):
        activate_migration(tmp_path/"not-read.json",general,**params)


def test_general_activation_respects_privileged_mfa(owned_company,tmp_path):
    from apps.tenancy.adoption import activate_migration
    from apps.core.models import CompanySettings
    general=owned_company[0]
    with override_settings(REQUIRE_PRIVILEGED_MFA=True),tenant_scope(TenantScope.control()),pytest.raises(PermissionDenied,match="MFA|verification"):
        CompanySettings.objects.filter(company_id=general.company_id).update(require_mfa=True)
        activate_migration(tmp_path/"not-read.json",general,**options())


def test_activation_command_uses_private_credentials_and_explicit_confirmation(owned_company,tmp_path):
    from django.core.management import call_command
    from unittest.mock import patch
    from types import SimpleNamespace
    import io
    general=owned_company[0]
    password_file=tmp_path/"password.txt"
    password_file.write_text(PASSWORD);password_file.chmod(0o600)
    with tenant_scope(TenantScope.control()),patch("apps.tenancy.adoption.activate_migration") as activate:
        activate.return_value=SimpleNamespace(pk="activation-id",tenant_id="tenant-id",status="READY")
        output=io.StringIO()
        call_command("saas_activate_migration",report=str(tmp_path/"report.json"),source_alias="legacy",
            general_username=general.username,slug="amour-mezam",confirm_company_code="AMOUR",
            reason="Reviewed maintenance",password_file=str(password_file),source_quiesced=True,stdout=output)
        params=activate.call_args.kwargs
        assert params["password"]==PASSWORD and params["confirmation"]=="AMOUR" and params["source_quiesced"] is True
        assert PASSWORD not in output.getvalue() and "READY" in output.getvalue()


@override_settings(ROOT_URLCONF="apps.tenancy.control_urls")
def test_general_can_inspect_migration_status_without_source_secrets(owned_company):
    from apps.tenancy.models import MigrationActivation
    from django.test import RequestFactory
    from django.urls import reverse,resolve
    general,tenant,scope,owner=owned_company
    with tenant_scope(TenantScope.control()):
        job=MigrationActivation.objects.create(tenant=tenant,report_sha256="a"*64,source_fingerprint="b"*64,
            actor_id=general.pk,owner_id=owner.pk,reason="Approved migration",status="READY")
        route=reverse("platform-migration-detail",kwargs={"pk":job.pk},urlconf="apps.tenancy.control_urls")
        request=RequestFactory().get(route);request.user=general
        with __import__("unittest.mock",fromlist=["patch"]).patch("apps.tenancy.ownership.owner_summary",return_value={"username":"current.owner"}):
            response=resolve(route,urlconf="apps.tenancy.control_urls").func(request,pk=job.pk)
        assert response.status_code==200 and b"current.owner" in response.content
        assert b"a"*64 in response.content and b"Approved migration" in response.content
        assert response["Cache-Control"]=="private, no-store"


def test_local_activation_commits_once_and_reconciles_before_central_ack(owned_company):
    from apps.tenancy.adoption import _commit_local
    from apps.tenancy.models import MigrationActivation
    from apps.core.models import CompanyOwnership
    from apps.iam.models import UserSession
    from unittest.mock import patch
    general,tenant,scope,owner=owned_company
    CompanyOwnership.objects.all().delete()
    existing=UserSession.objects.create(user=owner,session_key_hash="legacy-session")
    with tenant_scope(TenantScope.control()):
        job=MigrationActivation.objects.create(tenant=tenant,report_sha256="a"*64,source_fingerprint="b"*64,
            actor_id=general.pk,owner_id=owner.pk,reason="Approved migration")
    with patch("apps.tenancy.adoption._verify_target") as verify:
        event=_commit_local(job,{},None,None,None)
        verify.assert_called_once()
    existing.refresh_from_db()
    assert existing.ended_at is not None
    assert CompanyOwnership.objects.get().owner_id==owner.pk
    assert _commit_local(job,{},None,None,None).pk==event.pk


def test_expired_activation_lease_cannot_publish_a_company(owned_company):
    from apps.tenancy.adoption import finalize_activation
    from apps.tenancy.models import MigrationActivation,Tenant
    from datetime import timedelta
    from django.utils import timezone
    import uuid
    general,tenant,scope,owner=owned_company
    token=uuid.uuid4()
    with tenant_scope(TenantScope.control()):
        tenant.status=Tenant.Status.PROVISIONING;tenant.save()
        job=MigrationActivation.objects.create(tenant=tenant,report_sha256="a"*64,source_fingerprint="b"*64,
            actor_id=general.pk,owner_id=owner.pk,reason="Approved migration",lease_token=token,
            lease_expires_at=timezone.now()-timedelta(seconds=1))
        with pytest.raises(ValidationError,match="lease|expired"):
            finalize_activation(job,token,general,uuid.uuid4())
        tenant.refresh_from_db()
        assert tenant.status==Tenant.Status.PROVISIONING
