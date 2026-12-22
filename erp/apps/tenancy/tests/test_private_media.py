"""Actual requests enforce company, parent-record and module rights for files."""
from datetime import date
import io
import runpy
from types import ModuleType
import zipfile

import pytest
from django.conf import settings
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from django.test import Client, override_settings

from apps.iam.models import User, Profile
from apps.tenancy.context import tenant_scope
from apps.tenancy.tests.test_tenant_requests import companies, PASSWORD

pytestmark = pytest.mark.django_db(databases="__all__", transaction=True)


def personnel_file(scope, *, body):
    from apps.hr.models import Person, PersonDocument
    with tenant_scope(scope):
        user = User.objects.get(username="manager")
        person = Person.objects.create(company=user.company, matricule="EMP-01", last_name="Test", first_name="Employee",
                                       birth_date=date(1990, 1, 1), phone1="+237677123456")
        doc = PersonDocument(person=person, file_name="private.pdf", size=len(body), uploaded_by=user)
        doc.file.save("private.pdf", ContentFile(body), save=True)
        return doc.pk, doc.file.name, doc.file.url


def grant_hr(scope):
    from apps.plateforme import manifests
    from apps.plateforme.models import InstalledModule
    from apps.plateforme.services.catalogue import sync_catalog
    from apps.iam.services.privileges import grant_full, save_profile_tree
    with tenant_scope(scope):
        user = User.objects.get(username="manager")
        manifest = manifests.get("HRPAYROLL")
        sync_catalog(manifest)
        InstalledModule.objects.create(company=user.company, code="HRPAYROLL", name=manifest["name"],
                                       semver=manifest["version"], manifest=manifest)
        from apps.tenancy.tests.licence_fixtures import license_company
        license_company(user.company,"HRPAYROLL")
        profile = Profile.objects.create(company=user.company, name="HR_READER")
        save_profile_tree(profile, grant_full(profile, ["HRPAYROLL"]), user)
        user.profiles.add(profile)


def test_private_hr_files_require_role_and_remain_correct_after_other_company_request(companies, tmp_path):
    a, b = (value[0] for value in companies)
    with override_settings(MEDIA_ROOT=tmp_path/"media"):
        _, name_a, url_a = personnel_file(a, body=b"amour-confidential")
        _, name_b, url_b = personnel_file(b, body=b"moghamo-confidential")
        assert name_a == name_b
        anonymous = Client().get(url_a)
        assert anonymous.status_code == 302 and anonymous["Location"].startswith("/amour-mezam/")
        client = Client()
        assert client.post("/amour-mezam/connexion/", {"username": "manager", "password": PASSWORD}).status_code == 302
        assert client.get(url_a).status_code == 403
        grant_hr(a); grant_hr(b)
        first = client.get(url_a)
        assert first.status_code == 200
        assert client.post("/moghamo/connexion/", {"username": "manager", "password": PASSWORD}).status_code == 302
        second = client.get(url_b)
        assert second.status_code == 200
        with tenant_scope(b):
            assert b"".join(first.streaming_content) == b"amour-confidential"
            first.close()
        with tenant_scope(a):
            assert b"".join(second.streaming_content) == b"moghamo-confidential"
            second.close()
        with tenant_scope(a):
            orphan = default_storage.save("orphan.txt", ContentFile(b"not-owned-by-a-record"))
            orphan_url = default_storage.url(orphan)
        assert client.get(orphan_url).status_code == 404


def test_debug_mode_cannot_serve_company_files_without_authentication(companies, tmp_path):
    a = companies[0][0]
    with override_settings(MEDIA_ROOT=tmp_path/"media", DEBUG=True):
        _, name, _ = personnel_file(a, body=b"private-hr-content-must-not-leak")
        # Execute the actual URL configuration with DEBUG enabled, rather than
        # accidentally testing patterns cached while DEBUG was false.
        config = __import__("config.urls", fromlist=["urlpatterns"])
        debug = ModuleType("private_media_debug_urls")
        debug.urlpatterns = runpy.run_path(config.__file__)["urlpatterns"]
        with override_settings(ROOT_URLCONF=debug):
            response = Client().get(f"/amour-mezam/media/tenants/{a.tenant_id.hex}/{name}")
        assert response.status_code == 404
        assert b"private-hr-content-must-not-leak" not in response.content


def test_file_backup_reads_the_selected_company_root(companies, tmp_path):
    from apps.plateforme.services.backups import _dump_files
    a, b = (value[0] for value in companies)
    with override_settings(MEDIA_ROOT=tmp_path/"media"):
        _, name, _ = personnel_file(a, body=b"amour-backup-evidence")
        personnel_file(b, body=b"foreign-company-bytes")
        with tenant_scope(a):
            company = User.objects.get(username="manager").company
            payload, count = _dump_files("HRPAYROLL", company)
        assert count == 1
        with zipfile.ZipFile(io.BytesIO(payload)) as archive:
            assert archive.read(name) == b"amour-backup-evidence"
            assert all(b"foreign-company-bytes" not in archive.read(value) for value in archive.namelist())


