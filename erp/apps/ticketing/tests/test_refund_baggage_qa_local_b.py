"""QA-LOCAL-20261223-B · DEF-LOCAL-B-001 : rembourser un billet rend aussi les frais du bagage annulé avec lui,
une seule fois ; un bagage annulé avec son billet reste remboursable depuis l'écran des remboursements."""
import pytest

from apps.courier.models import Baggage
from apps.courier import services as courier
from apps.ticketing import services as tickets
from apps.ticketing.models import Ticket
from apps.transport.models import ParcelType
from apps.treasury.models import Operation, Treasury
from apps.treasury.views import refundable
from tests_support.booking import setup_booking


@pytest.fixture
def bk(seeded):
    data = setup_booking(seeded)
    c = seeded
    Treasury.objects.filter(pk=data['desk'].pk).update(opening_balance=50000)
    data['desk'].refresh_from_db()
    data['ticket'] = Ticket.objects.create(
        company=c, branch=data['branch'], number='T-B001', trip=data['trip'], seat_number=5, passenger_name='P',
        route=data['route'], from_station=data['route'].from_station, to_station=data['stations']['YDE'],
        fare_class=data['cls'], amount=9000, paid_amount=9000, status=Ticket.PAID, treasury=data['desk'])
    data['bag'] = Baggage.objects.create(
        company=c, branch=data['branch'], number='BAG-B001', trip=data['trip'], ticket=data['ticket'], owner_name='P',
        type=ParcelType.objects.get(company=c, code='STD'), price=1500, payment_mode='CASH', treasury=data['desk'])
    return data


def _refunds(ref):
    return list(Operation.objects.filter(source='REFUND', source_ref=ref, status=Operation.VALIDATED)
                .values_list('amount', flat=True))


def test_ticket_refund_also_refunds_its_cancelled_baggage_once(bk):
    tickets.cancel(bk['ticket'], 'Voyage annulé', bk['admin'])
    bk['bag'].refresh_from_db()
    assert bk['bag'].status == Baggage.CANCELLED and refundable('BAGGAGE', bk['bag']) == 1500
    total = tickets.refund(bk['ticket'], bk['admin'], bk['desk'])
    assert total == 9000 + 1500
    assert _refunds('T-B001') == [9000] and _refunds('BAG-B001') == [1500]
    bk['bag'].refresh_from_db()
    assert refundable('BAGGAGE', bk['bag']) == 0
    with pytest.raises(Exception):
        courier.cancel_baggage(bk['bag'], bk['admin'], treasury=bk['desk'])
    assert _refunds('BAG-B001') == [1500]


def test_baggage_cancelled_with_ticket_can_be_refunded_on_its_own(bk):
    tickets.cancel(bk['ticket'], 'Voyage annulé', bk['admin'])
    bk['bag'].refresh_from_db()
    assert courier.cancel_baggage(bk['bag'], bk['admin'], treasury=bk['desk']) == 1500
    assert _refunds('BAG-B001') == [1500]
    tickets.refund(bk['ticket'], bk['admin'], bk['desk'])
    assert _refunds('BAG-B001') == [1500]
