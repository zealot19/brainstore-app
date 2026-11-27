"""Modèles de documents : rendu sandboxé, résolution, versions."""
import pytest

from apps.core.errors import BusinessError
from apps.core.models import Branch
from apps.documents import services
from apps.documents.models import DocumentTemplate
from apps.iam.models import User
from conftest import H


def test_render_resolution_and_sandbox(seeded):
    admin = User.objects.get(username="admin")
    yde = Branch.objects.get(code="YDE")
    t, html = services.render(seeded, "CONTRAT", "<p>Corps</p>", branch=yde, user=admin)
    assert t.branch == yde and "Transport Express Cameroun SA" in html and "<p>Corps</p>" in html
    tpl = DocumentTemplate.objects.get(doc_type="BULLETIN")
    out = services.render_source("{{ ''.__class__.__mro__ }}<script>x</script>{{ x }}", {}, preview=True)
    assert "<script>" not in out


def test_syntax_error_and_versioning(admin_client):
    t = DocumentTemplate.objects.get(doc_type="FACTURE")
    r = admin_client.post(f"/configuration/modeles/{t.pk}/fichier/", {"source": "{% if %}"}, **H)
    assert r.status_code == 400 and "ligne" in r.content.decode()
    r = admin_client.post(f"/configuration/modeles/{t.pk}/fichier/", {"source": "<h1>{{entreprise.sigle}}</h1>"}, **H)
    assert r.status_code == 200
    t.refresh_from_db()
    assert t.current_version == 2 and t.versions.count() == 2
    r = admin_client.post(f"/configuration/modeles/{t.pk}/rendu/", {"source": "{{ entreprise.sigle }} {{ inconnu }}"})
    assert "TEC" in r.content.decode() and "<mark>" in r.content.decode()


def test_header_in_use_not_deletable(admin_client):
    head = DocumentTemplate.objects.get(doc_type="ENTETE")
    assert admin_client.post(f"/configuration/modeles/{head.pk}/supprimer/", **H).status_code == 400
