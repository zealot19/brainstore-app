"""An agency sells only the routes leaving from its own station: departure locked, destination chosen."""
import pytest
from django.test import RequestFactory

from apps.core.models import Branch
from apps.transport.scope import departure_stations, destinations_from, routes_from
from tests_support.booking import setup_booking


def _request(user, *branches):
    rq = RequestFactory().get('/')
    user.is_superuser = False
    user.has_priv = lambda code: code != 'BOOKING.portee.all_branches'
    user.branches.set(branches)
    rq.user, rq.company, rq.branch = user, user.company, branches[0] if branches else None
    return rq


@pytest.fixture
def bk(seeded):
    data = setup_booking(seeded)
    home = Branch.objects.create(company=seeded, code='QHOME', name='Home')
    other = Branch.objects.create(company=seeded, code='QOTHER', name='Other')
    start = data['route'].from_station
    start.branch = home
    start.save(update_fields=['branch'])
    data.update(home=home, other=other)
    return data


def test_departure_is_the_agency_station_and_destinations_come_from_its_routes(bk):
    rq = _request(bk['admin'], bk['home'])
    stations = departure_stations(rq)
    assert stations == [bk['route'].from_station]
    dests = destinations_from(routes_from(rq, stations[0]))
    assert bk['stations']['YDE'] in dests and bk['route'].from_station not in dests
    assert departure_stations(_request(bk['admin'], bk['other'])) == []


def test_parcel_form_locks_departure_and_finds_the_route(bk):
    from apps.courier.screens import ParcelForm
    rq = _request(bk['admin'], bk['home'])
    form = ParcelForm(request=rq)
    assert form.fields['departure'].disabled and form.fields['departure'].initial == bk['route'].from_station.pk
    assert 'route' not in form.fields
    data = {'to_station': bk['stations']['YDE'].pk, 'type': form.fields['type'].queryset.first().pk, 'sender_phone': '699000001',
            'sender_name': 'A', 'recipient_phone': '699000002', 'recipient_name': 'B', 'count': 1, 'declared_value': 0,
            'weight': 1, 'weight_unit': 'kg', 'payment_mode': 'CASH'}
    form = ParcelForm(data, request=rq)
    form.is_valid()
    assert form.cleaned_data.get('route') == bk['route'], form.errors


def test_ticket_cannot_be_sold_on_another_agency_route(bk, admin_client):
    from conftest import H
    from django.urls import reverse
    from apps.iam.models import User
    from apps.trips.models import Trip
    admin = User.objects.get(pk=bk['admin'].pk)
    admin.branches.set([bk['other']])
    # Planned by the other agency, so visible there, but it leaves from the home agency's station.
    Trip.objects.filter(pk=bk['trip'].pk).update(branch=bk['other'])
    from unittest.mock import patch
    with patch('apps.transport.scope.all_branches', return_value=False):
        response = admin_client.post(reverse('ticketing:sell'), {'trip': bk['trip'].pk, 'seat': 1, 'dest': bk['stations']['YDE'].pk,
                                                                 'tt': 'ONE_WAY', 'name': 'X', 'mode': 'CASH', 'desk': bk['desk'].pk}, **H)
    assert response.status_code == 403
    assert "autre agence" in response.json()['error']


def test_sale_page_shows_locked_departure(bk, admin_client):
    from unittest.mock import patch
    from django.urls import reverse
    from apps.iam.models import User
    User.objects.get(pk=bk['admin'].pk).branches.set([bk['home']])
    with patch('apps.transport.scope.all_branches', return_value=False):
        html = admin_client.get(reverse('ticketing:sale')).content.decode()
    assert 'class="in locked"' in html and 'name="route"' not in html
