"""QA-LOCAL-20261223-A: arrival work belongs to the destination branch (DEF-005, 008, 019, 020, 022)."""
import pytest
from django.test import RequestFactory

from apps.core.errors import BusinessError
from apps.core.models import Branch
from apps.courier import services as svc
from apps.courier.models import Baggage, Parcel
from apps.transport import scope as S
from apps.transport.models import ParcelType
from apps.ticketing.models import Ticket
from tests_support.booking import setup_booking


@pytest.fixture
def bk(seeded):
    data = setup_booking(seeded)
    company = seeded
    origin = data['branch']
    destination = Branch.objects.create(company=company, code='BDA', name='Bamenda')
    yde = data['stations']['YDE']
    yde.branch = destination
    yde.save(update_fields=['branch'])
    data.update(origin=origin, destination=destination, yde=yde)
    return data


def request_for(user, *branches):
    rq = RequestFactory().get('/')
    user.is_superuser = False
    user.has_priv = lambda code: code != 'BOOKING.portee.all_branches'
    user.branches.set(branches)
    rq.user, rq.company = user, user.company
    return rq


def parcel(bk, **kw):
    data = dict(company=bk['trip'].company, number='P-QA', branch=bk['origin'], route=bk['route'], to_station=bk['yde'],
                type=ParcelType.objects.get(company=bk['trip'].company, code='STD'), sender_name='S', sender_phone='1',
                recipient_name='R', recipient_phone='2', description='x', status='SHIPPED', trip=bk['trip'], count=3,
                price=500, payment_mode='CASH')
    data.update(kw)
    return Parcel.objects.create(**data)


def test_origin_branch_cannot_receive_or_hand_over_a_parcel_for_another_branch(bk):
    p = parcel(bk)
    origin_clerk = request_for(bk['admin'], bk['origin'])
    assert S.arrival_scope(Parcel.objects.all(), origin_clerk).filter(pk=p.pk).exists()  # still visible for tracking
    assert not S.destination_scope(Parcel.objects.all(), origin_clerk).filter(pk=p.pk).exists()
    destination_clerk = request_for(bk['admin'], bk['destination'])
    assert S.destination_scope(Parcel.objects.all(), destination_clerk).filter(pk=p.pk).exists()


def test_destination_branch_finds_arrived_baggage_and_open_return(bk):
    ticket = Ticket.objects.create(company=bk['trip'].company, branch=bk['origin'], number='T-QA', trip=bk['trip'], seat_number=4,
                                   passenger_name='P', route=bk['route'], from_station=bk['stations']['BTA'],
                                   to_station=bk['yde'], fare_class=bk['cls'], amount=6000, paid_amount=6000)
    back = Ticket.objects.create(company=bk['trip'].company, branch=bk['origin'], number='T-QA-R', trip=None,
                                 passenger_name='P', route=bk['route'], from_station=bk['yde'],
                                 to_station=bk['stations']['BTA'], fare_class=bk['cls'], is_return_leg=True, return_of=ticket)
    bag = Baggage.objects.create(company=bk['trip'].company, branch=bk['origin'], number='B-QA', trip=bk['trip'], ticket=ticket,
                                 owner_name='P', type=ParcelType.objects.get(company=bk['trip'].company, code='STD'),
                                 status=Baggage.ARRIVED)
    destination_clerk = request_for(bk['admin'], bk['destination'])
    assert S.baggage_withdrawal_scope(Baggage.objects.all(), destination_clerk).filter(pk=bag.pk).exists()
    assert S.ticket_scope(Ticket.objects.all(), destination_clerk).filter(pk=back.pk).exists()
    assert not S.ticket_scope(Ticket.objects.all(), destination_clerk).filter(pk=ticket.pk).exists()
    origin_clerk = request_for(bk['admin'], bk['origin'])
    assert S.baggage_scope(Baggage.objects.all(), origin_clerk).filter(pk=bag.pk).exists()
    assert not S.baggage_withdrawal_scope(Baggage.objects.all(), origin_clerk).filter(pk=bag.pk).exists()


def test_parcel_can_arrive_in_parts(bk):
    bk['trip'].status = 'ARRIVED'
    bk['trip'].save(update_fields=['status'])
    p = parcel(bk)
    svc.receive(p, 2, 0, 0, bk['admin'])
    p.refresh_from_db()
    assert p.status == Parcel.RECEIVED and p.expected_pieces == 1
    assert Parcel.objects.filter(svc.awaiting_receipt(), pk=p.pk).exists()
    svc.deliver(p, 'ID', bk['admin'], bk['desk'])
    p.refresh_from_db()
    assert p.status == Parcel.RECEIVED and p.delivered_count == 2  # one piece still expected
    with pytest.raises(BusinessError) as error:
        svc.receive(p, 2, 0, 0, bk['admin'])
    assert error.value.code == 'RECEIVE_PARTIAL'
    svc.receive(p, 0, 0, 1, bk['admin'])
    p.refresh_from_db()
    assert p.status == Parcel.DELIVERED and p.expected_pieces == 0
    with pytest.raises(BusinessError) as error:
        svc.deliver(p, 'ID', bk['admin'], bk['desk'])
    assert error.value.code == 'PARCEL_DELIVERED'


def test_partial_handover_refusal_names_the_setting(bk):
    p = parcel(bk, status='RECEIVED', count=2, received_count=2)
    with pytest.raises(BusinessError) as error:
        svc.deliver(p, 'ID', bk['admin'], bk['desk'], quantity=1)
    assert error.value.code == 'PARTIAL_WITHDRAWAL_OFF'


def test_paid_home_delivery_requires_an_address(bk):
    p = parcel(bk, status='RECEIVED', count=1, received_count=1)
    with pytest.raises(BusinessError) as error:
        svc.deliver(p, 'ID', bk['admin'], bk['desk'], '  ', 1000)
    assert error.value.code == 'HOME_ADDRESS_REQUIRED'
    assert not p.payments.exists()
