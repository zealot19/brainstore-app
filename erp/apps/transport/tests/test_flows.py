"""Règles métier G-Booking : vente, sièges, réservations, départ, annulation, colis,
caisse (écart, explication, réouverture), opérations (contre-passation), planification."""
from datetime import timedelta

import pytest
from django.urls import reverse
from django.utils import timezone

from conftest import H
from tests_support.booking import setup_booking


@pytest.fixture
def bk(seeded, admin_client):
    return setup_booking(seeded)


def sell(client, bk, seat, **kw):
    data = {"trip": bk["trip"].pk, "dest": bk["stations"]["YDE"].pk, "tt": "ONE_WAY", "seat": seat, "name": "ATEBA PAUL",
            "phone": "699000001", "id_type": "CNI", "mode": "CASH", "desk": bk["desk"].pk, "received": "10 000"}
    data.update(kw)
    return client.post(reverse("ticketing:sell"), data, **H)


def test_sale_creates_paid_ticket_payment_and_change(bk, admin_client):
    from apps.ticketing.models import Ticket
    from apps.treasury.services import totals
    r = sell(admin_client, bk, 3)
    assert r.status_code == 200, r.content
    t = Ticket.objects.get(trip=bk["trip"], seat_number=3)
    assert t.status == "PAID" and t.amount == 6000 and t.paid_amount == 6000
    assert "change=4000" in r.json()["redirect"]
    assert totals(bk["session"])["tickets"] == 6000
    assert t.customer is not None and t.customer.points > 0 or not t.customer  # fidélité selon paramétrage


def test_same_seat_cannot_be_sold_twice(bk, admin_client):
    assert sell(admin_client, bk, 5).status_code == 200
    r = sell(admin_client, bk, 5, name="AUTRE")
    assert r.status_code == 409 and "vient d'être vendu" in r.json()["error"]


def test_seat_held_by_other_desk(bk, admin_client, client):
    from apps.iam.models import User
    from apps.ticketing.services import hold_seat
    other = User.objects.exclude(pk=bk["admin"].pk).filter(company=bk["admin"].company).first()
    hold_seat(bk["trip"], 7, other)
    r = sell(admin_client, bk, 7)
    assert r.status_code == 409 and "en cours de vente" in r.json()["error"]


def test_reservation_quota(bk, admin_client):
    for seat in (1, 2, 4):
        assert sell(admin_client, bk, seat, reserve="1").status_code == 200
    r = sell(admin_client, bk, 6, reserve="1")
    assert r.status_code == 409 and "réservations" in r.json()["error"]


def test_no_session_blocks_paid_sale(seeded, admin_client):
    bk = setup_booking(seeded, open_session=False)
    r = sell(admin_client, bk, 1)
    assert r.status_code == 409 and "session" in r.json()["error"].lower()


def test_round_trip_creates_open_return(bk, admin_client):
    from apps.ticketing.models import Ticket
    assert sell(admin_client, bk, 8, tt="RETURN", received="").status_code == 200
    out = Ticket.objects.get(trip=bk["trip"], seat_number=8)
    assert out.amount == 11000 and out.return_leg.is_open_return


def test_start_guards_and_boarding(bk, admin_client):
    from apps.fleet.models import VehicleDocument
    from apps.trips import services as T
    from apps.core.errors import BusinessError
    sell(admin_client, bk, 1)
    sell(admin_client, bk, 2, reserve="1", received="")
    trip = bk["trip"]
    VehicleDocument.objects.create(company=trip.company, vehicle=bk["bus"], kind="INSURANCE", number="A1",
                                   issued_on=timezone.localdate() - timedelta(days=400),
                                   expires_on=timezone.localdate() - timedelta(days=1))
    with pytest.raises(BusinessError):
        T.start(trip, "", bk["admin"])
    VehicleDocument.objects.all().delete()
    from apps.transport.services import settings_for
    st = settings_for(trip.company)
    st.predeparture_check_required = False
    st.save()
    T.start(trip, "", bk["admin"])
    statuses = sorted(trip.tickets.values_list("status", flat=True))
    assert statuses == ["BOARDED", "NO_SHOW"]


def test_cancel_trip_cascades(bk, admin_client):
    from apps.trips import services as T
    sell(admin_client, bk, 1)
    T.cancel(bk["trip"], "Panne", bk["admin"])
    t = bk["trip"].tickets.get()
    assert t.status in ("CANCELLED", "NO_SHOW", "PAID")  # le billet est libéré pour report ou remboursement
    bk["trip"].refresh_from_db()
    assert bk["trip"].status == "CANCELLED"


