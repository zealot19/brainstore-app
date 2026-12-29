"""QA-LOCAL-20261223-A: the cash a cashier hands over must match the till's real movements."""
import pytest

from apps.core.errors import BusinessError
from apps.treasury import services as S
from apps.treasury.models import Treasury


@pytest.fixture
def booking(seeded):
    from tests_support.booking import setup_booking
    return setup_booking(seeded, open_session=False)


def _fund(desk, amount):
    Treasury.objects.filter(pk=desk.pk).update(opening_balance=amount)
    desk.refresh_from_db()


def test_negative_opening_float_is_refused(seeded, booking):
    with pytest.raises(BusinessError) as error:
        S.open_cash_session(booking['desk'], booking['admin'], -100)
    assert error.value.code == 'FLOAT_NEGATIVE'


def test_opening_float_cannot_exceed_the_cash_in_the_till(seeded, booking):
    with pytest.raises(BusinessError) as error:
        S.open_cash_session(booking['desk'], booking['admin'], 5000)
    assert error.value.code == 'FLOAT_ABOVE_BALANCE'
    _fund(booking['desk'], 5000)
    session = S.open_cash_session(booking['desk'], booking['admin'], 5000)
    assert session.opening_float == 5000


def test_closing_with_all_cash_paid_in_leaves_the_till_at_zero(seeded, booking):
    desk, admin, main = booking['desk'], booking['admin'], booking['main']
    _fund(desk, 5000)
    session = S.open_cash_session(desk, admin, 5000)
    S.make_operation(seeded, kind='RECEIPT', group='BRANCH', treasury=desk, amount=60000, label='Ventes', user=admin,
                     session=session)
    session, _ops, _ = S.close_cash_session(session, admin, {'VOUCHER': 65000}, transfer_to=main)
    assert session.gap == 0
    assert S.balance(desk) == 0


def test_transfer_out_of_an_open_till_reduces_the_expected_cash(seeded, booking):
    desk, admin, main = booking['desk'], booking['admin'], booking['main']
    _fund(desk, 70500)
    session = S.open_cash_session(desk, admin, 70500)
    # A manager validates the transfer from Opérations, not from the cashier's session.
    S.make_operation(seeded, kind='TRANSFER', group='TRANSFER', treasury=desk, counter=main, amount=5000,
                     label='Transfert', user=admin)
    assert S.totals(session)['theoretical'] == 65500
    session, ops, explanation = S.close_cash_session(session, admin, {'VOUCHER': 65500})
    assert session.gap == 0 and not ops and explanation is None
    assert S.balance(desk) == 65500


def test_transfer_into_an_open_till_increases_the_expected_cash(seeded, booking):
    desk, admin, main = booking['desk'], booking['admin'], booking['main']
    _fund(main, 10000)
    session = S.open_cash_session(desk, admin, 0)
    S.make_operation(seeded, kind='TRANSFER', group='TRANSFER', treasury=main, counter=desk, amount=3000,
                     label='Approvisionnement', user=admin)
    assert S.totals(session)['theoretical'] == 3000


def test_refund_is_paid_from_the_refunders_own_open_till(seeded, booking):
    """DEF-010: an authorised refunder need not manage the till that sold the ticket."""
    from apps.ticketing import services as tickets
    from apps.ticketing.models import Ticket
    from apps.treasury.models import Operation
    admin, trip = booking['admin'], booking['trip']
    sold = S.open_cash_session(booking['desk'], admin, 0)
    ticket, _change = tickets.sell(user=admin, trip=trip, seat=3, to_station=booking['stations']['YDE'], trip_type='ONE_WAY',
                          passenger={'name': 'Refund'}, payment_mode='CASH', treasury=booking['desk'], amount_received=6000)
    S.close_cash_session(sold, admin, {'VOUCHER': 6000})
    own = Treasury.objects.create(company=seeded, branch=booking['branch'], code='G02', label='Guichet 2', nature='COUNTER',
                                  opening_balance=10000)
    own.managers.add(admin)
    S.open_cash_session(own, admin, 0)
    tickets.cancel(ticket, 'Voyage annulé', admin)
    assert tickets.refund(Ticket.objects.get(pk=ticket.pk), admin, own) == 6000
    assert Operation.objects.get(source='REFUND', source_ref=ticket.number).treasury == own


def test_mobile_money_and_transfer_sales_land_on_the_agency_accounts(seeded, booking):
    desk, main = booking['desk'], booking['main']
    assert S.receiving_account(desk, 'MOMO') == desk  # no Mobile Money account yet: unchanged
    momo = Treasury.objects.create(company=seeded, branch=desk.branch, kind=Treasury.MOBILE_MONEY, code='MOMO1', label='MoMo')
    bank = Treasury.objects.create(company=seeded, branch=desk.branch, kind=Treasury.BANK, code='BQ1', label='Banque')
    Treasury.objects.create(company=seeded, kind=Treasury.MOBILE_MONEY, code='MOMO-HQ', label='Siège', is_main=True)
    assert S.receiving_account(desk, 'CASH') == desk
    assert S.receiving_account(desk, 'MOMO') == momo  # the agency's own, never another agency's
    assert S.receiving_account(desk, 'TRANSFER') == bank
    from apps.treasury.models import Payment
    Payment.objects.create(company=seeded, source='TICKET', treasury=momo, amount=7000, mode='MOMO')
    assert S.balance(momo) == 7000 and S.balance(desk) == 0
