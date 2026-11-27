"""Chaque écran G-HR & Payroll s'affiche (pages, formulaires, fiches, aperçus) pour l'administrateur."""
from types import SimpleNamespace

import pytest
from django.urls import reverse

from conftest import H
from tests_support.hr import setup_hr


@pytest.fixture
def hr(seeded, admin_client):
    from apps.payroll.services import simulate
    d = setup_hr(seeded)
    simulate(seeded, "2026-11", d["admin"])
    return d


def test_all_menu_pages_render(hr, admin_client):
    from apps.ui.registry import ENTRIES
    pages = [e for e in ENTRIES if e.module == "HRPAYROLL"]
    assert len(pages) >= 38
    for e in pages:
        r = admin_client.get(e.url, follow=True)
        assert r.status_code == 200, (e.id, r.status_code, r.content[:400])


def test_crud_sheets_render(hr, admin_client):
    from config.urls import SCREENS
    rq = SimpleNamespace(company=hr["admin"].company, user=hr["admin"], GET={}, branch=hr["branch"])
    for s in SCREENS:
        if s.module != "HRPAYROLL":
            continue
        if s.can_create:
            r = admin_client.get(reverse(f"{s.id}-new"), **H)
            assert r.status_code == 200, (s.id, "new", r.content[:500])
        obj = s.get_queryset(rq).first()
        if obj is not None:
            for name in ("detail", "edit"):
                if name == "edit" and not s.can_edit:
                    continue
                r = admin_client.get(reverse(f"{s.id}-{name}", args=[obj.pk]), **H)
                assert r.status_code in (200, 400), (s.id, name, r.content[:500])


def test_special_sheets_render(hr, admin_client):
    from apps.hr.models import Rule, Scale, WorkSchedule
    from apps.payroll.models import Payslip
    c = hr["company"] if "company" in hr else hr["admin"].company
    ps = Payslip.objects.get(contract=hr["contract"])
    urls = [reverse("hr-emploidutemps-slots", args=[WorkSchedule.objects.filter(company=c).first().pk]),
            reverse("hr-baremes-brackets", args=[Scale.objects.get(company=c, code="IRPP").pk]),
            reverse("hr-reglementations-test", args=[Rule.objects.get(company=c, code="IRPP").pk]),
            reverse("hr-contrats-stop", args=[hr["contract"].pk]), reverse("payroll:payslip", args=[ps.pk]),
            reverse("payroll:simulate") + "?period=2026-11", reverse("hr-paiements-generate")]
    for u in urls:
        r = admin_client.get(u, **H)
        assert r.status_code == 200, (u, r.content[:500])
    for tab in ("apercu", "experiences", "etudes", "enfants", "documents", "historique"):
        r = admin_client.get(reverse("hr:dossier", args=[hr["person"].pk]) + f"?tab={tab}")
        assert r.status_code == 200, (tab, r.content[:400])
    for q in ("?mode=element", "?kind=PERMANENT", "?mode=personnel&kind=VARIABLE&period=2026-11"):
        assert admin_client.get(reverse("payroll:items") + q).status_code == 200
    assert admin_client.get(reverse("payroll:payslips_print") + "?period=2026-11").status_code == 200
    for k in ("presence", "paie", "depenses", "personnel", "dipe"):
        r = admin_client.get(reverse("payroll:report", args=[k]) + "?mois=11&annee=2026&grouper=agence&affichage=WEEK")
        assert r.status_code == 200, (k, r.content[:400])
        r = admin_client.get(reverse("payroll:report", args=[k]) + "?mois=11&annee=2026&fmt=csv")
        assert r.status_code == 200 and r["Content-Type"].startswith("text/csv"), k
    r = admin_client.get(reverse("payroll:report", args=["dipe"]) + "?mois=11&annee=2026&fmt=txt")
    assert r.status_code == 200 and b"TOTAL" in r.content
