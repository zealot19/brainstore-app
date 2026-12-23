"""Écrans Utilisateurs / Profils : création (assistant), activation, privilèges."""
import json

from apps.audit.models import AuditEvent
from apps.core.models import Branch
from apps.iam.models import Profile, User
from apps.iam.services.privileges import has_priv, profile_tree
from conftest import H


def test_create_user_without_password_sends_activation(admin_client, mailoutbox):
    siege = Branch.objects.get(code="SIEGE")
    drh = Profile.objects.get(name="DRH")
    r = admin_client.post("/securite/utilisateurs/nouveau/", {
        "title": "MRS", "last_name": "eyenga", "first_name": "Prisca", "employee_no": "", "job_title": "Chargée RH",
        "work_email": "peyenga@transport-express.cm", "username": "PEyenga", "new_password": "",
        "profiles": [drh.pk], "default_branch": siege.pk}, **H)
    assert r.status_code == 200 and "redirect" in json.loads(r.content)
    u = User.objects.get(username="peyenga")
    assert u.last_name == "EYENGA" and u.employee_no == "USE015" and u.must_change_password
    assert list(u.branches.all()) == [siege]
    assert has_priv(u, "HRPAYROLL.salaires.validate")
    assert "Activation" in mailoutbox[0].subject
    assert AuditEvent.objects.filter(action="utilisateurs", function="create", object_id=str(u.pk)).exists()


def test_duplicate_username_and_format(admin_client):
    siege = Branch.objects.get(code="SIEGE")
    r = admin_client.post("/securite/utilisateurs/nouveau/", {
        "title": "MR", "last_name": "X", "work_email": "x@x.cm", "username": "samsam", "default_branch": siege.pk}, **H)
    assert r.status_code == 422 and "existe déjà" in r.content.decode()
    r = admin_client.post("/securite/utilisateurs/nouveau/", {
        "title": "MR", "last_name": "X", "work_email": "x@x.cm", "username": "a b", "default_branch": siege.pk}, **H)
    assert r.status_code == 422 and "3 à 30 caractères" in r.content.decode()



def test_new_user_weak_password_reason_is_shown_on_the_field(admin_client):
    """QA DEF-14: the refusal reason sits on the password field; no "unchanged" hint for a new user."""
    import re
    siege = Branch.objects.get(code="SIEGE")
    form = admin_client.get("/securite/utilisateurs/nouveau/", **H).content.decode()
    assert "Laissé vide = inchangé" not in form and "Vide = lien d&#x27;activation envoyé." in form
    r = admin_client.post("/securite/utilisateurs/nouveau/", {
        "title": "MR", "last_name": "Weak", "work_email": "weak@transport-express.cm", "username": "weak.user",
        "new_password": "12345678", "default_branch": siege.pk}, **H)
    body = r.content.decode()
    assert r.status_code == 422 and not User.objects.filter(username="weak.user").exists()
    field = re.search(r'<div class="f[^"]*">\s*<label for="f-new_password">.*?</div>\s*</div>|<label for="f-new_password">.*?<div class="ferr">[^<]*</div>', body, re.S)
    assert field and "trop courant" in field.group(0)
    edit = admin_client.get(f"/securite/utilisateurs/{User.objects.get(username='samsam').pk}/modifier/", **H)
    assert "Laissé vide = inchangé" in edit.content.decode()

def test_stale_version_conflict(admin_client):
    u = User.objects.get(username="samsam")
    data = {"title": "MR", "last_name": "SAMBO", "work_email": u.work_email, "username": "samsam",
            "default_branch": u.default_branch_id, "_version": u.version - 1 if u.version > 1 else 999}
    r = admin_client.post(f"/securite/utilisateurs/{u.pk}/modifier/", data, **H)
    assert r.status_code == 409


def test_bulk_unlock(admin_client):
    u = User.objects.get(username="asuaibu")
    assert u.status == User.LOCKED
    r = admin_client.post("/securite/utilisateurs/groupe/", {"action": "unlock", "ids": [u.pk]}, **H)
    assert r.status_code == 200
    u.refresh_from_db()
    assert u.status == User.ACTIVE and u.failed_logins == 0


def test_admin_not_deletable(admin_client):
    u = User.objects.get(username="admin")
    r = admin_client.post(f"/securite/utilisateurs/{u.pk}/supprimer/", **H)
    assert r.status_code == 400


def test_privileges_editor_save_and_copy(admin_client):
    p = Profile.objects.get(name="COMPTABLE")
    tree = {"modules": ["ACCOUNTING"], "functions": {"ACCOUNTING": ["journaux"]},
            "privileges": {"ACCOUNTING/journaux": ["read", "print"]}}
    r = admin_client.post(f"/securite/profils/{p.pk}/privileges/", {"tree": json.dumps(tree)}, **H)
    assert r.status_code == 200, r.content
    assert profile_tree(p)["privileges"] == {"ACCOUNTING/journaux": ["print", "read"]} or \
        sorted(profile_tree(p)["privileges"]["ACCOUNTING/journaux"]) == ["print", "read"]
    assert AuditEvent.objects.filter(function="privileges_change", object_id=str(p.pk)).exists()


def test_profile_in_use_not_deletable(admin_client):
    p = Profile.objects.get(name="GUICHET")
    assert admin_client.post(f"/securite/profils/{p.pk}/supprimer/", **H).status_code == 400