def test_document_appearance_images_are_protected_and_included_in_file_backup(companies, tmp_path):
    from pathlib import Path
    from apps.documents.models import PrintSettings
    from apps.plateforme.services.backups import _dump_files
    a = companies[0][0]
    image = (Path(__file__).resolve().parents[2]/"ui/static/ui/brand.png").read_bytes()
    with override_settings(MEDIA_ROOT=tmp_path/"media"):
        with tenant_scope(a):
            company = User.objects.get(username="manager").company
            appearance = PrintSettings.objects.create(company=company)
            appearance.logo.save("logo.png", ContentFile(image), save=True)
            appearance.watermark.save("watermark.png", ContentFile(image), save=True)
            logo_url = appearance.logo.url
            payload, count = _dump_files("ADMIN", company)
        client = Client()
        client.post("/amour-mezam/connexion/", {"username": "manager", "password": PASSWORD})
        response = client.get(logo_url)
        assert response.status_code == 200
        assert b"".join(response.streaming_content) == image
        response.close()
        assert count == 2
        with zipfile.ZipFile(io.BytesIO(payload)) as archive:
            assert archive.read(appearance.logo.name) == image
            assert archive.read(appearance.watermark.name) == image


def grant_admin(scope):
    from apps.plateforme import manifests
    from apps.plateforme.models import InstalledModule
    from apps.plateforme.services.catalogue import sync_catalog
    from apps.iam.services.privileges import grant_full, save_profile_tree
    with tenant_scope(scope):
        user = User.objects.get(username="manager")
        manifest = manifests.get("ADMIN")
        sync_catalog(manifest)
        InstalledModule.objects.create(company=user.company, code="ADMIN", name=manifest["name"],
                                       semver=manifest["version"], manifest=manifest, is_system=True)
        profile = Profile.objects.create(company=user.company, name="BACKUP_OPERATOR")
        save_profile_tree(profile, grant_full(profile, ["ADMIN"]), user)
        user.profiles.add(profile)


def test_backup_metadata_cannot_download_or_delete_another_company_file(companies, tmp_path):
    from datetime import timedelta
    from django.core.exceptions import PermissionDenied
    from django.urls import reverse
    from django.utils import timezone
    from apps.plateforme.models import Backup
    from apps.plateforme.services import backups
    from apps.tenancy.urls import scoped_url
    a, b = (value[0] for value in companies)
    with override_settings(BACKUP_ROOT=tmp_path/"backups"):
        grant_admin(a)
        with tenant_scope(b):
            company = User.objects.get(username="manager").company
            foreign = backups.backup_dir(company)/"private.bsk"
            foreign.write_bytes(b"belongs-to-moghamo")
        with tenant_scope(a):
            company = User.objects.get(username="manager").company
            record = Backup.objects.create(company=company, module_code="ADMIN", status=Backup.DONE,
                file_path=str(foreign), file_name="private.bsk", started_at=timezone.now()-timedelta(days=2))
            Backup.objects.create(company=company, module_code="ADMIN", status=Backup.DONE)
            url = scoped_url(reverse("sec-sauvegardes-download", args=[record.pk]))
        client = Client()
        client.post("/amour-mezam/connexion/", {"username": "manager", "password": PASSWORD})
        response = client.get(url)
        assert response.status_code in (403, 404)
        with tenant_scope(a), pytest.raises(PermissionDenied):
            backups.delete_backup(record)
        assert foreign.read_bytes() == b"belongs-to-moghamo"


def test_legacy_hr_download_also_hides_documents_of_soft_deleted_people(companies, tmp_path):
    from apps.hr.models import PersonDocument
    from django.urls import reverse
    from apps.tenancy.urls import scoped_url
    a = companies[0][0]
    with override_settings(MEDIA_ROOT=tmp_path/"media"):
        pk, _, private_url = personnel_file(a, body=b"retain-for-restore")
        grant_hr(a)
        with tenant_scope(a):
            doc = PersonDocument.objects.select_related("person").get(pk=pk)
            url = scoped_url(reverse("hr:document", args=[pk]))
            doc.person.soft_delete()
        client = Client()
        client.post("/amour-mezam/connexion/", {"username": "manager", "password": PASSWORD})
        assert client.get(private_url).status_code == 404
        assert client.get(url).status_code == 404
        with tenant_scope(a):
            doc.person.is_deleted = False
            doc.person.deleted_at = None
            doc.person.save(update_fields=["is_deleted", "deleted_at"])
        response = client.get(url)
        assert response.status_code == 200
        assert b"".join(response.streaming_content) == b"retain-for-restore"
        response.close()
