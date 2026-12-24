from conftest import H
from tests_support.booking import setup_booking


def _bag_data(b, kind, **extra):
    return {'trip': b['trip'].pk, 'type': kind.pk, 'count': 1, 'declared_value': 0, 'owner_name': 'Voyageur Test',
            'phone': '677000009', 'payment_mode': 'CASH', 'treasury': b['desk'].pk, **extra}


def test_new_luggage_is_its_own_page_with_print_on_by_default(seeded, admin_client):
    setup_booking(seeded)
    response = admin_client.get('/transport/bagages/bagages/nouveau/')
    html = response.content.decode()
    assert response.status_code == 200 and 'entry-page' in html and 'data-inline' in html
    assert 'role="dialog"' not in html
    assert 'name="print" checked' in html and 'Imprimer le reçu après l’enregistrement' in html
    listing = admin_client.get('/transport/bagages/bagages/').content.decode()
    assert 'data-href="/transport/bagages/bagages/nouveau/"' in listing


def test_saving_luggage_returns_to_a_new_page_that_prints_the_receipt(seeded, admin_client):
    from apps.courier.models import Baggage
    from apps.transport.models import ParcelType
    b = setup_booking(seeded)
    kind = ParcelType.objects.get(company=seeded, code='STD')
    response = admin_client.post('/transport/bagages/bagages/nouveau/', _bag_data(b, kind, print='on'), **H)
    bag = Baggage.objects.get(company=seeded)
    assert response.json()['redirect'] == f'/transport/bagages/bagages/nouveau/?printed={bag.pk}'
    html = admin_client.get(response.json()['redirect']).content.decode()
    assert html.count('data-auto-print data-print-doc') == 1 and 'data-print-doc="baggage_ticket"' in html
    response = admin_client.post('/transport/bagages/bagages/nouveau/', _bag_data(b, kind), **H)
    assert response.json()['redirect'] == '/transport/bagages/bagages/nouveau/'


def test_invalid_page_form_rerenders_as_page_form(seeded, admin_client):
    from apps.transport.models import ParcelType
    b = setup_booking(seeded)
    kind = ParcelType.objects.get(company=seeded, code='STD')
    response = admin_client.post('/transport/bagages/bagages/nouveau/', _bag_data(b, kind, owner_name='', phone=''), **H)
    html = response.content.decode()
    assert response.status_code == 422 and 'data-inline' in html and 'name="print" ' in html
    assert 'name="print" checked' not in html


def test_parcel_page_prints_receipt_then_label(seeded, admin_client):
    from apps.courier.models import Parcel
    from apps.transport.models import ParcelType
    b = setup_booking(seeded)
    html = admin_client.get('/transport/colisage/colis/nouveau/').content.decode()
    assert 'Imprimer le reçu et l’étiquette après l’enregistrement' in html
    assert 'name="nature"' not in html and '<textarea class="in" id="f-description"' in html and 'id="f-content"' in html
    parcel = Parcel.objects.create(company=seeded, branch=b['branch'], number='COL-P1', route=b['route'],
                                   to_station=b['stations']['YDE'], type=ParcelType.objects.get(company=seeded, code='STD'),
                                   sender_name='A', sender_phone='699000001', recipient_name='B', recipient_phone='699000002',
                                   count=1, weight=1, price=1000)
    html = admin_client.get(f'/transport/colisage/colis/nouveau/?printed={parcel.pk}').content.decode()
    assert html.index('data-print-doc="parcel_receipt"') < html.index('data-print-doc="parcel_label"')
    assert html.count('data-auto-print data-print-doc') == 2


def test_transvia_menus_follow_the_requested_order():
    from apps.ui.registry import ENTRIES
    def menu(code):
        return [e.title for e in ENTRIES if e.menu == code]
    assert menu('bil') == ['Nouveau billet', 'Liste des billets', 'Fidélité', 'Retours']
    assert menu('bag') == ['Nouveau bagage', 'Liste des bagages', 'Retrait des bagages']
    assert menu('col')[:2] == ['Nouveau colis', 'Liste des colis']
    assert menu('col')[2:] == ['Expédition', 'Réception', 'Livraison', 'Livraison à domicile']
