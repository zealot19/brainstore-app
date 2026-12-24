"""QA-LOCAL-20261223-B · notes S3 : un car ne part pas le même jour d'une autre gare que celle où il arrive ;
un transbordement garde le siège du passager quand il est libre ; B-016 : message « aucune caisse » en anglais."""
from datetime import timedelta

import pytest

from apps.core.errors import BusinessError
from apps.ticketing.models import Ticket
from apps.transport.models import Route
from apps.trips import services as svc
from apps.trips.models import Trip
from tests_support.booking import setup_booking


@pytest.fixture
def bk(seeded):
    return setup_booking(seeded)


def _trip(bk, route, departs_at, vehicle=None):
    t = bk['trip']
    return Trip(company=t.company, route=route, fare_class=t.fare_class, seat_map=t.seat_map, vehicle=vehicle,
                departs_at=departs_at, arrives_at=departs_at + timedelta(hours=3), reservations_allowed=3)


def test_vehicle_cannot_leave_from_another_station_the_same_day(bk):
    t = bk['trip']  # BTA → YDE, arrival the same day
    later = _trip(bk, t.route, t.arrives_at + timedelta(hours=4), t.vehicle)  # leaves BTA again while the bus is in YDE
    with pytest.raises(BusinessError) as x:
        svc.check_vehicle(later, t.vehicle)
    assert x.value.code == 'VEHICLE_ELSEWHERE'
    back = Route.objects.create(company=t.company, code='YDE-BTA', label='Yaoundé → Bertoua', distance_km=345,
                                from_station=bk['stations']['YDE'], to_station=bk['stations']['BTA'])
    svc.check_vehicle(_trip(bk, back, t.arrives_at + timedelta(hours=4), t.vehicle), t.vehicle)
    svc.check_vehicle(_trip(bk, t.route, t.departs_at + timedelta(days=1), t.vehicle), t.vehicle)  # next day: free


def test_transfer_keeps_free_seats(bk):
    t = bk['trip']
    target = svc.save_trip(_trip(bk, t.route, t.departs_at + timedelta(hours=1)), True, bk['admin'], branch=bk['branch'])
    tks = [Ticket.objects.create(company=t.company, branch=bk['branch'], number=f'T-MV{n}', trip=t, seat_number=n,
                                 passenger_name='P', route=t.route, from_station=t.route.from_station,
                                 to_station=bk['stations']['YDE'], fare_class=t.fare_class, amount=6000, paid_amount=6000,
                                 status='PAID') for n in (7, 9)]
    Ticket.objects.create(company=t.company, branch=bk['branch'], number='T-OCC', trip=target, seat_number=9,
                          passenger_name='Q', route=t.route, from_station=t.route.from_station,
                          to_station=bk['stations']['YDE'], fare_class=t.fare_class, amount=6000, paid_amount=6000, status='PAID')
    assert svc.transfer(t, target, [x.pk for x in tks], False, bk['admin']) == 2
    seats = dict(Ticket.objects.filter(pk__in=[x.pk for x in tks]).values_list('number', 'seat_number'))
    assert seats['T-MV7'] == 7 and seats['T-MV9'] not in (7, 9)


def test_no_till_message_is_translated():
    from apps.core.errors import MESSAGES
    from apps.ui import i18n
    tr = i18n.catalog('en')
    assert tr(str(MESSAGES['NO_DESK'])).startswith('No till selected')
