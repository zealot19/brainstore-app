"""Chaque écran G-Booking s'affiche (liste, nouveau, détail) pour l'administrateur."""
import pytest
from django.urls import reverse

from conftest import H
from tests_support.booking import setup_booking


@pytest.fixture
def bk(seeded, admin_client):
    return setup_booking(seeded)


def test_all_menu_pages_render(bk, admin_client):
    from apps.ui.registry import ENTRIES
    pages = [e for e in ENTRIES if e.module == "BOOKING"]
    assert len(pages) > 40
    for e in pages:
        r = admin_client.get(e.url)
        assert r.status_code == 200, (e.id, r.status_code, r.content[:300])


def test_crud_sheets_render(bk, admin_client):
    from config.urls import SCREENS
    for s in SCREENS:
        if s.module != "BOOKING":
            continue
        if s.can_create:
            r = admin_client.get(reverse(f"{s.id}-new"), **H)
            assert r.status_code == 200, (s.id, "new", r.content[:400])
        from types import SimpleNamespace
        rq = SimpleNamespace(company=bk["admin"].company, user=bk["admin"], GET={}, branch=bk["branch"])
        obj = s.get_queryset(rq).first()
        if obj is not None:
            r = admin_client.get(reverse(f"{s.id}-detail", args=[obj.pk]), **H)
            assert r.status_code == 200, (s.id, "detail", r.content[:400])
            if s.can_edit:
                r = admin_client.get(reverse(f"{s.id}-edit", args=[obj.pk]), **H)
                assert r.status_code == 200, (s.id, "edit", r.content[:400])


def test_trip_sheets_render(bk, admin_client):
    t = bk["trip"]
    for name in ("ledger", "manifest", "seats", "transfer", "latecomers"):
        r = admin_client.get(reverse(f"bk-voyages-{name}", args=[t.pk]), **H)
        assert r.status_code == 200, (name, r.content[:400])
    r = admin_client.get(reverse("bk-planning-generate"), **H)
    assert r.status_code == 200
    r = admin_client.get(reverse("bk-partenaires-statement", args=[bk["partner"].pk]), **H)
    assert r.status_code == 200
