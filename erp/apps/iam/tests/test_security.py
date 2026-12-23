"""Authentification, verrouillage, sessions, droits (spécification §12.1–12.5, §16.5)."""
import json

import pytest

from apps.core.errors import BusinessError
from apps.iam.models import Profile, User, UserSession
from apps.iam.services import privileges, users
from conftest import H, PWD, login


def test_login_wrong_password_locks_after_max_failures(seeded, client):
    for _ in range(4):
        r = login(client, "samsam", "bad")
        assert "Identifiant ou mot de passe incorrect" in r.content.decode()
    r = login(client, "samsam", "bad")
    assert "Compte verrouillé" in r.content.decode()
    u = User.objects.get(username="samsam")
    assert u.status == User.LOCKED and u.failed_logins == 5
    assert "Compte verrouillé" in login(client, "samsam", PWD).content.decode()


def test_unknown_user_generic_message(seeded, client):
    assert "Identifiant ou mot de passe incorrect" in login(client, "nobody", "x").content.decode()


def test_inactive_user_refused(seeded, client):
    assert "Compte désactivé" in login(client, "afouda").content.decode()


def test_branch_not_allowed(seeded, client):
    r = client.post("/connexion/", {"username": "samsam", "password": PWD, "branch": "YDE"})
    assert "pas autorisé" in r.content.decode()


def test_guichet_sees_no_admin_screens(seeded, client):
    assert login(client, "samsam").status_code == 302
    assert client.get("/securite/utilisateurs/").status_code == 403
    r = client.get("/")
    assert not r["Location"].startswith(("/securite/", "/configuration/", "/surveillance/"))
    assert client.get(r["Location"]).status_code == 200  # page d'accueil réellement accessible (G-Booking)


def test_privilege_hierarchy_and_inactive_profile(seeded):
    u = User.objects.get(username="bkhinale")  # DRH : tout HRPAYROLL
    assert privileges.has_priv(u, "HRPAYROLL.salaires.validate")
    assert not privileges.has_priv(u, "ADMIN.utilisateurs.read")
    p = Profile.objects.get(name="DRH")
    p.status = Profile.INACTIVE
    p.save()
    assert not privileges.has_priv(u, "HRPAYROLL.salaires.validate")


def test_grant_hierarchy_rejected(seeded):
    admin = User.objects.get(username="admin")
    p = Profile.objects.get(name="COMPTABLE")
    with pytest.raises(BusinessError) as e:
        privileges.save_profile_tree(p, {"modules": [], "functions": {}, "privileges": {"HRPAYROLL/salaires": ["read"]}}, admin)
    assert e.value.code == "GRANT_HIERARCHY"


def test_read_only_module_keeps_reads_only(seeded):
    from apps.plateforme.models import InstalledModule
    u = User.objects.get(username="bkhinale")
    InstalledModule.objects.filter(code="HRPAYROLL").update(status="READ_ONLY")
    privileges.invalidate(u.company_id)
    assert privileges.has_priv(u, "HRPAYROLL.salaires.read")
    assert not privileges.has_priv(u, "HRPAYROLL.salaires.validate")


def test_last_superuser_protected(seeded):
    admin = User.objects.get(username="admin")
    other = User.objects.get(username="ymassou")
    users.deactivate(other, actor=admin)
    with pytest.raises(BusinessError) as e:
        users.lock(admin, "test", admin)
    assert e.value.code == "LAST_SUPERUSER"


def test_max_concurrent_sessions(seeded, client, django_user_model):
    from django.test import Client
    for _ in range(4):
        assert login(Client(), "nourouddine").status_code == 302
    u = User.objects.get(username="nourouddine")
    assert UserSession.objects.filter(user=u, ended_at__isnull=True).count() == 3
    assert UserSession.objects.filter(user=u, end_reason="MAX_SESSIONS").count() == 1


def test_screen_lock_returns_423_then_unlocks(admin_client):
    assert admin_client.post("/moi/session/verrouiller/", **H).status_code == 200
    assert admin_client.get("/securite/utilisateurs/", **H).status_code == 423
    assert admin_client.get("/securite/utilisateurs/").status_code == 423  # page de verrouillage
    r = admin_client.post("/moi/session/deverrouiller/", {"password": "wrong"}, **H)
    assert r.status_code == 400
    r = admin_client.post("/moi/session/deverrouiller/", {"password": PWD}, **H)
    assert json.loads(r.content)["ok"] is True
    assert admin_client.get("/securite/utilisateurs/").status_code == 200


def test_locking_user_kills_their_sessions(seeded, admin_client):
    from django.test import Client
    client = Client()
    login(client, "nourouddine")
    assert client.get("/moi/profil/").status_code == 200
    u = User.objects.get(username="nourouddine")
    r = admin_client.post(f"/securite/utilisateurs/{u.pk}/etat/lock/", {"note": "Départ"}, **H)
    assert r.status_code == 200
    u.refresh_from_db()
    assert u.status == User.LOCKED and u.lock_reason == "Départ"
    assert client.get("/moi/profil/").status_code == 302  # session fermée


def test_password_policy_history_and_change(admin_client):
    for rejected in ("password", "12345678"):
        response = admin_client.post("/mot-de-passe/changer/", {"old": PWD, "new": rejected, "confirm": rejected})
        assert response.status_code == 200 and User.objects.get(username="admin").check_password(PWD)
    r = admin_client.post("/mot-de-passe/changer/", {"old": PWD, "new": "court", "confirm": "court"})
    assert "Au moins 8 caractères" in r.content.decode()
    r = admin_client.post("/mot-de-passe/changer/", {"old": PWD, "new": PWD, "confirm": PWD})
    assert "déjà été utilisé" in r.content.decode()
    r = admin_client.post("/mot-de-passe/changer/", {"old": PWD, "new": "Nouveau#2026x", "confirm": "Nouveau#2026x"})
    assert r.status_code == 302
    assert User.objects.get(username="admin").check_password("Nouveau#2026x")


def test_reset_link_flow(seeded, client, mailoutbox):
    client.post("/mot-de-passe/oublie/", {"email": "samsam@transport-express.cm"})
    assert len(mailoutbox) == 1
    link = [l for l in mailoutbox[0].body.split() if "/mot-de-passe/lien/" in l][0]
    path = link[link.index("/mot-de-passe/"):]
    for rejected in ("password", "12345678"):
        response = client.post(path, {"new": rejected, "confirm": rejected})
        assert response.status_code == 200 and not User.objects.get(username="samsam").check_password(rejected)
    r = client.post(path, {"new": "Guichet#2026", "confirm": "Guichet#2026"})
    assert r.status_code == 302
    assert client.post(path, {"new": "x", "confirm": "x"}).status_code == 200  # jeton à usage unique
    assert login(client, "samsam", "Guichet#2026").status_code == 302
