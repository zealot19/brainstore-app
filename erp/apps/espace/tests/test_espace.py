from apps.espace.models import Contact, Task
from apps.messagerie.models import InternalRecipient
from conftest import H, login


def test_contact_requires_channel_and_privacy(admin_client, seeded):
    from django.test import Client
    client = Client()
    r = admin_client.post("/moi/contacts/nouveau/", {"scope": "PRIVATE", "last_name": "test"}, **H)
    assert r.status_code == 422 and "au moins un e-mail" in r.content.decode()
    r = admin_client.post("/moi/contacts/nouveau/", {"scope": "PRIVATE", "last_name": "test", "work_phone": "690000001"}, **H)
    assert r.status_code == 200 and Contact.objects.get(last_name="TEST").scope == "PRIVATE"
    login(client, "samsam")
    html = client.get("/moi/contacts/?per=50").content.decode()
    assert "TEST" not in html and "MASSOU" in html
    pub = Contact.objects.get(last_name="MASSOU")
    assert client.post(f"/moi/contacts/{pub.pk}/supprimer/", **H).status_code == 403


def test_internal_message_and_task(admin_client, seeded):
    r = admin_client.post("/moi/messagerie/envoyer/", {"internal": "on", "to": "samsam", "subject": "Bonjour", "body": "Test"}, **H)
    assert r.status_code == 200
    assert InternalRecipient.objects.filter(user__username="samsam", message__subject="Bonjour").exists()
    r = admin_client.post("/moi/messagerie/envoyer/", {"internal": "on", "to": "", "body": "x"}, **H)
    assert r.status_code == 400
    r = admin_client.post("/moi/calendrier/nouvelle/", {"title": "", "priority": 3, "due_date": "2026-11-30"}, **H)
    assert "Le titre est requis" in r.content.decode()
    r = admin_client.post("/moi/calendrier/nouvelle/", {"title": "Revue", "priority": 4, "due_date": "2026-11-30",
                                                        "due_time": "10:00"}, **H)
    t = Task.objects.get(title="Revue")
    admin_client.post(f"/moi/calendrier/{t.pk}/done/", **H)
    t.refresh_from_db()
    assert t.status == "DONE"
    assert admin_client.get("/moi/calendrier/?y=2026&m=11&day=2026-11-30").status_code == 200


def test_public_contact_needs_the_public_contacts_right(admin_client):
    """QA DEF-19: sharing a contact company-wide needs ADMIN.contacts.manage; private contacts stay open to all."""
    from django.test import Client
    from apps.espace.models import Contact
    from apps.iam.models import User
    from apps.iam.services.privileges import has_priv
    from conftest import login
    agent = Client()
    assert login(agent, "samsam").status_code == 302
    assert not has_priv(User.objects.get(username="samsam"), "ADMIN.contacts.manage")
    form = agent.get("/moi/contacts/nouveau/", **H).content.decode()
    assert 'data-v="PUBLIC"' not in form and 'data-v="PRIVATE"' in form
    r = agent.post("/moi/contacts/nouveau/", {"scope": "PUBLIC", "last_name": "Fournisseur", "work_phone": "690000011"}, **H)
    assert r.status_code == 422  # PUBLIC is not offered to this user; the server refuses a forged choice
    assert not Contact.objects.filter(last_name="FOURNISSEUR").exists()
    assert agent.post("/moi/contacts/nouveau/", {"scope": "PRIVATE", "last_name": "Perso", "work_phone": "690000012"}, **H).status_code == 200
    assert admin_client.post("/moi/contacts/nouveau/", {"scope": "PUBLIC", "last_name": "Partage", "work_phone": "690000013"}, **H).status_code == 200
    assert Contact.objects.get(last_name="PARTAGE").scope == Contact.PUBLIC


def test_internal_message_attachment_reaches_recipient_only(admin_client):
    """QA DEF-24: an attached file is kept, the recipient can download it, others cannot."""
    from django.core.files.uploadedfile import SimpleUploadedFile
    from django.test import Client
    from apps.messagerie.models import InternalMessage
    from conftest import login
    note = SimpleUploadedFile("note.txt", b"contenu de test", content_type="text/plain")
    r = admin_client.post("/moi/messagerie/envoyer/", {"internal": "on", "to": "samsam", "subject": "PJ",
                                                       "body": "Voir fichier", "files": note}, **H)
    assert r.status_code == 200
    m = InternalMessage.objects.get(subject="PJ")
    a = m.attachments.get()
    assert a.file_name == "note.txt"
    url = f"/moi/messagerie/piece/{a.pk}/"
    recipient = Client(); assert login(recipient, "samsam").status_code == 302
    page = recipient.get(f"/moi/messagerie/?folder=INTERNAL&m=i{m.pk}").content.decode()
    assert url in page
    assert b"".join(recipient.get(url).streaming_content) == b"contenu de test"
    other = Client(); assert login(other, "bkhinale").status_code == 302
    assert other.get(url).status_code == 404
    big = SimpleUploadedFile("big.bin", b"0" * (10 * 1024 * 1024 + 1))
    r = admin_client.post("/moi/messagerie/envoyer/", {"internal": "on", "to": "samsam", "subject": "Trop gros",
                                                       "files": big}, **H)
    assert r.status_code == 400 and not InternalMessage.objects.filter(subject="Trop gros").exists()
