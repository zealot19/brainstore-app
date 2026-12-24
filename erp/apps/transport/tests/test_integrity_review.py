"""Financial and access regressions from the December source review."""
import pytest
from django.core.exceptions import PermissionDenied
from django.http import Http404
from django.test import RequestFactory
from django.urls import reverse
from django.db.models import Sum
from conftest import H
from tests_support.booking import setup_booking
from apps.core.errors import BusinessError

@pytest.fixture
def bk(seeded, admin_client):
    return setup_booking(seeded)

def sell(client, bk, seat=1, **kw):
    data = dict(trip=bk['trip'].pk, dest=bk['stations']['YDE'].pk, tt='ONE_WAY', seat=seat,
                name='Review Passenger', mode='CASH', desk=bk['desk'].pk, received='6000')
    data.update(kw)
    return client.post(reverse('ticketing:sell'), data, **H)

def test_stale_cancelled_ticket_cannot_refund_twice(bk, admin_client):
    from apps.ticketing.models import Ticket
    from apps.ticketing import services as svc
    from apps.treasury.models import Operation
    assert sell(admin_client, bk).status_code == 200
    t = Ticket.objects.get(trip=bk['trip'], seat_number=1)
    svc.cancel(t, 'Demande du voyageur', bk['admin'])
    stale = Ticket.objects.get(pk=t.pk)
    amount = svc.refund(t, bk['admin'])
    with pytest.raises(BusinessError): svc.refund(stale, bk['admin'])
    assert Operation.objects.filter(source='REFUND', source_ref=t.number).aggregate(s=Sum('amount'))['s'] == amount

def test_stale_reservation_cannot_collect_balance_twice(bk, admin_client):
    from apps.ticketing.models import Ticket
    from apps.ticketing import services as svc
    assert sell(admin_client, bk, reserve='1', received='').status_code == 200
    t = Ticket.objects.get(trip=bk['trip'], seat_number=1)
    stale = Ticket.objects.get(pk=t.pk)
    svc.pay_balance(t, bk['admin'])
    with pytest.raises(BusinessError): svc.pay_balance(stale, bk['admin'])
    assert t.payments.aggregate(s=Sum('amount'))['s'] == 6000

def test_return_rejects_wrong_direction(bk, admin_client):
    from apps.ticketing.models import Ticket
    from apps.ticketing import services as svc
    from apps.trips.models import Trip
    assert sell(admin_client, bk, tt='RETURN', received='11000').status_code == 200
    t = Ticket.objects.get(trip=bk['trip'], seat_number=1).return_leg
    target = Trip.objects.get(pk=bk['trip'].pk)
    target.pk, target.number, target.vehicle = None, 'WRONG-RETURN', None
    target.save()
    with pytest.raises(BusinessError): svc.assign_return(t, target, bk['admin'])

@pytest.mark.parametrize('seat', ['abc', '²', '-1', '9' * 5000])
def test_malformed_sale_seat_is_rejected(bk, admin_client, seat):
    assert sell(admin_client, bk, seat).status_code in (400, 409)

def test_missing_hold_seat_is_rejected(bk, admin_client):
    r = admin_client.post(reverse('ticketing:hold', args=[bk['trip'].pk]), {}, **H)
    assert r.status_code == 409

def test_latecomer_action_requires_privilege(bk):
    from apps.trips.screens import TripScreen
    rq = RequestFactory().post('/unused', {'action': 'no_show'})
    rq.company, rq.user = bk['trip'].company, bk['admin']
    rq.user.has_priv = lambda code: False
    with pytest.raises(PermissionDenied): TripScreen().latecomers_view(rq, bk['trip'].pk)

def test_ticket_sale_cannot_bypass_branch_scope(bk):
    from apps.ticketing.views import sell as sale_view
    from apps.core.models import Branch
    other = Branch.objects.create(company=bk['trip'].company, code='OTHER', name='Other branch')
    trip = bk['trip']; trip.branch = other; trip.save(update_fields=['branch'])
    start = trip.route.from_station; start.branch = other; start.save(update_fields=['branch'])  # departure belongs to OTHER too
    rq = RequestFactory().post('/unused', {'trip': trip.pk, 'dest': bk['stations']['YDE'].pk, 'seat': '1', 'name': 'X', 'reserve': '1'})
    rq.company, rq.branch, rq.user = trip.company, bk['branch'], bk['admin']
    rq.user.is_superuser = False
    rq.user.has_priv = lambda code: code != 'BOOKING.portee.all_branches'
    rq.user.branches.set([bk['branch']])
    with pytest.raises(Http404): sale_view(rq)

