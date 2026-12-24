import pytest
from django.urls import reverse
from tests_support.booking import setup_booking
from apps.core.models import Company


@pytest.fixture
def booking(seeded,admin_client):
    return setup_booking(seeded,days=5)


def test_sale_choices_support_any_travel_date_and_actual_seat_availability(admin_client,booking):
    from apps.ticketing.services import sell
    b=booking
    sale=reverse('ticketing:sale')
    params={'format':'json','date':b['trip'].local_departure.date().isoformat(),'route':b['route'].pk,'cls':b['cls'].pk}
    response=admin_client.get(sale,params)
    assert response.status_code==200 and response.headers['Content-Type'].startswith('application/json')
    data=response.json()
    assert data['trip']==str(b['trip'].pk)
    assert data['seats']==list(range(1,21))
    sell(user=b['admin'],trip=b['trip'],seat=1,to_station=b['stations']['YDE'],trip_type='ONE_WAY',
         passenger={'name':'Test passenger'},payment_mode='CASH',treasury=b['desk'],amount_received=6000)
    data=admin_client.get(sale,params).json()
    assert 1 not in data['seats'] and data['price']==6000


def test_sale_choices_ignore_other_company_trip(admin_client,booking):
    from apps.trips.models import Trip
    other=Company.objects.create(code='OTHER-CHOICES')
    b=booking
    # A valid UUID from an unrelated company never becomes a selected departure.
    response=admin_client.get(reverse('ticketing:sale'),{'format':'json','trip':other.pk,
             'date':b['trip'].local_departure.date().isoformat(),'route':b['route'].pk,'cls':b['cls'].pk})
    assert response.status_code==200
    assert response.json()['trip']!=str(other.pk)


def test_invalid_travel_date_recovers_to_today(admin_client,booking):
    response=admin_client.get(reverse('ticketing:sale'),{'format':'json','date':'not-a-date'})
    assert response.status_code==200
    assert response.json()['seats']==[]


def test_successful_single_form_sale_returns_to_selected_trip_criteria(admin_client, booking):
    from conftest import H
    from urllib.parse import urlparse, parse_qs
    from apps.ticketing.models import Ticket
    b = booking
    response = admin_client.post(reverse('ticketing:sell'), {
        'trip':b['trip'].pk, 'seat':1, 'dest':b['stations']['YDE'].pk, 'tt':'ONE_WAY',
        'name':'Single form passenger', 'mode':'CASH', 'desk':b['desk'].pk,
        'received':7000, 'print':'on'}, HTTP_REFERER='http://testserver'+reverse('ticketing:sale'), **H)
    assert response.status_code == 200
    data = response.json()
    query = parse_qs(urlparse(data['redirect']).query)
    assert query['date'] == [b['trip'].local_departure.date().isoformat()]
    assert query['dep'] == [str(b['route'].from_station_id)] and 'route' not in query
    assert query['cls'] == [str(b['cls'].pk)]
    assert query['dest'] == [str(b['stations']['YDE'].pk)]
    assert query['change'] == ['1000']
    assert query['printed'] == [str(Ticket.objects.get().pk)]
