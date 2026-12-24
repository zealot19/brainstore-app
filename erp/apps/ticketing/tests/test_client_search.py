import json
import re

import pytest
from django.conf import settings
from django.urls import reverse

from conftest import H
from tests_support.booking import setup_booking


@pytest.fixture
def booking(seeded, admin_client):
    return setup_booking(seeded)


def _sell(b, seat, name, phone):
    from apps.ticketing.services import sell
    ticket, _ = sell(user=b['admin'], trip=b['trip'], seat=seat, to_station=b['stations']['YDE'], trip_type='ONE_WAY',
                     passenger={'name': name, 'phone': phone, 'id_type': 'CNI', 'id_number': 'AB123'},
                     payment_mode='CASH', treasury=b['desk'])
    return ticket


def test_search_finds_existing_customer_by_name_or_phone_with_loyalty(admin_client, booking):
    _sell(booking, 1, 'Ngono Marie', '677112233')
    url = reverse('ticketing:customer_search')
    rows = admin_client.get(url, {'q': 'ngon'}).json()['results']
    assert [r['name'] for r in rows] == ['NGONO MARIE']
    row = rows[0]
    assert row['code'] and row['id_type'] == 'CNI' and row['id_number'] == 'AB123'
    assert row['points'] > 0 and '677112233' in row['phone']
    assert admin_client.get(url, {'q': '112233'}).json()['results'][0]['name'] == 'NGONO MARIE'
    assert admin_client.get(url, {'q': 'n'}).json()['results'] == []


def test_search_also_offers_past_parcel_senders_without_customer_record(admin_client, booking):
    from apps.courier.models import Parcel
    from apps.transport.models import ParcelType
    b = booking
    Parcel.objects.create(company=b['admin'].company, branch=b['branch'], number='COL-T1', route=b['route'],
                          to_station=b['stations']['YDE'], type=ParcelType.objects.get(company=b['admin'].company, code='STD'),
                          sender_name='EKANI PAUL', sender_phone='699445566', sender_id_type='CNI', sender_id_number='X9',
                          recipient_name='ABENA', recipient_phone='655000111', count=1, weight=1, price=1000)
    rows = admin_client.get(reverse('ticketing:customer_search'), {'q': 'ekani'}).json()['results']
    assert rows == [{'name': 'EKANI PAUL', 'phone': '699445566', 'id_type': 'CNI', 'id_number': 'X9', 'code': '',
                     'points': None, 'gift': False}]


def test_search_requires_login(booking):
    from django.test import Client
    assert Client().get(reverse('ticketing:customer_search'), {'q': 'ab'}).status_code == 302


def test_sale_form_has_client_search_and_no_amount_received(admin_client, booking):
    html = admin_client.get(reverse('ticketing:sale')).content.decode()
    assert 'name="received"' not in html and 'sale-received' not in html
    for name in ('name', 'phone'):
        tag = re.search(rf'<input id="sale-{name}"[^>]*>', html).group(0)
        assert 'data-client-search="' + reverse('ticketing:customer_search') + '"' in tag


def test_luggage_and_parcel_forms_search_existing_clients(admin_client, booking):
    def fields(url):
        html = admin_client.get(url, **H).content.decode()
        return {m.group(1): m.group(0) for m in re.finditer(r'<input[^>]*name="([a-z_]+)"[^>]*>', html)}
    bag = fields('/transport/bagages/bagages/nouveau/')
    assert 'data-client-search' in bag['owner_name'] and 'data-client-search' in bag['phone']
    parcel = fields('/transport/colisage/colis/nouveau/')
    for name in ('sender_name', 'sender_phone', 'recipient_name', 'recipient_phone'):
        assert 'data-client-search' in parcel[name]
    fill = re.search(r'data-client-fill="([^"]+)"', parcel['sender_name']).group(1).replace('&quot;', '"')
    assert json.loads(fill)['id_number'] == 'sender_id_number'


def test_english_interface_says_luggage_not_baggage():
    data = json.loads((settings.BASE_DIR / 'locale' / 'en.json').read_text(encoding='utf-8'))
    text = json.dumps(data, ensure_ascii=False)
    assert 'aggage' not in text
    assert data['exact']['Bagages'] == 'Luggage' and data['exact']['Nouveau bagage'] == 'New luggage'