def parcel(bk, **kw):
    from apps.courier.models import Parcel
    from apps.transport.models import ParcelType
    data = dict(company=bk['trip'].company, number='REVIEW', branch=bk['branch'], route=bk['route'], to_station=bk['stations']['YDE'],
                type=ParcelType.objects.get(company=bk['trip'].company, code='STD'), sender_name='S', sender_phone='1',
                recipient_name='R', recipient_phone='2', description='x', status='RECEIVED', price=500, payment_mode='ON_ARRIVAL')
    data.update(kw)
    return Parcel.objects.create(**data)

def test_stale_parcel_cannot_collect_delivery_twice(bk):
    from apps.courier.models import Parcel
    from apps.courier.services import deliver
    p = parcel(bk); stale = Parcel.objects.get(pk=p.pk)
    deliver(p, 'ID', bk['admin'], bk['desk'])
    with pytest.raises(BusinessError): deliver(stale, 'ID', bk['admin'], bk['desk'])
    assert p.payments.aggregate(s=Sum('amount'))['s'] == 500

def test_negative_home_delivery_fee_rejected(bk):
    from apps.courier.services import deliver
    p = parcel(bk)
    with pytest.raises(BusinessError): deliver(p, 'ID', bk['admin'], bk['desk'], 'Home', -500)
    assert not p.payments.exists()

def test_bad_parcel_receive_count_rejected(bk, admin_client):
    p = parcel(bk, status='SHIPPED', trip=bk['trip'])
    bk['trip'].status = 'ARRIVED'; bk['trip'].save(update_fields=['status'])
    r = admin_client.post(reverse('courier:receive'), {'parcel': p.pk, 'received': 'abc', 'lost': 0, 'damaged': 0}, **H)
    assert r.status_code == 400

def test_stale_cash_session_cannot_close_twice(bk):
    from apps.treasury.models import CashSession, Operation
    from apps.treasury.services import close_cash_session
    session = bk['session']; stale = CashSession.objects.get(pk=session.pk)
    close_cash_session(session, bk['admin'], {'B1000': 1})
    with pytest.raises(BusinessError): close_cash_session(stale, bk['admin'], {'B1000': 1})
    assert Operation.objects.filter(session=session, source='CASH_GAP').count() == 1

@pytest.mark.parametrize('lines', [{'B1000': -1}, {'INVENTED': 5000}])
def test_cash_count_rejects_negative_and_unknown_lines(bk, lines):
    from apps.treasury.services import close_cash_session
    with pytest.raises(BusinessError): close_cash_session(bk['session'], bk['admin'], lines)
    bk['session'].refresh_from_db()
    assert bk['session'].status == 'OPEN'

def test_round_trip_balance_payment_activates_return(bk, admin_client):
    from apps.ticketing.models import Ticket
    from apps.ticketing.services import pay_balance
    assert sell(admin_client, bk, tt='RETURN', reserve='1', received='').status_code == 200
    t = Ticket.objects.get(trip=bk['trip'], seat_number=1)
    pay_balance(t, bk['admin'])
    t.return_leg.refresh_from_db()
    assert t.return_leg.status == 'PAID'

def test_trip_cancellation_cancels_open_return_and_baggage(bk, admin_client):
    from apps.ticketing.models import Ticket
    from apps.trips.services import cancel
    from apps.courier.models import Baggage
    from apps.transport.models import ParcelType
    assert sell(admin_client, bk, tt='RETURN', received='11000').status_code == 200
    t = Ticket.objects.get(trip=bk['trip'], seat_number=1)
    bag = Baggage.objects.create(company=t.company, branch=bk['branch'], number='BAG', trip=bk['trip'], ticket=t,
                                owner_name='X', phone='1', type=ParcelType.objects.get(company=t.company, code='STD'))
    cancel(bk['trip'], 'Cancelled', bk['admin'])
    t.return_leg.refresh_from_db(); bag.refresh_from_db()
    assert t.return_leg.status == 'CANCELLED'
    assert bag.status == 'CANCELLED'

