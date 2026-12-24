"""QA-LOCAL-20261223-B · DEF-LOCAL-B-011 (retour avant l'aller) et B-012 (réservation sans caisse)."""
from datetime import timedelta

import pytest

from apps.core.errors import BusinessError
from apps.ticketing import services as tickets
from apps.ticketing.models import Ticket
from apps.treasury.models import Payment
from apps.trips.models import Trip
from tests_support.booking import setup_booking


@pytest.fixture
def bk(seeded):
    return setup_booking(seeded)


def _trip_back(bk, departs_at):
    t = bk['trip']
    from apps.transport.models import Route
    back = Route.objects.filter(company=t.company, from_station=bk['stations']['YDE']).first() or Route.objects.create(
        company=t.company, code='YDE-BTA', label='Yaoundé → Bertoua', distance_km=345,
        from_station=bk['stations']['YDE'], to_station=bk['stations']['BTA'])
    return Trip.objects.create(company=t.company, branch=t.branch, number=f'R{departs_at:%d%H}', route=back,
                               fare_class=t.fare_class, seat_map=t.seat_map, seat_layout=t.seat_layout,
                               seats_count=t.seats_count, seats_on_sale=t.seats_on_sale, departs_at=departs_at,
                               arrives_at=departs_at + timedelta(hours=4))


def test_return_cannot_leave_before_the_outbound_arrives(bk):
    t = bk['trip']
    out = Ticket.objects.create(company=t.company, branch=bk['branch'], number='T-OUT', trip=t, seat_number=3,
                                passenger_name='P', route=t.route, from_station=t.route.from_station,
                                to_station=bk['stations']['YDE'], fare_class=t.fare_class, amount=10000,
                                paid_amount=10000, status=Ticket.PAID)
    back = Ticket.objects.create(company=t.company, branch=bk['branch'], number='T-BACK', trip=None, passenger_name='P',
                                 route=t.route, from_station=bk['stations']['YDE'], to_station=t.route.from_station,
                                 fare_class=t.fare_class, is_return_leg=True, return_of=out, status=Ticket.PAID)
    early = _trip_back(bk, t.arrives_at - timedelta(hours=1))
    late = _trip_back(bk, t.arrives_at + timedelta(hours=2))
    targets = tickets.return_targets(back)
    assert early not in targets
    with pytest.raises(BusinessError) as x:
        tickets.assign_return(back, early, bk['admin'])
    assert x.value.code == 'RETURN_BEFORE_OUTBOUND'
    assert late in targets
    tickets.assign_return(back, late, bk['admin'])
    back.refresh_from_db()
    assert back.trip == late


def test_reservation_without_till_is_collected_on_the_collectors_open_till(bk):
    t = bk['trip']
    res = Ticket.objects.create(company=t.company, branch=bk['branch'], number='T-RES', trip=t, seat_number=6,
                                passenger_name='P', route=t.route, from_station=t.route.from_station,
                                to_station=bk['stations']['YDE'], fare_class=t.fare_class, amount=8000, paid_amount=0,
                                status=Ticket.RESERVED, treasury=None)
    tickets.pay_balance(res, bk['admin'])
    res.refresh_from_db()
    assert res.status == Ticket.PAID and res.treasury == bk['desk']
    assert Payment.objects.get(ticket=res).treasury == bk['desk']
