import pytest
from apps.core.errors import BusinessError
from tests_support.booking import setup_booking


@pytest.fixture
def bk(seeded):
    return setup_booking(seeded)


def _sell(b, seat=None):
    from apps.ticketing.services import sell
    return sell(user=b['admin'], trip=b['trip'], seat=seat, to_station=b['stations']['YDE'], trip_type='ONE_WAY',
                passenger={'name': 'Auto seat'}, payment_mode='CASH', treasury=b['desk'])[0]


def test_automatic_attribution_takes_seats_in_ascending_order(bk):
    from apps.trips.models import Trip
    Trip.objects.filter(pk=bk['trip'].pk).update(seat_assignment='AUTO', blocked_seats=[1])
    bk['trip'].refresh_from_db()
    assert [_sell(bk).seat_number for _ in range(3)] == [2, 3, 4]


def test_manual_attribution_still_requires_a_seat(bk):
    with pytest.raises(BusinessError):
        _sell(bk)


def test_sold_seat_cannot_be_blocked_and_free_seats_unblock(bk):
    from apps.trips.services import free_seats, save_trip
    _sell(bk, seat=5)
    trip = bk['trip']
    trip.refresh_from_db()
    trip.blocked_seats = [5, 6]
    with pytest.raises(BusinessError) as error:
        save_trip(trip, False, bk['admin'])
    assert '5' in error.value.message
    trip.refresh_from_db()
    trip.blocked_seats = [6]
    save_trip(trip, False, bk['admin'])
    assert 6 not in free_seats(trip)
    trip.blocked_seats = []
    save_trip(trip, False, bk['admin'])
    assert 6 in free_seats(trip)


def test_sale_page_marks_automatic_trips(bk, admin_client):
    from django.urls import reverse
    from apps.trips.models import Trip
    Trip.objects.filter(pk=bk['trip'].pk).update(seat_assignment='AUTO')
    data = admin_client.get(reverse('ticketing:sale'), {'format': 'json', 'date': bk['trip'].local_departure.date().isoformat(),
                                                        'route': bk['route'].pk, 'cls': bk['cls'].pk}).json()
    assert data['auto'] is True and data['seats'][0] == 1
