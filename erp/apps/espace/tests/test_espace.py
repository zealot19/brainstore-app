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
