"""Régressions du rapport QA du 26/11/2026 (BUG-01 à BUG-06)."""
import json
from pathlib import Path

from django.utils import timezone

from apps.audit.models import AuditTrigger
from apps.messagerie.models import InternalMessage
from apps.plateforme.services.backups import run_backup
from conftest import H

UI_JS = Path(__file__).resolve().parents[1] / "static" / "ui" / "ui.js"


def test_bug01_form_url_not_read_from_form_action_property():
    js = UI_JS.read_text()
    assert "E.post(f.action" not in js and 'f.getAttribute("action")' in js


def test_bug01_trigger_creation_with_action_field(admin_client):
    r = admin_client.post("/surveillance/declencheurs/nouveau/", {
        "module_code": "ADMIN", "action": "qa_test", "functions": ["create", "edit", "delete"],
        "label": "QA Test Trigger", "status": "ACTIVE", "replication": "NONE"}, **H)
    assert r.status_code == 200 and "redirect" in json.loads(r.content)
    assert AuditTrigger.objects.filter(action="qa_test").exists()


def test_bug02_draft_resume_and_replace(admin_client, seeded):
    admin_client.post("/moi/messagerie/envoyer/", {"internal": "on", "to": "", "subject": "QA Test Draft",
                                                   "body": "QA end-to-end draft.", "draft": "1"}, **H)
    d = InternalMessage.objects.get(subject="QA Test Draft", is_draft=True)
    html = admin_client.get(f"/moi/messagerie/?folder=DRAFTS").content.decode()
    assert f"compose=1&amp;draft=i{d.pk}" in html or f"compose=1&draft=i{d.pk}" in html
    html = admin_client.get(f"/moi/messagerie/?folder=DRAFTS&compose=1&draft=i{d.pk}").content.decode()
    assert "QA end-to-end draft." in html and f'name="draft_id" value="i{d.pk}"' in html
    html = admin_client.get(f"/moi/messagerie/?folder=DRAFTS&m=i{d.pk}").content.decode()
    assert "Reprendre le brouillon" in html
    r = admin_client.post("/moi/messagerie/envoyer/", {"internal": "on", "to": "samsam", "subject": "QA Test Draft",
                                                       "body": "Terminé", "draft_id": f"i{d.pk}"}, **H)
    assert r.status_code == 200
    assert not InternalMessage.objects.filter(pk=d.pk).exists()
    assert InternalMessage.objects.filter(subject="QA Test Draft", is_draft=False).exists()


def test_bug03_list_state_kept_after_save():
    js = UI_JS.read_text()
    assert "keepListState(d.redirect)" in js


def test_bug04_backup_label_in_local_time(seeded):
    b = run_backup(seeded, "ADMIN")
    assert timezone.localtime(b.started_at).strftime("%d/%m/%Y %H:%M") in str(b)


def test_bug05_validation_messages_in_french(admin_client):
    for url, data in [("/configuration/devises/nouveau/", {}), ("/configuration/agences/nouveau/", {}),
                      ("/messagerie/comptes/nouveau/", {}),
                      ("/moi/contacts/nouveau/", {"scope": "PUBLIC", "last_name": "X", "personal_email": "not-an-email"})]:
        r = admin_client.post(url, data, HTTP_ACCEPT_LANGUAGE="en-US,en;q=0.9", **H)
        html = r.content.decode()
        assert "This field is required" not in html and "Enter a valid" not in html, url
    r = admin_client.post("/configuration/devises/nouveau/", {}, HTTP_ACCEPT_LANGUAGE="en", **H)
    assert "Ce champ est requis" in r.content.decode()


def test_bug06_rate_marked_required(admin_client):
    html = admin_client.get("/configuration/devises/nouveau/", **H).content.decode()
    i = html.index('for="f-rate"')
    assert '<span class="req">*</span>' in html[i:i + 120]
    assert 'data-show-if="is_local="' in html
