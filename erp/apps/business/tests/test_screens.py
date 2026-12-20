"""G-Business — écrans : chaque liste, éditeur, fiche, état et page s'affiche ; éditeur, règlement et point de vente
fonctionnent par HTTP ; droits refusés sans privilège."""
import re

import pytest
from django.test import Client
from django.urls import reverse
from django.utils import timezone

from apps.business import documents as DOC
from apps.business import payments as PAY
from apps.business.docscreens import SCREENS as DOCS
from apps.business.models import Document, Settlement
from apps.business.reports import REPORTS
from apps.business.screens import SCREENS as REFS
from conftest import H, login
from tests_support.business import setup_business


@pytest.fixture
def biz(seeded):
    b = setup_business(seeded)
    c, u = seeded, b["admin"]
    h = DOC.defaults(c, "SALE", "INVOICE", b["customer"])
    h.update(branch=b["branch"], partner=b["customer"])
    b["inv"] = DOC.save_document(c, u, None, "SALE", "INVOICE", h, [{"ref": "FH-YUT", "qty": 1, "unit_price": 14500, "rate": 0}])
    b["set"] = PAY.create_settlement(c, u, "SALE", {"partner": b["customer"], "mode": "CASH", "treasury": b["desk"], "amount": 5000},
                                     [(b["inv"], 5000)])
    return b


def test_every_screen_renders(biz, admin_client):
    for s in REFS + DOCS:
        r = admin_client.get(reverse(f"{s.id}-list"))
        assert r.status_code == 200, (s.id, r.status_code)
        if s.can_create:
            r = admin_client.get(reverse(f"{s.id}-new"), **H)
            assert r.status_code == 200, (s.id, "new", r.status_code)
        obj = s.get_queryset(type("R", (), {"company": biz["admin"].company, "user": biz["admin"], "GET": {}})()).first()
        if obj is not None:
            r = admin_client.get(reverse(f"{s.id}-detail", args=[obj.pk]), **H)
            assert r.status_code == 200, (s.id, "detail", r.status_code)
    for k, _t, _d in REPORTS:
        r = admin_client.get(reverse("business:report", args=[k]) + f"?go=1&tresor={biz['bank'].pk}")
        assert r.status_code == 200, (k, r.status_code)
    for u in ("business:dashboard", "business:settings", "business:pos"):
        assert admin_client.get(reverse(u)).status_code == 200, u
    for u in ("business:stock_in", "business:stock_out", "business:stock_transform", "business:stock_count"):
        assert admin_client.get(reverse(u), **H).status_code == 200, u
    inv = biz["inv"]
    for u in (reverse("biz-vente-facture-print", args=[inv.pk]), reverse("business:ticket", args=[inv.pk]),
              reverse("biz-regl-vente-print", args=[biz["set"].pk]), reverse("biz-articles-sheet", args=[biz["filter"].pk])):
        assert admin_client.get(u).status_code == 200, u
    for u in (reverse("biz-articles-ranges", args=[biz["filter"].pk]), reverse("biz-caisses-count", args=[biz["desk"].pk]),
              reverse("biz-regl-vente-new") + f"?doc={inv.pk}", reverse("biz-abo-temporaires-generate")):
        assert admin_client.get(u, **H).status_code == 200, u


def test_editor_conversion_settlement_and_pos_over_http(biz, admin_client):
    c = biz["admin"].company
    data = {"branch": str(biz["branch"].pk), "partner": str(biz["customer"].pk), "date": timezone.localdate().isoformat(),
            "vat_rate": "19.25", "precompte_rate": "1", "discount_type": "PERCENT", "discount": "0", "excise_rate": "0",
            "abatement_rate": "10", "ref": ["FH-YUT", "LOC-70"], "lbl": ["", ""], "qty": ["2", "1"], "pu": ["14500", "350000"],
            "rate": ["", ""], "src": ["", ""]}
    r = admin_client.post(reverse("biz-vente-devis-new"), data, **H)
    assert r.status_code == 200 and "redirect" in r.json(), r.content[:500]
    q = Document.objects.get(company=c, kind="QUOTE")
    assert q.total_ttc == 455748  # annexe C
    r = admin_client.post(reverse("biz-vente-devis-convert", args=[q.pk, "ORDER"]), **H)
    assert r.json()["sheet"].endswith(f"?source={q.pk}")
    r = admin_client.get(r.json()["sheet"], **H)
    assert r.status_code == 200 and "depuis " + q.number in r.content.decode()
    data["pu"] = ["10000", "350000"]  # sous le prix minimal (12 000)
    r = admin_client.post(reverse("biz-vente-facture-new"), data, **H)
    assert r.status_code == 422 and "minimum" in r.content.decode()
    r = admin_client.post(reverse("biz-regl-vente-new"), {"partner": str(biz["customer"].pk), "kind": "INVOICES", "mode": "TRANSFER",
                                                          "date": timezone.localdate().isoformat(), "treasury": str(biz["bank"].pk),
                                                          "amount": "1000", "doc": [str(biz["inv"].pk)], "alloc": ["1000"]}, **H)
    assert r.status_code == 200 and "redirect" in r.json(), r.content[:500]
    assert Settlement.objects.filter(company=c, amount=1000).exists()
    r = admin_client.post(reverse("business:pos_sale"), {"desk": str(biz["desk"].pk), "customer": "", "mode": "CASH",
                                                         "ref": ["FH-YUT"], "qty": ["1"], "received": "20000", "_request_key":"http-pos-checkout-01"}, **H)
    assert r.status_code == 200 and "ticket=" in r.json()["redirect"], r.content[:500]


def test_permissions(biz):
    cl = Client()
    assert login(cl, "nourouddine").status_code == 302  # chef d'agence : aucun droit commercial
    assert cl.get(reverse("biz-vente-facture-list")).status_code == 403
    assert cl.get(reverse("business:pos")).status_code == 403