def test_departure_control_cannot_bypass_start_privilege(bk):
    from apps.trips.views import control
    rq = RequestFactory().post('/unused', {'action': 'start'}, HTTP_X_REQUESTED_WITH='fetch')
    rq.company, rq.user = bk['trip'].company, bk['admin']
    rq.GET = {'date': bk['trip'].local_departure.date().isoformat(), 'trip': str(bk['trip'].pk)}
    rq.user.has_priv = lambda code: code != 'BOOKING.voyages.start'
    assert control(rq).status_code == 400

def test_stale_customer_cannot_redeem_gift_twice(bk):
    from apps.ticketing.models import Customer
    from apps.ticketing.services import give_gift
    from apps.transport.services import settings_for
    need = settings_for(bk['trip'].company).points_for_gift
    c = Customer.objects.create(company=bk['trip'].company, phone='+237690000001', name='X', points=need)
    stale = Customer.objects.get(pk=c.pk)
    give_gift(c, bk['admin'])
    with pytest.raises(BusinessError): give_gift(stale, bk['admin'])
    assert c.moves.filter(reason='GIFT').count() == 1

def test_payment_cannot_use_stale_closed_session(bk, admin_client):
    from apps.ticketing.models import Ticket
    from apps.treasury.services import close_cash_session, record_payment
    assert sell(admin_client, bk).status_code == 200
    t = Ticket.objects.get(trip=bk['trip'], seat_number=1)
    stale = bk['session']
    from apps.treasury.models import CashSession
    close_cash_session(CashSession.objects.get(pk=stale.pk), bk['admin'], {'B1000': 6})
    with pytest.raises(BusinessError):
        record_payment(t.company, 'TICKET', t, 6000, 'CASH', bk['desk'], bk['admin'], stale)
    assert t.payments.count() == 1

def test_refunded_trip_ledger_does_not_deduct_refund_twice(bk, admin_client):
    from apps.ticketing.models import Ticket
    from apps.ticketing import services as svc
    from apps.trips.services import ledger
    assert sell(admin_client, bk).status_code == 200
    t = Ticket.objects.get(trip=bk['trip'], seat_number=1)
    svc.cancel(t, 'Voyage annulé', bk['admin']); svc.refund(t, bk['admin'])
    result = ledger(bk['trip'])
    assert result['gross'] == 0
    assert result['fees'] == 0
    assert result['partner_net'] == 0

@pytest.mark.parametrize('action', ['gift', 'reset'])
def test_loyalty_mutations_require_post(bk, admin_client, action):
    from apps.ticketing.models import Customer
    c = Customer.objects.create(company=bk['trip'].company, phone='+237690000001', name='X', points=1000)
    response = admin_client.get(reverse('bk-clients-' + action, args=[c.pk]), **H)
    assert response.status_code in (404, 405)
    c.refresh_from_db(); assert c.points == 1000

@pytest.mark.parametrize(('text', 'expected'), [('', 0), ('^' * 81, 2), ('😀' * 36, 2)])
def test_sms_segment_count_matches_encoded_length(text, expected):
    from apps.sms.services import segments
    assert segments(text) == expected

@pytest.mark.parametrize(('screen_name', 'method'), [('BaggageScreen', 'label_view'), ('ParcelScreen', 'receipt_view'), ('ParcelScreen', 'track_view'), ('CustomerScreen', 'history_view')])
def test_custom_record_previews_require_read(bk, screen_name, method):
    from apps.courier import screens as courier_screens
    from apps.ticketing import screens as ticket_screens
    screen = getattr(courier_screens, screen_name, None) or getattr(ticket_screens, screen_name)
    rq = RequestFactory().get('/unused', HTTP_X_REQUESTED_WITH='fetch')
    rq.company, rq.user = bk['trip'].company, bk['admin']
    rq.user.has_priv = lambda code: False
    with pytest.raises(PermissionDenied): getattr(screen(), method)(rq, bk['trip'].pk)

def test_sms_dispatch_preserves_credit_topup_during_send(bk, monkeypatch):
    from apps.sms.models import SmsMessage
    from apps.sms import services as svc
    acc = svc.account_for(bk['trip'].company)
    acc.provider, acc.balance = 'HTTP', 5
    acc.save()
    message = SmsMessage.objects.create(company=acc.company, to_phone='+237690000001', body='X', segments=1)
    def provider(_acc, _message):
        svc.topup(acc.company, bk['admin'], 10)
        return True, 'provider-id'
    monkeypatch.setattr(svc, '_provider_send', provider)
    svc.dispatch([message.pk])
    acc.refresh_from_db()
    assert acc.balance == 14
