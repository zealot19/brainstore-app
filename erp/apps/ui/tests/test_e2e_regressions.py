"""Régressions du rapport E2E du 01/12/2026 (F1–F23, A1)."""
import json
from datetime import date, timedelta
from decimal import Decimal

import pytest
from django.utils import timezone

from apps.business import documents as DOC
from apps.core.errors import BusinessError
from apps.ui import i18n
from apps.ui.forms import phone_ok
from conftest import H
from tests_support.business import setup_business


def test_phone_rule():
    for ok in ("690000001", "+237 6 90 00 00 01", "00237-690-000-001"):
        assert phone_ok(ok)
    for bad in ("abc", "12", "6900"):
        assert not phone_ok(bad)


def _rows(b):
    return [{"ref": b["filter"].ref, "qty": 2, "unit_price": 14500, "rate": 0}]


def _hdr(b, **kw):
    h = DOC.defaults(b["admin"].company, "SALE", "INVOICE", b["customer"])
    h.update(branch=b["branch"], partner=b["customer"], **kw)
    return h


@pytest.mark.parametrize("field, value", [("rebate_rate", -10), ("cash_discount_rate", 150), ("vat_rate", -1),
                                          ("transport_fee", -500)])
def test_f3_header_rates_and_amounts(seeded, field, value):
    b = setup_business(seeded)
    with pytest.raises(DOC.DocInvalid) as e:
        DOC.save_document(seeded, b["admin"], None, "SALE", "INVOICE", _hdr(b, **{field: Decimal(value)}), _rows(b))
    assert "100 %" in " ".join(e.value.errors) or "négative" in " ".join(e.value.errors)


def test_f4_discount_over_100_has_its_own_message(seeded):
    b = setup_business(seeded)
    with pytest.raises(DOC.DocInvalid) as e:
        DOC.save_document(seeded, b["admin"], None, "SALE", "INVOICE",
                          _hdr(b, discount_type="PERCENT", discount=Decimal(150)), _rows(b))
    assert any("Remise" in x and "100 %" in x for x in e.value.errors)


def test_f3_date_must_be_in_open_fiscal_year(seeded):
    from apps.accounting.models import FiscalYear
    b = setup_business(seeded)
    y = timezone.localdate().year
    FiscalYear.objects.create(company=seeded, year=y, start_date=date(y, 1, 1), end_date=date(y, 12, 31))
    with pytest.raises(DOC.DocInvalid) as e:
        DOC.save_document(seeded, b["admin"], None, "SALE", "INVOICE", _hdr(b, date=date(2020, 1, 1)), _rows(b))
    assert any("exercice" in x for x in e.value.errors)
    DOC.save_document(seeded, b["admin"], None, "SALE", "INVOICE", _hdr(b, date=timezone.localdate()), _rows(b))


def test_f2_leave_rejects_negative_days_and_allowance(admin_client, seeded):
    from tests_support.hr import setup_hr
    c = setup_hr(seeded)["contract"]
    r = admin_client.post("/rh/conges/nouveau/", {"contract": c.pk, "leave_type": "ANNUAL", "start_date": "2026-12-10",
                                                  "end_date": "2026-12-12", "days": "-3", "allowance": "-5000",
                                                  "pay_mode": "CASH"}, **H)
    assert r.status_code == 422 and "négative" in r.content.decode()


def test_f12_year_to_date_includes_current_payslip(seeded):
    from apps.payroll.models import Payslip
    from apps.payroll.services import simulate
    from apps.payroll.views import year_to_date
    from tests_support.hr import setup_hr
    hr = setup_hr(seeded)
    simulate(seeded, "2026-12", hr["admin"])  # décembre simulé, aucun mois validé
    ps = Payslip.objects.get(period__period="2026-12", contract=hr["contract"])
    assert year_to_date(ps) == {"g": ps.gross, "i": ps.irpp, "n": ps.net}


def test_f13_negative_and_grouped_numbers():
    t = i18n.catalog("en")
    assert t("-5 000") == "-5,000"
    assert t("Colis SIEGE00002/26 enregistré · 2 000 XAF") == "Parcel SIEGE00002/26 recorded · 2,000 XAF"


def test_partial_word_by_word_translation_refused():
    """E1/E17/E19 : un motif large ne remplace plus un mot au milieu d'un nom ou d'une phrase."""
    t = i18n.catalog("en")
    assert t("Caisse Nationale de Prévoyance Sociale") == "Caisse Nationale de Prévoyance Sociale"
    assert t("TVA facturée sur ventes") == "VAT invoiced on sales"
    assert t("Résultat net : bénéfice") == "Net result: profit"
    assert t("Mars", ("chart",)) == "Mar"


def test_f8_csv_export_follows_document_language():
    out = i18n.translate_csv("Origine;Mode;Nombre;Montant\r\nBillet;Espèces;3;15000\r\n", i18n.catalog("en"))
    assert out.splitlines()[0] == "Origin;Mode;Number;Amount" and out.splitlines()[1] == "Ticket;Cash;3;15000"


def test_f19_history_shows_labels():
    from apps.audit.templatetags.audit import object_label, screen_label, verb_label
    assert verb_label("login_failed") == "Échec de connexion" and verb_label("create") == "Création"
    assert screen_label("utilisateurs", "ADMIN") == "Utilisateurs"
    assert object_label("iam.user") == "Utilisateur"


def test_f20_import_targets_show_model_names(db):
    from apps.dataio.targets import table_label
    assert table_label("core_branch") == "Agences"


def test_a1_tax_levies_charge_6413():
    from apps.hr.seeds import CHARGE_ACCOUNT
    assert CHARGE_ACCOUNT["LEVY"] == "6413" and CHARGE_ACCOUNT["SOCIAL"] == "664"


def test_f9_batch_url_opened_directly_redirects(admin_client, seeded):
    from apps.payroll.services import simulate
    from tests_support.hr import setup_hr
    hr = setup_hr(seeded)
    run = simulate(seeded, "2026-12", hr["admin"])
    r = admin_client.get(f"/paie/salaires/lot/{run.pk}/")
    assert r.status_code == 302 and "open=" in r["Location"]


@pytest.mark.parametrize("url", ["/comptabilite/etats/balance/", "/commerce/statistiques/ventes/"])
def test_reports_redirect_anonymous_to_login(db, client, url):
    r = client.get(url)
    assert r.status_code == 302 and "/connexion/" in r["Location"]