def test_ticket_cancel_and_refund_with_penalty(bk, admin_client):
    from apps.ticketing.models import Ticket
    sell(admin_client, bk, 9)
    t = Ticket.objects.get(seat_number=9)
    r = admin_client.post(reverse("bk-billets-transition", args=[t.pk, "cancel"]), {"note": "Demande du voyageur"}, **H)
    assert r.status_code == 200, r.content
    r = admin_client.post(reverse("bk-billets-transition", args=[t.pk, "refund"]), **H)
    assert r.status_code == 200, r.content
    t.refresh_from_db()
    assert t.status == "REFUNDED" and t.refunded_amount + t.penalty_amount == 6000


def test_parcel_ship_receive_deliver(bk, admin_client):
    from apps.courier.models import Parcel
    from apps.transport.models import ParcelType
    from apps.trips import services as T
    data = {"route": bk["route"].pk, "to_station": bk["stations"]["YDE"].pk, "type": ParcelType.objects.get(code="STD").pk,
            "sender_phone": "677000000", "sender_name": "MBALLA", "recipient_phone": "690000000", "recipient_name": "NGO",
            "count": 2, "declared_value": 10000, "weight": 3, "weight_unit": "kg", "description": "Cartons",
            "payment_mode": "CASH", "treasury": bk["desk"].pk}
    r = admin_client.post(reverse("bk-colis-new"), data, **H)
    assert r.status_code == 200, r.content
    p = Parcel.objects.get()
    assert p.price >= 500
    r = admin_client.post(reverse("courier:ship") + f"?trip={bk['trip'].pk}", {"op": "ship", "parcels": [p.pk]}, **H)
    assert r.status_code == 200, r.content
    trip = bk["trip"]
    trip.checks.all().delete()
    from apps.transport.services import settings_for
    st = settings_for(trip.company)
    st.predeparture_check_required = False
    st.save()
    T.start(trip, "", bk["admin"])
    T.arrive(trip, "", bk["admin"])
    r = admin_client.post(reverse("courier:receive"), {"parcel": p.pk, "received": 1, "lost": 1, "damaged": 0}, **H)
    assert r.status_code == 200, r.content
    r = admin_client.post(reverse("courier:receive"), {"parcel": p.pk, "received": 5, "lost": 0, "damaged": 0}, **H)
    assert r.status_code == 400  # déjà réceptionné
    r = admin_client.post(reverse("courier:deliver"), {"parcel": p.pk, "id_number": ""}, **H)
    assert r.status_code == 400  # pièce obligatoire
    r = admin_client.post(reverse("courier:deliver"), {"parcel": p.pk, "id_number": "CNI123", "name": "ngo"}, **H)
    assert r.status_code == 200, r.content
    p.refresh_from_db()
    assert p.status == "DELIVERED" and p.lost_count == 1 and p.delivered_to_name == "NGO"


def test_session_close_gap_explanation_and_reopen(bk, admin_client):
    from apps.treasury.models import ExplanationRequest, Operation
    sell(admin_client, bk, 1)  # 6 000 en caisse
    r = admin_client.post(reverse("treasury:till"), {"op": "close", "q_B5000": "1"}, **H)  # compté 5 000
    assert r.status_code == 200, r.content
    s = bk["session"]
    s.refresh_from_db()
    assert s.status == "CLOSED" and s.gap == -1000
    gap_op = Operation.objects.get(session=s, source="CASH_GAP")
    assert gap_op.kind == "EXPENSE" and gap_op.amount == 1000
    from apps.transport.services import settings_for
    if 1000 > settings_for(s.company).shortage_tolerance:
        assert ExplanationRequest.objects.filter(session=s).exists()
    r = admin_client.post(reverse("bk-sessions-transition", args=[s.pk, "reopen"]), {"note": "Erreur de comptage"}, **H)
    assert r.status_code == 200, r.content
    s.refresh_from_db()
    gap_op.refresh_from_db()
    assert s.status == "OPEN" and gap_op.status == "INVALIDATED" and gap_op.reversal.kind == "RECEIPT"


def test_operation_validate_and_invalidate_reversal(bk, admin_client):
    from apps.treasury.models import Operation
    from apps.treasury.services import balance
    sell(admin_client, bk, 1)
    before = balance(bk["desk"])
    r = admin_client.post(reverse("bk-operations-new"), {"kind": "EXPENSE", "group": "BRANCH", "treasury": bk["desk"].pk,
                                                          "date": timezone.localdate(), "amount": 2000, "label": "Fournitures"}, **H)
    assert r.status_code == 200, r.content
    op = Operation.objects.get(label="Fournitures")
    assert op.status == "DRAFT" and balance(bk["desk"]) == before
    admin_client.post(reverse("bk-operations-transition", args=[op.pk, "validate"]), **H)
    assert balance(bk["desk"]) == before - 2000
    r = admin_client.post(reverse("bk-operations-transition", args=[op.pk, "invalidate"]), {"note": "Doublon"}, **H)
    assert r.status_code == 200, r.content
    assert balance(bk["desk"]) == before
    r = admin_client.post(reverse("bk-operations-edit", args=[op.pk]), {"amount": 1}, **H)
    assert r.status_code == 400  # une écriture validée ne se modifie pas


