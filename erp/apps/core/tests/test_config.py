"""Configuration : Paramétrage, Devises, Agences."""
import json

from apps.core.models import Branch, CompanySettings, Currency
from conftest import H


def test_settings_save_versions(admin_client):
    s = CompanySettings.objects.get()
    page = admin_client.get("/configuration/parametrage/")
    assert page.status_code == 200
    data = {f: getattr(s, f) or "" for f in ["name", "short_name", "legal_name", "business_activity", "share_capital",
                                             "rccm", "niu", "local_currency_code", "phone", "fax", "email", "website",
                                             "po_box", "address", "city", "country_code", "lock_after_minutes",
                                             "password_min_length", "password_expiry_days", "max_failed_logins",
                                             "max_concurrent_sessions", "default_language", "timezone", "date_format",
                                             "replication_server_name", "replication_url", "replication_site_code"]}
    data["lock_after_minutes"] = 15
    r = admin_client.post("/configuration/parametrage/", data)
    assert r.status_code == 302
    s.refresh_from_db()
    assert s.lock_after_minutes == 15 and s.versions.count() == 1
    data["niu"] = "123"
    r = admin_client.post("/configuration/parametrage/", data)
    assert r.status_code == 200 and "14 caractères" in r.content.decode()


def test_currency_rules(admin_client):
    r = admin_client.post("/configuration/devises/nouveau/", {"name": "Franc suisse", "code": "chf", "rate": "0"}, **H)
    assert r.status_code == 422 and "supérieur à 0" in r.content.decode()
    r = admin_client.post("/configuration/devises/nouveau/", {"name": "Franc suisse", "code": "chf", "rate": "700,5"}, **H)
    assert r.status_code in (200, 422)
    r = admin_client.post("/configuration/devises/nouveau/", {"name": "Franc suisse", "code": "chf", "rate": "700.5"}, **H)
    assert r.status_code == 200
    chf = Currency.objects.get(code="CHF")
    assert float(chf.rate) == 700.5
    r = admin_client.post("/configuration/devises/nouveau/", {"name": "Doublon", "code": "EUR", "rate": "1"}, **H)
    assert "existe déjà" in r.content.decode()
    xaf = Currency.objects.get(code="XAF")
    assert admin_client.post(f"/configuration/devises/{xaf.pk}/supprimer/", **H).status_code == 400
    # rate history
    r = admin_client.post(f"/configuration/devises/{chf.pk}/modifier/", {"name": "Franc suisse", "code": "CHF",
                                                                          "rate": "710", "_version": chf.version}, **H)
    assert r.status_code == 200 and chf.rates.count() == 2


def test_branch_close_open(admin_client):
    b = Branch.objects.get(code="BAF")
    r = admin_client.post(f"/configuration/agences/{b.pk}/etat/close/", **H)
    assert json.loads(r.content)["redirect"]
    b.refresh_from_db()
    assert b.status == Branch.INACTIVE
    assert admin_client.post(f"/configuration/agences/{b.pk}/supprimer/", **H).status_code == 400
    admin_client.post(f"/configuration/agences/{b.pk}/etat/open/", **H)
    b.refresh_from_db()
    assert b.status == Branch.ACTIVE
