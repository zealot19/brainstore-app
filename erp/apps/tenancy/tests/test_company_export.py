"""Native company snapshots recover IDs, evidence, users and private file bytes."""
from pathlib import Path
import json
import sqlite3
import uuid
import pytest
from django.core.exceptions import PermissionDenied, ValidationError
from django.core.files.base import ContentFile
from django.test import override_settings
from apps.core.models import Attachment, Draft, Company
from apps.iam.models import User
from apps.tenancy.context import tenant_scope, TenantScope
from apps.tenancy.tests.test_owner_support import owned_company, colleague

pytestmark = pytest.mark.django_db(databases="__all__", transaction=True)


def test_native_export_recovers_one_company_and_its_evidence_without_platform_credentials(owned_company, tmp_path):
    from apps.tenancy.exports import export_company, run_company_export, export_path
    from apps.tenancy.restore_verify import verify_company_export
    from apps.tenancy.keys import recovery_material
    from apps.audit.services import emit
    from apps.sync.models import Site
    general, tenant, scope, owner = owned_company
    with override_settings(BACKUP_ROOT=tmp_path/"backups", MEDIA_ROOT=tmp_path/"media", TENANT_KEY_ROOT=tmp_path/"keys"):
        from apps.accounting.seeds import seed_company
        from apps.accounting import services as accounting
        from tests_support.accounting import post
        seed_company(owner.company)
        from apps.core.models import Branch
        branch = Branch.objects.create(company=owner.company, code="HQ", name="Head office", city="Douala")
        posted = post({"admin": owner, "branch": branch, "year": accounting.current_year(owner.company)},
                      [("5711", 50000, 0), ("7061", 0, 50000)])
        posted_lines = {(line.pk, line.account_id.hex, line.debit, line.credit) for line in posted.lines.all()}
        draft = Draft.objects.create(company=owner.company, user=owner, screen="cash", data={"amount_xaf": 50000})
        attachment = Attachment(company=owner.company, object_type="core.draft", object_id=draft.pk,
                                file_name="evidence.txt", uploaded_by=owner, size=22)
        attachment.file.save("evidence.txt", ContentFile(b"Amour payment evidence"), save=True)
        emit("ADMIN", "parametrage", "edit", company=owner.company, user=owner, label="Export evidence")
        Site.objects.create(company=owner.company, code="AGENCY", name="Offline agency", status=Site.DISCONNECTED)
        with tenant_scope(TenantScope(uuid.uuid4(), "moghamo", "tenant_b")):
            Company.objects.create(code="MOGHAMO-PRIVATE")
        request_key = uuid.uuid4()
        job = export_company(tenant, owner, request_key=request_key)
        assert export_company(tenant, owner, request_key=request_key).pk == job.pk
        with tenant_scope(TenantScope.control()):
            completed = run_company_export(job)
        assert completed.status == "COMPLETE", completed.last_error
        package = export_path(completed, owner)
        keys = tmp_path/"recovery.json"
        keys.write_bytes(recovery_material()); keys.chmod(0o600)
        destination = tmp_path/"recovered"
        report = verify_company_export(package, destination, recovery_file=keys)
        assert report["verified"] and report["company_id"] == str(owner.company_id)
        assert report["completeness"]["includes_unreceived_agency_work"] is False
        assert report["completeness"]["requires_agency_reconciliation"] is True
        assert (destination/"media"/attachment.file.name).read_bytes() == b"Amour payment evidence"
        with sqlite3.connect(destination/"database.sqlite3") as database:
            assert database.execute("SELECT code FROM core_company").fetchall() == [("AMOUR",)]
            assert database.execute("SELECT id FROM core_draft").fetchone()[0] == draft.pk.hex
            assert json.loads(database.execute("SELECT data FROM core_draft").fetchone()[0])["amount_xaf"] == 50000
            assert database.execute("SELECT username FROM iam_user").fetchall() == [("admin",)]
            assert database.execute("SELECT count(*) FROM audit_auditevent").fetchone()[0] > 0
            assert database.execute("SELECT status FROM accounting_entry WHERE id=?", [posted.pk.hex]).fetchone()[0] == "VALIDATED"
            assert set(database.execute("SELECT id,account_id,debit,credit FROM accounting_entryline WHERE entry_id=?", [posted.pk.hex]).fetchall()) == posted_lines
            assert "tenancy_tenant" not in {r[0] for r in database.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        assert str(general.pk) not in json.dumps(report)
        assert "PASSWORD" not in json.dumps(report) and "SECRET_KEY" not in json.dumps(report)
        assert run_company_export(job).pk == completed.pk


def test_export_denies_other_users_stale_owner_and_foreign_scope(owned_company, tmp_path):
    from apps.tenancy.exports import export_company
    general, tenant, scope, owner = owned_company
    manager = colleague(owner)
    with pytest.raises(PermissionDenied):
        export_company(tenant, manager)
    with tenant_scope(TenantScope.control()), pytest.raises(PermissionDenied):
        export_company(tenant, owner)
    with tenant_scope(TenantScope(uuid.uuid4(), "moghamo", "tenant_b")), pytest.raises(PermissionDenied):
        export_company(tenant, owner)


def test_restore_verifier_refuses_nonempty_destination_without_overwriting(owned_company, tmp_path):
    from apps.tenancy.restore_verify import verify_company_export
    destination = tmp_path/"live"
    destination.mkdir(); marker = destination/"keep.txt"; marker.write_text("keep current database")
    with pytest.raises((ValidationError, FileExistsError)):
        verify_company_export(tmp_path/"absent.bsc", destination, recovery_file=tmp_path/"absent-key.json")
    assert marker.read_text() == "keep current database"


def test_company_owner_queues_and_downloads_export_and_recovery_through_private_ui(owned_company, tmp_path):
    from django.test import Client
    from apps.tenancy.tests.test_handover import PASSWORD
    from apps.tenancy.exports import run_company_export
    from apps.tenancy.tests.licence_fixtures import license_company
    license_company(owned_company[3].company)
    from apps.tenancy.models import ExportJob
    from django.conf import settings
    general, tenant, scope, owner = owned_company
    middleware = list(settings.MIDDLEWARE)
    if "apps.tenancy.middleware.TenantMiddleware" not in middleware:
        middleware.insert(1, "apps.tenancy.middleware.TenantMiddleware")
    with override_settings(MIDDLEWARE=middleware, ROOT_URLCONF="config.urls", MEDIA_ROOT=tmp_path/"media", BACKUP_ROOT=tmp_path/"backups"):
        client = Client()
        assert client.post("/amour-mezam/connexion/", {"username": owner.username, "password": PASSWORD}).status_code == 302
        response = client.get("/amour-mezam/moi/exports/")
        assert response.status_code == 200
        key = uuid.uuid4()
        denied = client.post("/amour-mezam/moi/exports/", {"password": "wrong", "request_key": str(key)})
        assert "password" in denied.context["form"].errors
        assert not ExportJob.objects.filter(request_key=key).exists()
        response = client.post("/amour-mezam/moi/exports/", {"password": PASSWORD, "request_key": str(key)})
        assert response.status_code == 302
        job = ExportJob.objects.get(request_key=key)
        waiting = client.get(response["Location"])
        assert b'http-equiv="refresh"' in waiting.content
        with tenant_scope(TenantScope.control()):
            assert run_company_export(job).status == "COMPLETE"
        detail = client.get(response["Location"])
        assert detail.status_code == 200 and "Terminé" in detail.content.decode()
        url = response["Location"]+"telecharger/"
        assert client.post(url, {"password": "wrong", "kind": "package"}).status_code == 403
        data = client.post(url, {"password": PASSWORD, "kind": "package"})
        assert data.status_code == 200 and data["Cache-Control"] == "private, no-store"
        assert b"".join(data.streaming_content)
        data.close()
        keys = client.post(url, {"password": PASSWORD, "kind": "recovery"})
        assert keys.status_code == 200
        assert json.loads(keys.content)["tenant_id"] == str(tenant.pk)
        assert "SECRET_KEY" not in keys.content.decode()


def test_export_refuses_missing_referenced_file_instead_of_publishing_partial_package(owned_company, tmp_path):
    from apps.tenancy.exports import export_company, run_company_export
    from apps.tenancy.models import ExportJob
    general, tenant, scope, owner = owned_company
    with override_settings(MEDIA_ROOT=tmp_path/"media", BACKUP_ROOT=tmp_path/"backups"):
        attachment = Attachment.objects.create(company=owner.company, object_type="core.company", object_id=owner.company_id,
                                              file="attachments/absent.pdf", file_name="absent.pdf")
        job = export_company(tenant, owner)
        with tenant_scope(TenantScope.control()):
            result = run_company_export(job)
        assert result.status == "FAILED" and not result.file_path
        assert result.last_error == "ValidationError"


def test_former_owner_and_foreign_request_key_cannot_obtain_an_export(owned_company):
    from apps.tenancy.exports import export_company
    from apps.tenancy.ownership import transfer_ownership
    general, tenant, scope, owner = owned_company
    replacement = colleague(owner)
    key = uuid.uuid4()
    export_company(tenant, owner, request_key=key)
    transfer_ownership(owner, replacement, reason="New company administrator")
    with pytest.raises(PermissionDenied):
        export_company(tenant, owner)
    with pytest.raises(PermissionDenied):
        export_company(tenant, replacement, request_key=key)


def test_general_export_records_real_operator_without_local_owner_impersonation(owned_company, tmp_path):
    from apps.tenancy.exports import export_company, run_company_export
    from apps.audit.models import AuditEvent
    general, tenant, scope, owner = owned_company
    with override_settings(MEDIA_ROOT=tmp_path/"media", BACKUP_ROOT=tmp_path/"backups"):
        with tenant_scope(TenantScope.control()):
            job = export_company(tenant, general)
            assert run_company_export(job).status == "COMPLETE"
        event = AuditEvent.objects.filter(function="export_capture").latest("at")
        assert event.user_id is None
        assert event.params["operator_id"] == str(general.pk)
        assert event.params["operator_kind"] == "GENERAL"