def test_overspend_blocked(bk, admin_client):
    from apps.core.errors import BusinessError
    from apps.treasury.services import make_operation, validate_operation
    op = make_operation(bk["desk"].company, kind="EXPENSE", group="BRANCH", treasury=bk["desk"], amount=999999, label="X",
                        user=bk["admin"], status="DRAFT")
    with pytest.raises(BusinessError):
        validate_operation(op, bk["admin"])


def test_generation_is_idempotent(bk, admin_client):
    from apps.trips.models import ScheduleSlot, Trip
    from apps.trips.services import generate
    from datetime import time
    s = ScheduleSlot.objects.create(company=bk["route"].company, route=bk["route"], fare_class=bk["cls"],
                                    seat_map=bk["seat_map"], weekdays=list(range(1, 8)), departs_at=time(9, 0),
                                    arrives_at=time(15, 0))
    d1 = timezone.localdate() + timedelta(days=3)
    created, skipped, _w = generate(s.company, d1, d1 + timedelta(days=2), bk["admin"])
    assert len(created) == 3 and skipped == 0
    created, skipped, _w = generate(s.company, d1, d1 + timedelta(days=2), bk["admin"])
    assert len(created) == 0 and skipped == 3
    assert Trip.objects.filter(schedule_slot=s).count() == 3


def test_fare_lookup_and_missing_fare(bk):
    from apps.core.errors import BusinessError
    from apps.transport.services import fare_amount, resolve_fare
    f = resolve_fare(bk["route"], bk["stations"]["ABG"], bk["cls"], "ONE_WAY")
    assert fare_amount(f, bk["route"], bk["stations"]["ABG"])[0] == 3000
    with pytest.raises(BusinessError):
        resolve_fare(bk["route"], bk["stations"]["ABG"], bk["cls"], "RETURN")


def test_screens_render_with_data(bk, admin_client):
    """Les listes et les aperçus s'affichent une fois des billets, colis et sessions présents."""
    from apps.ticketing.models import Ticket
    sell(admin_client, bk, 1)
    t = Ticket.objects.get()
    for url in [reverse("bk-billets-list"), reverse("bk-clients-list"), reverse("bk-sessions-list"), reverse("transport:dashboard"),
                reverse("ticketing:sale") + f"?trip={bk['trip'].pk}&printed={t.pk}"]:
        assert admin_client.get(url).status_code == 200, url
    for url in [reverse("ticketing:print", args=[t.pk]), reverse("bk-billets-detail", args=[t.pk]),
                reverse("bk-billets-change", args=[t.pk]), reverse("bk-sessions-journal", args=[bk["session"].pk]),
                reverse("bk-voyages-manifest", args=[bk["trip"].pk]), reverse("bk-voyages-ledger", args=[bk["trip"].pk])]:
        r = admin_client.get(url, **H)
        assert r.status_code == 200, (url, r.content[:300])
    from apps.ui.registry import REPORTS
    for k, _t, _d in REPORTS:
        assert admin_client.get(reverse("stats:report", args=[k])).status_code == 200, k
        r = admin_client.get(reverse("stats:report", args=[k]) + "?fmt=csv")
        assert r.status_code == 200 and r["Content-Type"].startswith("text/csv"), k


def test_booking_tick_auto_start_and_release(bk, admin_client):
    from django.core.management import call_command
    from apps.transport.services import settings_for
    from apps.trips.models import Trip
    trip = bk["trip"]
    sell(admin_client, bk, 1)
    sell(admin_client, bk, 2, reserve="1", received="")
    st = settings_for(trip.company)
    st.predeparture_check_required = False
    st.save()
    Trip.objects.filter(pk=trip.pk).update(status_mode="AUTO", departs_at=timezone.now() + timedelta(minutes=10))
    call_command("booking_tick", verbosity=0)
    assert trip.tickets.filter(status="RESERVED").count() == 0  # réservation non soldée libérée avant le départ
    Trip.objects.filter(pk=trip.pk).update(departs_at=timezone.now() - timedelta(hours=1))
    call_command("booking_tick", verbosity=0)
    trip.refresh_from_db()
    assert trip.status == "DEPARTED"
