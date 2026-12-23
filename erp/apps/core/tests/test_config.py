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



def test_settings_save_from_stale_copy_is_refused(admin_client):
    """Two copies of Paramétrage: B's save must not erase A's slogan (QA DEF-17)."""
    s = CompanySettings.objects.get()
    fields = ["name", "short_name", "legal_name", "business_activity", "share_capital", "rccm", "niu",
              "local_currency_code", "phone", "fax", "email", "website", "po_box", "address", "city", "country_code",
              "lock_after_minutes", "password_min_length", "password_expiry_days", "max_failed_logins",
              "max_concurrent_sessions", "default_language", "timezone", "date_format", "replication_server_name",
              "replication_url", "replication_site_code"]
    copy_a = {f: getattr(s, f) or "" for f in fields} | {"_version": s.version}
    copy_b = dict(copy_a)
    copy_a["slogan"] = "QA slogan A2"
    assert admin_client.post("/configuration/parametrage/", copy_a).status_code == 302
    copy_b["phone"] = "+237699000111"
    r = admin_client.post("/configuration/parametrage/", copy_b)
    assert r.status_code == 200 and "modifié entre-temps" in r.content.decode()
    s.refresh_from_db()
    assert s.slogan == "QA slogan A2" and s.phone != "+237699000111"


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


def test_currency_accepts_two_dated_rates(admin_client):
    """QA DEF-15 / ADM-002: each rate can carry its own effective date; the current rate follows the dates."""
    from datetime import date
    r = admin_client.post("/configuration/devises/nouveau/", {"name": "Euro test", "code": "eut", "rate": "650",
                                                              "valid_from": "2026-01-01"}, **H)
    assert r.status_code == 200
    eut = Currency.objects.get(code="EUT")
    data = {"name": "Euro test", "code": "EUT", "rate": "655.957", "valid_from": "2026-07-01", "_version": eut.version}
    assert admin_client.post(f"/configuration/devises/{eut.pk}/modifier/", data, **H).status_code == 200
    rates = list(eut.rates.order_by("valid_from").values_list("valid_from__date", "rate"))
    assert [(d, float(v)) for d, v in rates] == [(date(2026, 1, 1), 650.0), (date(2026, 7, 1), 655.957)]
    assert float(eut.rate) == 655.957
