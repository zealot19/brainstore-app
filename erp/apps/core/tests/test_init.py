from django.core.management import call_command

from apps.audit.models import AuditTrigger
from apps.core.models import Branch, Company
from apps.iam.models import Profile, User
from apps.messagerie.models import MailServer
from apps.plateforme.models import InstalledModule


def test_init_creates_only_essentials(db, client):
    call_command("init_erp", "--no-input", "--company-code", "acme", "--company-name", "Acme SA",
                 "--branch-city", "Yaoundé", "--admin-email", "it@acme.cm", "--admin-password", "Solide#2026", verbosity=0)
    assert Company.objects.get().code == "ACME"
    assert Branch.objects.count() == 1 and User.objects.count() == 1 and Profile.objects.count() == 1
    assert list(InstalledModule.objects.values_list("code", flat=True)) == ["ADMIN"]
    assert not MailServer.objects.exists() and not AuditTrigger.objects.exists()
    admin = User.objects.get()
    assert admin.is_superuser and admin.has_priv("ADMIN.utilisateurs.create") and not admin.must_change_password
    assert client.post("/connexion/", {"username": "admin", "password": "Solide#2026"}).status_code == 302
    for url in ("/administration/", "/securite/utilisateurs/", "/configuration/modeles/", "/securite/sauvegardes/",
                "/surveillance/historique/", "/moi/messagerie/", "/moi/calendrier/", "/moi/contacts/"):
        assert client.get(url).status_code == 200, url


def test_generated_password_forces_change(db):
    call_command("init_erp", "--no-input", "--company-code", "x", "--company-name", "X", "--branch-city", "Douala",
                 "--admin-email", "a@x.cm", verbosity=0)
    assert User.objects.get().must_change_password
