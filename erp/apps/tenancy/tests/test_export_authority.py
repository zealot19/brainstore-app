"""Module rollback cannot roll back administrator or authentication authority."""
import json
import pytest
from django.core import serializers
from django.core.exceptions import PermissionDenied
from apps.core.models import CompanyOwnership
from apps.iam.models import User
from apps.tenancy.tests.test_owner_support import owned_company, colleague

pytestmark = pytest.mark.django_db(databases="__all__", transaction=True)


def test_old_administration_payload_cannot_restore_previous_owner_or_password(owned_company):
    from apps.tenancy.ownership import transfer_ownership
    from apps.plateforme.services.backups import _dump_data, _restore_data
    owner = owned_company[3]
    replacement = colleague(owner)
    # Include authority rows explicitly, as an archive from the old format did.
    old_payload = serializers.serialize("json", [CompanyOwnership.objects.get(), owner, replacement]).encode()
    transfer_ownership(owner, replacement, reason="Approved administrator handover")
    owner.refresh_from_db(); replacement.refresh_from_db()
    replacement.set_password("Current-Password@2026")
    replacement.save()
    _restore_data(owner.company, "ADMIN", old_payload)
    owner.refresh_from_db(); replacement.refresh_from_db()
    assert CompanyOwnership.objects.get().owner_id == replacement.pk
    assert replacement.is_superuser and not owner.is_superuser
    assert replacement.check_password("Current-Password@2026")
    payload, _ = _dump_data("ADMIN", owner.company)
    labels = {row["model"] for row in json.loads(payload)}
    assert "core.companyownership" not in labels
    assert "core.ownershiptransferreceipt" not in labels


def test_administration_restore_requires_designated_owner_even_with_module_privilege(owned_company):
    from apps.plateforme.services.backups import restore
    from apps.plateforme.models import Backup, InstalledModule
    from apps.plateforme import manifests
    from apps.plateforme.services.catalogue import sync_catalog
    from apps.plateforme.services.backups import run_backup
    owner = owned_company[3]
    manager = colleague(owner)
    manifest = manifests.get("ADMIN")
    sync_catalog(manifest)
    module = InstalledModule.objects.create(company=owner.company, code="ADMIN", name=manifest["name"],
        semver=manifest["version"], manifest=manifest, is_system=True)
    backup = run_backup(owner.company, "ADMIN", user=owner)
    assert backup.status == Backup.DONE
    with pytest.raises(PermissionDenied):
        restore(backup, module.display_name, user=manager)
