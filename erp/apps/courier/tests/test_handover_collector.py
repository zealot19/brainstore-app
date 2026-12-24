import pytest
from django.urls import reverse

from conftest import H
from tests_support.booking import setup_booking


@pytest.fixture
def received(seeded, admin_client):
    from apps.courier.models import Parcel
    from apps.transport.models import ParcelType
    b = setup_booking(seeded)
    p = Parcel.objects.create(company=seeded, branch=b['branch'], number='COL-H1', route=b['route'], to_station=b['stations']['YDE'],
                              type=ParcelType.objects.get(company=seeded, code='STD'), sender_name='A', sender_phone='699000001',
                              recipient_name='ABENA MARIE', recipient_phone='699000002', recipient_id_number='RC1',
                              count=1, received_count=1, weight=1, price=1000, status=Parcel.RECEIVED)
    return b, p


def test_recipient_collects_with_their_own_identity(admin_client, received):
    b, p = received
    response = admin_client.post(reverse('courier:deliver'), {'parcel': p.pk, 'collector': 'RECIPIENT', 'name': 'SOMEONE ELSE',
                                                              'id_number': 'RC1', 'desk': b['desk'].pk}, **H)
    assert response.status_code == 200, response.content
    h = p.handovers.get()
    assert (h.collector, h.recipient_name, h.id_number, h.relationship) == ('RECIPIENT', 'ABENA MARIE', 'RC1', '')
    p.refresh_from_db()
    assert p.status == 'DELIVERED' and p.delivered_to_name == 'ABENA MARIE'


def test_mandated_person_must_give_name_and_phone(admin_client, received):
    b, p = received
    url = reverse('courier:deliver')
    data = {'parcel': p.pk, 'collector': 'MANDATED', 'name': '', 'phone': '', 'id_number': 'M9', 'desk': b['desk'].pk}
    assert admin_client.post(url, data, **H).json()['error'] == 'Indiquez le nom du mandataire qui retire le colis'
    data['name'] = 'Mbarga Paul'
    assert admin_client.post(url, data, **H).json()['error'] == 'Indiquez le téléphone du mandataire qui retire le colis'
    data.update(phone='677000111', id_type='PASSPORT', relationship='Frère')
    assert admin_client.post(url, data, **H).status_code == 200
    h = p.handovers.get()
    assert (h.collector, h.recipient_name, h.phone, h.id_type, h.id_number, h.relationship) == \
        ('MANDATED', 'MBARGA PAUL', '677000111', 'PASSPORT', 'M9', 'Frère')
    assert 'mandataire MBARGA PAUL' in p.events.last().note


def test_delivery_page_offers_recipient_or_mandated_choice(admin_client, received):
    html = admin_client.get(reverse('courier:deliver')).content.decode()
    assert 'data-seg="collector"' in html and 'data-show-if="collector=MANDATED"' in html
