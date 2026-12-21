"""Company recovery keys restore only that company's encrypted configuration."""
import json
from pathlib import Path
import uuid
import pytest
from cryptography.fernet import Fernet
from django.test import override_settings
from apps.core import crypto
from apps.tenancy.context import TenantScope, tenant_scope
from apps.tenancy.tests.test_owner_support import owned_company


def test_company_keys_are_private_portable_and_do_not_share_platform_secret(tmp_path):
    from apps.tenancy.keys import recovery_material, company_keyring
    a = TenantScope(uuid.uuid4(), "amour-mezam", "tenant_a")
    b = TenantScope(uuid.uuid4(), "moghamo", "tenant_b")
    with override_settings(SAAS_ENABLED=True, TENANT_KEY_ROOT=tmp_path/"keys"):
        with tenant_scope(a):
            token = crypto.encrypt("private-mail-password")
            assert crypto.decrypt(token) == "private-mail-password"
            recovery = recovery_material()
            keyring = company_keyring()
        with tenant_scope(b):
            assert crypto.decrypt(token) == ""
            assert recovery_material() != recovery
        # The legitimate recovery package works after a platform-secret change.
        recovered = tmp_path/"recovered"
        recovered.mkdir(mode=0o700)
        filename = recovered/(a.tenant_id.hex+".json")
        filename.write_bytes(recovery); filename.chmod(0o600)
        with override_settings(SECRET_KEY="different-platform-secret", TENANT_KEY_ROOT=recovered), tenant_scope(a):
            assert crypto.decrypt(token) == "private-mail-password"
        assert b"different-platform-secret" not in recovery
        assert b"SECRET_KEY" not in recovery and b"PASSWORD" not in recovery
        for path in (tmp_path/"keys").iterdir():
            assert path.stat().st_mode & 0o077 == 0


def test_legacy_encrypted_fields_remain_readable_with_authorized_legacy_key(tmp_path):
    from apps.tenancy.keys import rewrap_legacy_fields
    with override_settings(SAAS_ENABLED=False):
        legacy = crypto.encrypt("existing-configuration")
    a = TenantScope(uuid.uuid4(), "amour-mezam", "tenant_a")
    with override_settings(SAAS_ENABLED=True, TENANT_KEY_ROOT=tmp_path/"keys"), tenant_scope(a):
        assert crypto.decrypt(legacy) == "existing-configuration"
        assert crypto.encrypt("new-configuration").startswith(b"bsc2:")


def test_module_archive_uses_only_its_company_recovery_key(tmp_path):
    from apps.plateforme.services import archive
    from apps.core.errors import BusinessError
    a = TenantScope(uuid.uuid4(), "amour-mezam", "tenant_a")
    b = TenantScope(uuid.uuid4(), "moghamo", "tenant_b")
    with override_settings(SAAS_ENABLED=True, TENANT_KEY_ROOT=tmp_path/"keys"):
        with tenant_scope(a):
            data = archive.pack({"company_id": str(uuid.uuid4())}, b"company-a-records")
        with tenant_scope(b), pytest.raises(BusinessError):
            archive.unpack(data)
        with override_settings(SECRET_KEY="a-new-platform-secret"), tenant_scope(a):
            assert archive.unpack(data)[1] == b"company-a-records"


@pytest.mark.django_db(databases="__all__", transaction=True)
def test_authorized_legacy_rewrap_preserves_configuration_without_platform_key(owned_company, tmp_path):
    from apps.iam.models import MfaDevice
    from apps.tenancy.keys import rewrap_legacy_fields
    with override_settings(SAAS_ENABLED=False):
        legacy = crypto.encrypt("authorized-existing-secret")
    owner = owned_company[3]
    with override_settings(TENANT_KEY_ROOT=tmp_path/"keys"):
        device = MfaDevice.objects.create(user=owner, secret_enc=legacy)
        assert rewrap_legacy_fields() == 1
        device.refresh_from_db()
        assert bytes(device.secret_enc).startswith(b"bsc2:")
        with override_settings(SECRET_KEY="unrelated-platform-secret"):
            assert crypto.decrypt(device.secret_enc) == "authorized-existing-secret"
