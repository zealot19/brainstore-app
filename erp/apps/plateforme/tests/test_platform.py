"""Modules, licences, paquets signés, sauvegardes/restauration, maintenance."""
import io
import json
from datetime import date

import pytest
from django.core.files.uploadedfile import SimpleUploadedFile

from apps.core.errors import BusinessError
from apps.core.models import Branch
from apps.plateforme import manifests
from apps.plateforme.models import Backup, InstalledModule
from apps.plateforme.services import backups, licences, modules
from conftest import H


def test_licence_roundtrip_and_tamper(seeded):
    key = licences.issue("TEC", "HRPAYROLL", date(2035, 1, 31), max_users=40, max_branches=12)
    info = licences.decode(key, "TEC", "HRPAYROLL")
    assert info == {"module": "HRPAYROLL", "expires_on": date(2035, 1, 31), "max_users": 40, "max_branches": 12}
    with pytest.raises(BusinessError) as e:
        licences.decode(key, "TEC", "BOOKING")
    assert e.value.code == "LICENCE_MISMATCH"
    with pytest.raises(BusinessError):
        licences.decode(key, "OTHER", "HRPAYROLL")
    with pytest.raises(BusinessError) as e:
        licences.decode("ABCD-1234", "TEC", "HRPAYROLL")
    assert e.value.code == "LICENCE_INVALID"


def test_renew_licence_view(admin_client):
    key = licences.issue("TEC", "BOOKING", date(2036, 6, 30))
    r = admin_client.post("/securite/modules/BOOKING/licence/", {"note": key}, **H)
    assert r.status_code == 200
    assert InstalledModule.objects.get(code="BOOKING").licence_expires_on == date(2036, 6, 30)
    r = admin_client.post("/securite/modules/BOOKING/licence/", {"note": "AAAA-BBBB-CCCC-DDDD"}, **H)
    assert r.status_code == 400


def test_signed_package_update_and_bad_signature(admin_client, seeded):
    priv = modules.ensure_dev_keys()
    # A newer publisher package preserves its signed legacy display name.
    current=InstalledModule.objects.get(code="BOOKING").semver
    major,minor,patch=(int(value) for value in current.split("."))
    version=f"{major}.{minor}.{patch+1}"
    man = dict(manifests.get("BOOKING"), version=version, name="G-Booking")
    man["functions"] = man["functions"] + [{"code": "fidelite", "label": "Fidélité", "privileges": [
        {"code": "read", "label": "Consulter", "is_read": True}]}]
    pkg = modules.build_package(man, priv)
    r = admin_client.post("/securite/modules/installer/", {"package": SimpleUploadedFile("booking.zip", pkg)}, **H)
    assert r.status_code == 200 and "mis à jour" in r.content.decode()
    m = InstalledModule.objects.get(code="BOOKING")
    assert m.semver == version and m.status == "ACTIVE"
    assert m.name == "Transvia · Transport" and m.manifest["name"] == "G-Booking"
    assert Backup.objects.filter(module_code="BOOKING", origin="PRE_UPDATE", status="DONE").exists()
    from apps.iam.models import User
    assert User.objects.get(username="admin").has_priv("BOOKING.fidelite.read")
    # même version -> refus ; paquet altéré -> signature invalide
    r = admin_client.post("/securite/modules/installer/", {"package": SimpleUploadedFile("b.zip", pkg)}, **H)
    assert "supérieure" in r.content.decode()
    bad = pkg.replace(version.encode(), b"9.9.9")
    r = admin_client.post("/securite/modules/installer/", {"package": SimpleUploadedFile("b.zip", bad)}, **H)
    assert "signature" in r.content.decode().lower() or "invalide" in r.content.decode().lower()


