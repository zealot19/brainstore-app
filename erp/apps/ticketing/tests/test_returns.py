"""Return trips managed like airline returns: dated at sale or open, scheduled later, change fee, expiry."""
from datetime import timedelta

import pytest
from django.urls import reverse
from django.utils import timezone

from conftest import H
from apps.core.errors import BusinessError
from apps.ticketing import services as svc
from apps.ticketing.models import Ticket
from apps.treasury.models import Payment
from apps.trips.models import Trip
from tests_support.booking import setup_booking


@pytest.fixture
def bk(seeded, admin_client):
    return setup_booking(seeded, days=5)


def _back(bk, hours_after=6):
    from apps.transport.models import Route
    t = bk['trip']
    route = Route.objects.filter(company=t.company, from_station=bk['stations']['YDE']).first() or Route.objects.create(
        company=t.company, code='YDE-BTA', label='Yaoundé → Bertoua', distance_km=345,
        from_station=bk['stations']['YDE'], to_station=bk['stations']['BTA'])
    departs = t.arrives_at + timedelta(hours=hours_after)
    return Trip.objects.create(company=t.company, branch=t.branch, number=f'R{hours_after}', route=route, fare_class=t.fare_class,
                               seat_map=t.seat_map, seat_layout=t.seat_layout, seats_count=t.seats_count,
                               seats_on_sale=t.seats_on_sale, departs_at=departs, arrives_at=departs + timedelta(hours=4))


def _sell(bk, seat, **extra):
    return svc.sell(user=bk['admin'], trip=bk['trip'], seat=seat, to_station=bk['stations']['YDE'], trip_type='RETURN',
                    passenger={'name': f'Return {seat}'}, payment_mode='CASH', treasury=bk['desk'], **extra)[0]


def test_open_return_is_valid_for_the_configured_days_and_listed_to_schedule(bk, admin_client):
    from apps.transport.services import settings_for
    st = settings_for(bk['admin'].company)
    st.return_validity_days = 30
    st.save()
    out = _sell(bk, 1)
    leg = out.return_leg
    assert leg.is_open_return and leg.expires_at == bk['trip'].departs_at + timedelta(days=30)
    page = admin_client.get(reverse('ticketing:returns'))
    assert leg in page.context['rows'] and page.context['tabs'][0]['n'] == 1
    back = _back(bk)
    response = admin_client.post(reverse('bk-billets-change', args=[leg.pk]), {'target': back.pk}, **H)
    assert response.status_code == 200, response.content
    leg.refresh_from_db()
    assert leg.trip_id == back.pk
    assert leg in admin_client.get(reverse('ticketing:returns'), {'etat': 'BOOKED'}).context['rows']


def test_dated_return_is_booked_at_sale(bk):
    back = _back(bk)
    leg = _sell(bk, 2, return_trip=back).return_leg
    assert leg.trip_id == back.pk and leg.seat_number


def test_changing_a_booked_return_collects_the_change_fee(bk, admin_client):
    from apps.transport.services import settings_for
    st = settings_for(bk['admin'].company)
    st.return_change_fee = 1500
    st.save()
    first, second = _back(bk, 6), _back(bk, 30)
    leg = _sell(bk, 3, return_trip=first).return_leg
    html = admin_client.get(reverse('bk-billets-change', args=[leg.pk]), **H).content.decode()
    import re
    assert '1500XAF' in re.sub(r'\s', '', html) and 'non remboursables' in html
    response = admin_client.post(reverse('bk-billets-change', args=[leg.pk]),
                                 {'target': second.pk, 'desk': bk['desk'].pk, 'mode': 'CASH'}, **H)
    assert response.status_code == 200, response.content
    leg.refresh_from_db()
    assert leg.trip_id == second.pk and leg.change_fees == 1500
    assert Payment.objects.filter(ticket=leg, amount=1500).exists()


def test_expired_open_return_cannot_be_scheduled(bk, admin_client):
    leg = _sell(bk, 4).return_leg
    Ticket.objects.filter(pk=leg.pk).update(expires_at=timezone.now() - timedelta(minutes=1))
    leg.refresh_from_db()
    assert svc.return_state(leg) == 'EXPIRED'
    assert leg in admin_client.get(reverse('ticketing:returns'), {'etat': 'EXPIRED'}).context['rows']
    with pytest.raises(BusinessError):
        svc.assign_return(leg, _back(bk), bk['admin'])


def test_sale_offers_return_trips_for_a_chosen_date(bk, admin_client):
    back = _back(bk)
    data = admin_client.get(reverse('ticketing:sale'), {'format': 'json', 'tt': 'RETURN', 'rmode': 'DATED',
                                                        'date': bk['trip'].local_departure.date().isoformat(),
                                                        'rdate': timezone.localtime(back.departs_at).date().isoformat(),
                                                        'route': bk['route'].pk, 'cls': bk['cls'].pk}).json()
    assert data['return_trip'] == str(back.pk)
