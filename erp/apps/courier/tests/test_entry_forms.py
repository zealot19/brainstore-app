import pytest
from conftest import H
from tests_support.booking import setup_booking


def test_baggage_registration_can_derive_owner_from_selected_ticket(seeded,admin_client):
    from apps.ticketing.services import sell
    from apps.courier.models import Baggage
    b=setup_booking(seeded)
    ticket,_=sell(user=b['admin'],trip=b['trip'],seat=1,to_station=b['stations']['YDE'],
        trip_type='ONE_WAY',passenger={'name':'Passenger Example','phone':'677000001'},
        payment_mode='CASH',treasury=b['desk'],amount_received=6000)
    from apps.transport.models import ParcelType
    kind=ParcelType.objects.get(company=seeded,code='STD')
    response=admin_client.post('/transport/bagages/bagages/nouveau/',{
        'trip':b['trip'].pk,'ticket':ticket.pk,'type':kind.pk,'count':1,'declared_value':0,
        'weight_kg':'10','payment_mode':'CASH','treasury':b['desk'].pk},**H)
    assert response.status_code==200,response.content[:1000]
    record=Baggage.objects.get(ticket=ticket)
    assert record.owner_name=='PASSENGER EXAMPLE' and record.weight_kg==10
    assert record.phone=='+237677000001'


def test_baggage_passenger_choices_follow_trip(seeded,admin_client):
    b=setup_booking(seeded)
    response=admin_client.get('/transport/bagages/choix/',{'trip':b['trip'].pk})
    assert response.status_code==200
    assert response.json()['tickets']==[]


def test_parcel_registration_is_one_visible_grouped_form(seeded, admin_client):
    setup_booking(seeded)
    response = admin_client.get('/transport/colisage/colis/nouveau/', **H)
    html = response.content.decode()
    assert response.status_code == 200
    assert 'transport-entry' in html
    assert 'data-pane=' not in html
    for name in ('sender_name', 'recipient_name', 'weight', 'payment_mode'):
        assert f'name="{name}"' in html
    assert 'Enregistrer &amp; encaisser' in html


def test_baggage_no_ticket_requires_owner_and_preserves_validation_state(seeded, admin_client):
    b = setup_booking(seeded)
    from apps.transport.models import ParcelType
    kind = ParcelType.objects.get(company=seeded, code='STD')
    response = admin_client.post('/transport/bagages/bagages/nouveau/', {
        'trip': b['trip'].pk, 'type': kind.pk, 'count': 1, 'declared_value': 0,
        'weight_kg': '-1', 'description': 'Fragile retained', 'payment_mode': 'CASH'}, **H)
    assert response.status_code == 422
    form = response.context['form']
    assert 'owner_name' in form.errors and 'phone' in form.errors
    assert 'weight_kg' in form.errors
    assert 'Fragile retained' in response.content.decode()


def test_passenger_choices_exclude_other_trip_and_company(seeded, admin_client):
    from apps.ticketing.services import sell
    from apps.core.models import Company
    b = setup_booking(seeded)
    ticket, _ = sell(user=b['admin'], trip=b['trip'], seat=1, to_station=b['stations']['YDE'],
        trip_type='ONE_WAY', passenger={'name':'Passenger','phone':'677000001'},
        payment_mode='CASH', treasury=b['desk'], amount_received=6000)
    response = admin_client.get('/transport/bagages/choix/', {'trip':b['trip'].pk})
    assert response.status_code == 200
    assert response.json()['tickets'][0]['id'] == str(ticket.pk)
    other = Company.objects.create(code='ENTRY-OTHER')
    b['trip'].company = other
    b['trip'].save(update_fields=['company'])
    assert admin_client.get('/transport/bagages/choix/', {'trip':b['trip'].pk}).json()['tickets'] == []
    assert admin_client.get('/transport/bagages/choix/', {'trip':'invalid'}).json()['tickets'] == []


def test_baggage_foreign_branch_trip_is_not_selectable(seeded, admin_client):
    from django.test import RequestFactory
    from apps.core.models import Branch
    from apps.courier.screens import BaggageForm
    from apps.iam.models import User
    b = setup_booking(seeded)
    other = Branch.objects.create(company=seeded, code='FAR', name='Far agency')
    b['trip'].branch = other
    b['trip'].save(update_fields=['branch'])
    user = User.objects.create(company=seeded, username='branch-entry', is_superuser=False)
    user.branches.add(b['branch'])
    request = RequestFactory().get('/')
    request.company, request.user = seeded, user
    form = BaggageForm(request=request)
    assert not form.fields['trip'].queryset.filter(pk=b['trip'].pk).exists()


def test_parcel_screen_uses_single_form_without_wizard():
    from apps.courier.screens import ParcelScreen
    assert not ParcelScreen.steps
    assert ParcelScreen.form_template == 'courier/registration_form.html'


