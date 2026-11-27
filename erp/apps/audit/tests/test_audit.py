from apps.audit.models import AuditEvent
from apps.audit.services import emit, sanitize
from conftest import H


def test_sanitize():
    out = sanitize({"password": "x", "nested": {"licence_key": "k", "ok": 1}, "list": [{"token": "t"}]})
    assert out == {"password": "***", "nested": {"licence_key": "***", "ok": 1}, "list": [{"token": "***"}]}


def test_trigger_controls_other_modules(seeded):
    assert emit("HRPAYROLL", "salaires", "create", company=seeded, label="x") is not None
    assert emit("HRPAYROLL", "attributions", "attrib", company=seeded) is None   # déclencheur inactif
    assert emit("HRPAYROLL", "inconnu", "create", company=seeded) is None
    assert emit("ADMIN", "nimporte", "quoi", company=seeded) is not None          # ADMIN toujours tracé


def test_append_only(seeded):
    ev = emit("ADMIN", "x", "y", company=seeded)
    import pytest
    with pytest.raises(RuntimeError):
        ev.label = "z"
        ev.save()
    with pytest.raises(RuntimeError):
        ev.delete()


def test_history_filters_and_export(admin_client):
    r = admin_client.get("/surveillance/historique/?user=admin&st=SUCCESS&q=Connexion")
    assert r.status_code == 200 and "Connexion · admin" in r.content.decode()
    r = admin_client.get("/surveillance/historique/export.csv")
    assert r.status_code == 200 and "Libellé" in r.content.decode("utf-8-sig")


def test_trigger_unique_and_functions_required(admin_client):
    r = admin_client.post("/surveillance/declencheurs/nouveau/", {"module_code": "HRPAYROLL", "action": "salaires",
                                                                  "functions": ["create"], "label": "x", "status": "ACTIVE",
                                                                  "replication": "NONE"}, **H)
    assert r.status_code == 422 and "existe déjà" in r.content.decode()
    r = admin_client.post("/surveillance/declencheurs/nouveau/", {"module_code": "HRPAYROLL", "action": "neuf",
                                                                  "label": "x", "status": "ACTIVE", "replication": "NONE"}, **H)
    assert "Cochez au moins une fonction" in r.content.decode()
