"""Régressions du rapport QA Transport (27/11/2026) : TR-01 à TR-04."""
import pytest
from django.urls import reverse

from conftest import H
from tests_support.booking import setup_booking


def sell(client, bk, seat, **kw):
    data = {"trip": bk["trip"].pk, "dest": bk["stations"]["YDE"].pk, "tt": "ONE_WAY", "seat": seat, "name": "QA TEST PASSENGER",
            "id_type": "NONE", "mode": "CASH", "desk": "", "received": "5000"}
    data.update(kw)
    return client.post(reverse("ticketing:sell"), data, **H)


def test_tr01_no_desk_reservation_and_sale_never_500(seeded, admin_client):
    """Sans caisse ni session : la réservation sans avance passe, l'encaissement est refusé avec un message utile."""
    from apps.ticketing.models import Ticket
    bk = setup_booking(seeded, open_session=False)
    r = sell(admin_client, bk, 1, reserve="1", received="")
    assert r.status_code == 200, r.content
    assert Ticket.objects.get(trip=bk["trip"], seat_number=1).status == "RESERVED"
    r = sell(admin_client, bk, 2)
    assert r.status_code == 409 and "Ma caisse" in r.json()["error"]
    r = sell(admin_client, bk, 2, desk="pas-un-uuid")  # identifiant mal formé : refus propre, pas d'erreur 500
    assert r.status_code == 409
    r = sell(admin_client, bk, 2, trip="pas-un-uuid")
    assert r.status_code == 404
    r = sell(admin_client, bk, 2, desk=bk["desk"].pk)  # caisse affectée mais session fermée
    assert r.status_code == 409 and "Aucune session ouverte" in r.json()["error"]


def test_tr02_open_session_register_shows_live_balance(seeded, admin_client):
    bk = setup_booking(seeded)
    assert sell(admin_client, bk, 1, desk=bk["desk"].pk, received="6000").status_code == 200
    r = admin_client.get(reverse("bk-sessions-list"))
    assert r.status_code == 200
    import re
    six = re.compile(r"6\D{0,8}000")  # « 6 000 » quel que soit l'espace insécable rendu
    assert six.search(r.content.decode())  # théorique en direct = billet vendu (fond 0)
    r = admin_client.get(reverse("stats:report", args=["sessions"]))
    assert six.search(r.content.decode())


def test_tr03_delivery_fields_have_labels(seeded, admin_client):
    from apps.courier.models import Parcel
    from apps.transport.models import ParcelType
    bk = setup_booking(seeded)
    Parcel.objects.create(company=seeded, number="QA1", route=bk["route"], to_station=bk["stations"]["YDE"],
                          type=ParcelType.objects.get(code="STD"), sender_name="A", sender_phone="1", recipient_name="B",
                          recipient_phone="2", description="x", status="RECEIVED", received_count=1)
    html = admin_client.get(reverse("courier:deliver")).content.decode()
    for name in ("name", "id-number", "desk"):
        assert f'for="{name}-' in html and f'id="{name}-' in html, name


def test_tr04_conditional_required_markers(seeded, admin_client):
    setup_booking(seeded)
    html = admin_client.get(reverse("bk-personnels-new"), **H).content.decode()
    from html import unescape
    assert 'data-req-if="crew_type=' in html
    assert 'crew_type=&&role=DRIVER' in unescape(html)
    html = admin_client.get(reverse("bk-smslistes-new"), **H).content.decode()
    assert 'data-req-if="type=MANUAL"' in html