def test_courier_payment_choices_use_company_configuration(seeded, admin_client):
    from apps.treasury.models import PaymentMethod
    b = setup_booking(seeded)
    PaymentMethod.objects.create(company=seeded, code='CARD', label='Carte bancaire', mode='TRANSFER')
    response = admin_client.get('/transport/bagages/bagages/nouveau/', **H)
    assert '<option value="CARD">Carte bancaire</option>' in response.content.decode()
    response = admin_client.get('/transport/colisage/colis/nouveau/', **H)
    assert '<option value="ON_ARRIVAL">' in response.content.decode()


def baggage_payload(b):
    from apps.transport.models import ParcelType
    return {'trip': b['trip'].pk, 'type': ParcelType.objects.get(company=b['trip'].company, code='STD').pk,
            'count': 1, 'declared_value': 0, 'weight_kg': '2.5', 'owner_name': 'Owner Example',
            'phone': '677000001', 'payment_mode': 'CASH', 'treasury': b['desk'].pk}


def test_no_ticket_baggage_registers_once_with_weight(seeded, admin_client):
    from apps.courier.models import Baggage
    b = setup_booking(seeded)
    response = admin_client.post('/transport/bagages/bagages/nouveau/', baggage_payload(b), **H)
    assert response.status_code == 200, response.content[:1200]
    record = Baggage.objects.get()
    assert record.ticket_id is None and record.owner_name == 'OWNER EXAMPLE'
    assert str(record.weight_kg) == '2.500'
    assert record.payments.count() == 1
    assert record.payments.get().amount == record.price > 0
    edit = admin_client.get(f'/transport/bagages/bagages/{record.pk}/modifier/', **H)
    assert edit.status_code == 200
    assert 'weight_kg' not in edit.context['form'].fields


def test_baggage_missing_session_preserves_owner_and_records_nothing(seeded, admin_client):
    from apps.courier.models import Baggage
    b = setup_booking(seeded, open_session=False)
    response = admin_client.post('/transport/bagages/bagages/nouveau/', baggage_payload(b), **H)
    assert response.status_code == 422
    assert not Baggage.objects.exists()
    assert 'Owner Example' in response.content.decode()


def test_ticket_from_another_trip_cannot_register_baggage(seeded, admin_client):
    from apps.ticketing.services import sell
    from apps.courier.models import Baggage
    from apps.trips.models import Trip
    b = setup_booking(seeded)
    ticket, _ = sell(user=b['admin'], trip=b['trip'], seat=1, to_station=b['stations']['YDE'],
        trip_type='ONE_WAY', passenger={'name':'Passenger'}, payment_mode='CASH',
        treasury=b['desk'], amount_received=6000)
    other = Trip.objects.get(pk=b['trip'].pk)
    other.pk = None
    other.number = 'OTHER-ENTRY-TRIP'
    other.save()
    payload = baggage_payload(b)
    payload.update(trip=other.pk, ticket=ticket.pk)
    response = admin_client.post('/transport/bagages/bagages/nouveau/', payload, **H)
    assert response.status_code == 422
    assert 'ticket' in response.context['form'].errors
    assert not Baggage.objects.exists()


@pytest.mark.parametrize("sender_id_type", ["PASSPORT", ""])
def test_parcel_price_preview_and_collection_match_with_zero_override(seeded, admin_client, sender_id_type):
    from apps.transport.models import ParcelType
    from apps.courier.models import Parcel
    b = setup_booking(seeded)
    payload = {'route': b['route'].pk, 'to_station': b['stations']['YDE'].pk,
        'type': ParcelType.objects.get(company=seeded, code='STD').pk, 'sender_name':'Sender',
        'sender_phone':'677000001', 'sender_id_type':sender_id_type, 'sender_id_number':'P123456',
        'recipient_name':'Recipient', 'recipient_phone':'677000002',
        'count':1, 'declared_value':0, 'weight':2, 'weight_unit':'kg', 'description':'Fragile',
        'price':0, 'payment_mode':'CASH', 'treasury':b['desk'].pk}
    form = admin_client.get("/transport/colisage/colis/nouveau/", **H)
    assert 'name="sender_id_type"' in form.content.decode()
    preview = admin_client.post('/transport/colisage/colis/calcul/', payload, **H)
    response = admin_client.post('/transport/colisage/colis/nouveau/', payload, **H)
    assert preview.status_code == 200 and response.status_code == 200
    record = Parcel.objects.get()
    assert record.sender_id_type == sender_id_type
    assert record.sender_id_number == "P123456"
    receipt = admin_client.get(f"/transport/colisage/colis/{record.pk}/recu/", **H)
    assert receipt.status_code == 200
    assert "P123456" in receipt.content.decode()
    if sender_id_type:
        assert "Passeport" in receipt.content.decode()
    expected = f'{record.price:,} XAF'.replace(',', ' ')
    assert expected in preview.content.decode()
    assert record.payments.get().amount == record.price
