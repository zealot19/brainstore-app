"""Signed package activation must stay within its selected SaaS company."""
import uuid
import pytest
from unittest.mock import patch
from django.test import override_settings
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.cache import cache
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives import serialization
from apps.tenancy.tests.test_owner_support import owned_company
from apps.tenancy.context import TenantScope,tenant_scope

pytestmark=pytest.mark.django_db(databases="__all__",transaction=True)


def test_signed_package_uses_private_archive_and_never_runs_web_migrations(owned_company,tmp_path):
    from apps.plateforme import manifests
    from apps.plateforme.models import InstalledModule
    from apps.plateforme.services import modules
    from apps.plateforme.services.catalogue import sync_catalog
    from apps.tenancy.storage import backup_root
    company=owned_company[3].company
    manifest=manifests.get("ADMIN");sync_catalog(manifest)
    InstalledModule.objects.create(company=company,code="ADMIN",name=manifest["name"],semver=manifest["version"],manifest=manifest,is_system=True)
    key=Ed25519PrivateKey.generate()
    private=tmp_path/"publisher-private.pem"
    private.write_bytes(key.private_bytes(serialization.Encoding.PEM,serialization.PrivateFormat.PKCS8,serialization.NoEncryption()));private.chmod(0o600)
    public=tmp_path/"publisher-public.pem"
    public.write_bytes(key.public_key().public_bytes(serialization.Encoding.PEM,serialization.PublicFormat.SubjectPublicKeyInfo))
    blob=modules.build_package(manifests.get("BOOKING"),private)
    other=TenantScope(uuid.uuid4(),"other-company","tenant_b")
    with tenant_scope(other):cache.set("untouched","keep")
    with override_settings(PUBLISHER_PUBLIC_KEY_FILE=str(public)),patch("apps.plateforme.services.modules.call_command") as migrate:
        job,module=modules.install_package(company,SimpleUploadedFile("booking.zip",blob),owned_company[3])
        assert job.status=="DONE" and module.code=="BOOKING"
        migrate.assert_not_called()
    assert (backup_root()/"packages"/(module.code+"-"+module.semver+".zip")).read_bytes()==blob
    with tenant_scope(other):assert cache.get("untouched")=="keep"