def test_backup_restore_roundtrip(admin_client, seeded):
    b = backups.run_backup(seeded, "ADMIN")
    assert b.status == Backup.DONE and b.rows > 50
    Branch.objects.filter(code="BAF").update(name="Changé")
    Branch.objects.create(company=seeded, code="NEW", name="Nouvelle", city="Kribi")
    r = admin_client.post(f"/securite/sauvegardes/{b.pk}/restaurer/", {"note": "Mauvais nom"}, **H)
    assert r.status_code == 400
    r = admin_client.post(f"/securite/sauvegardes/{b.pk}/restaurer/", {"note": "Pilotis · Administration"}, **H)
    assert r.status_code == 200, r.content
    assert Branch.objects.get(code="BAF").name == "Bafoussam"
    assert not Branch.objects.filter(code="NEW").exists()  # supprimée logiquement
    assert Backup.objects.filter(origin="PRE_RESTORE").exists()
    assert InstalledModule.objects.get(code="ADMIN").status == "ACTIVE"
    # téléchargement puis ré-import
    data = b"".join(admin_client.get(f"/securite/sauvegardes/{b.pk}/telecharger/").streaming_content)
    r = admin_client.post("/securite/sauvegardes/importer/", {"file": SimpleUploadedFile("x.bsk", data)}, **H)
    assert r.status_code == 200 and Backup.objects.filter(origin="IMPORTED").exists()
    r = admin_client.post("/securite/sauvegardes/importer/", {"file": SimpleUploadedFile("x.bsk", data[:-20] + b"0" * 20)}, **H)
    assert r.status_code == 422


def test_last_backup_not_deletable_and_uninstall_rules(seeded):
    b = backups.run_backup(seeded, "BUSINESS")
    with pytest.raises(BusinessError):
        backups.delete_backup(b)
    m = InstalledModule.objects.get(code="ADMIN")
    with pytest.raises(BusinessError) as e:
        modules.uninstall(m, "Administration")
    assert e.value.code == "SYSTEM_MODULE"
    acc = InstalledModule.objects.get(code="ACCOUNTING")
    with pytest.raises(BusinessError) as e:
        modules.uninstall(acc, acc.display_name)
    assert e.value.code == "BACKUP_REQUIRED"
    backups.run_backup(seeded, "ACCOUNTING")
    modules.uninstall(acc, acc.display_name)
    assert InstalledModule.objects.get(code="ACCOUNTING").status == "UNINSTALLED"


def test_module_config_quota_order(admin_client):
    r = admin_client.post("/securite/modules/HRPAYROLL/configuration/", {"backup_data_every": "1W", "backup_files_every": "1M",
                                                                         "quota_max_mb": 100, "quota_alert_mb": 200}, **H)
    assert r.status_code == 422 and "inférieur" in r.content.decode()


def test_maintenance_and_dashboard(admin_client):
    assert admin_client.get("/administration/").status_code == 200
    r = admin_client.post("/administration/maintenance/cache/", **H)
    assert r.status_code == 200
    r = admin_client.post("/administration/maintenance/brouillons/", **H)
    assert r.status_code == 200


def test_dashboard_panels_follow_screen_rights(seeded, admin_client):
    """A profile limited to Agences must not see company activity or account counts (QA DEF-18)."""
    from apps.iam.models import Profile, User
    from apps.iam.services import privileges
    from django.test import Client
    from conftest import login
    client = Client()
    admin = User.objects.get(username="admin")
    limited = Profile.objects.create(company=admin.company, name="AGENT LIMITÉ")
    privileges.save_profile_tree(limited, {"modules": ["ADMIN"], "functions": {"ADMIN": ["agences"]},
                                           "privileges": {"ADMIN/agences": ["read"]}}, admin)
    agent = User.objects.get(username="samsam")
    agent.profiles.set([limited])
    privileges.invalidate(agent.company_id)
    full = admin_client.get("/administration/").content.decode()
    assert "Activité récente" in full and "Comptes verrouillés" in full
    assert login(client, "samsam").status_code == 302
    page = client.get("/administration/")
    body = page.content.decode()
    assert page.status_code == 200
    for hidden in ("Activité récente", "Activité des 14 derniers jours", "Comptes verrouillés", "Utilisateurs actifs",
                   "Maintenance", "erreur(s) en 24 h", "Connexion · admin"):
        assert hidden not in body, hidden
    assert "Aucun indicateur pour votre profil" in body
    assert client.get("/surveillance/historique/").status_code == 403
