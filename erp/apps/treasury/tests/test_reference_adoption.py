from datetime import timedelta
import pytest
from django.utils import timezone
from apps.core.errors import BusinessError
from apps.treasury import services as S
from apps.treasury.models import Treasury


@pytest.fixture(autouse=True)
def booking(seeded):
    from tests_support.booking import setup_booking
    return setup_booking(seeded, open_session=False)


def test_configured_count_snapshot_and_refund_bounds(seeded):
    from apps.treasury.models import Denomination, RefundPolicy
    Denomination.objects.create(company=seeded, code='CUSTOM', label='Custom', value=75)
    assert S.count_total({'CUSTOM': 2}, seeded) == 150
    RefundPolicy.objects.create(company=seeded, category='PARCEL', kind='FIXED', value=500)
    assert S.policy_amount(seeded, 'PARCEL', 200) == 200
    assert S.policy_amount(seeded, 'BAGGAGE', 200) == 200


def test_scheduling_overlap_and_duration(seeded):
    from apps.iam.models import User
    desk = Treasury.objects.filter(company=seeded, kind='CASH').first()
    user = User.objects.get(company=seeded, username='admin')
    start = timezone.now() + timedelta(days=2)
    session = S.plan_session(desk, user, start, title='Matin')
    assert session.scheduled_end > start
    with pytest.raises(BusinessError):
        S.plan_session(desk, user, start + timedelta(minutes=5))


def test_partial_handover_collects_arrival_once(seeded):
    from apps.courier.models import Parcel
    from apps.courier.services import deliver
    from apps.treasury.models import Payment, TreasurySettings
    from apps.transport.models import Route, ParcelType
    from apps.iam.models import User
    user = User.objects.get(company=seeded, username='admin')
    desk = Treasury.objects.filter(company=seeded, kind='CASH', active=True).first()
    desk.managers.add(user)
    S.open_cash_session(desk, user, 0)
    TreasurySettings.objects.create(company=seeded, partial_withdrawal=True)
    route = Route.objects.filter(company=seeded).first()
    p = Parcel.objects.create(company=seeded, number='PARTIAL', route=route, to_station=route.to_station,
        type=ParcelType.objects.filter(company=seeded).first(), count=3, received_count=3,
        status='RECEIVED', price=600, payment_mode='ON_ARRIVAL')
    deliver(p, 'ID', user, desk, quantity=1)
    p.refresh_from_db()
    assert p.status == 'RECEIVED' and p.delivered_count == 1
    deliver(p, 'ID', user, desk, quantity=2)
    p.refresh_from_db()
    assert p.status == 'DELIVERED' and p.handovers.count() == 2
    assert Payment.objects.filter(parcel=p, source='PARCEL').count() == 1
    with pytest.raises(BusinessError):
        deliver(p, 'ID', user, desk, quantity=1)


def test_count_snapshot_survives_catalog_edit(seeded):
    from apps.treasury.models import Denomination
    item = Denomination.objects.create(company=seeded, code='SNAP', label='Old', value=25)
    snapshot = S.counting_catalog(seeded)
    item.value = 100; item.save()
    assert S.count_total({'SNAP': 4}, snapshot=snapshot) == 100
    assert S.count_total({'SNAP': 4}, seeded) == 400
    with pytest.raises(BusinessError):
        S.count_total({'B10000': 1}, snapshot={})


def test_closed_session_keeps_configured_counting_snapshot(seeded, booking):
    from apps.treasury.models import Denomination
    denomination = Denomination.objects.create(company=seeded, code='CLOSED-SNAP', label='Old value', value=75)
    Treasury.objects.filter(pk=booking['desk'].pk).update(opening_balance=150)
    session = S.open_cash_session(booking['desk'], booking['admin'], 150)
    S.close_cash_session(session, booking['admin'], {'CLOSED-SNAP': 2})
    denomination.value = 100
    denomination.label = 'New value'
    denomination.save()
    session.refresh_from_db()
    assert session.count_snapshot['CLOSED-SNAP'] == ['Old value', 75]
    assert session.counted_balance == 150 and session.gap == 0
    assert S.count_total(session.count_lines, snapshot=session.count_snapshot) == 150


def test_report_exports_and_launcher(admin_client):
    from io import BytesIO
    from openpyxl import load_workbook
    for url in ['/transport/statistique/', '/transport/statistique/annuel/', '/transport/tresorerie/planification/',
                '/transport/tresorerie/remboursements/', '/transport/colisage/domicile/']:
        response = admin_client.get(url)
        assert response.status_code == 200, (url, response.status_code)
    pdf = admin_client.get('/transport/statistique/production-agences/?fmt=pdf')
    assert pdf.status_code == 200 and pdf.content.startswith(b'%PDF-1.4')
    xlsx = admin_client.get('/transport/statistique/production-agences/?fmt=xlsx')
    assert xlsx.status_code == 200
    book = load_workbook(BytesIO(xlsx.content))
    assert book.active.cell(1, 1).value == 'Agence'


def test_custom_cash_method_and_negative_balance_controls(seeded):
    from apps.treasury.models import PaymentMethod, Payment
    from apps.iam.models import User
    from apps.courier.models import Parcel
    from apps.transport.models import Route, ParcelType
    user = User.objects.get(company=seeded, username='admin')
    desk = Treasury.objects.filter(company=seeded, kind='CASH').first()
    desk.managers.add(user)
    session = S.open_cash_session(desk, user, 0)
    method = PaymentMethod.objects.create(company=seeded, code='CUSTOM', label='Cash custom', mode='CASH')
    route = Route.objects.filter(company=seeded).first()
    parcel = Parcel.objects.create(company=seeded, number='CUSTOM', route=route, to_station=route.to_station,
        type=ParcelType.objects.filter(company=seeded).first())
    payment = S.record_payment(seeded, 'PARCEL', parcel, 100, 'CUSTOM', desk, user)
    assert payment.mode == 'CASH' and S.totals(session)['parcels'] == 100
    method.mode = 'MOMO'; method.save()
    assert S.totals(session)['parcels'] == 100
    with pytest.raises(BusinessError):
        S.make_operation(seeded, kind='EXPENSE', group='BRANCH', treasury=desk, amount=101, label='Overdraw', user=user)
    desk.allow_negative_balance = True; desk.save()
    S.make_operation(seeded, kind='EXPENSE', group='BRANCH', treasury=desk, amount=101, label='Allowed', user=user)
    assert S.balance(desk) == -1


def test_exports_require_export_privilege_and_agency_scope(seeded, booking):
    from types import SimpleNamespace
    from inspect import unwrap
    from django.http import Http404
    from django.test import RequestFactory
    from apps.core.models import Branch
    from apps.stats.views import report
    from apps.stats.reports import agency_month
    from apps.treasury.models import Payment
    branch = booking['branch']
    other_branch = Branch.objects.create(company=seeded, code='ISOLATED', name='Other agency')
    other_desk = Treasury.objects.create(company=seeded, code='ISOLATED', label='Other desk', branch=other_branch)
    Payment.objects.create(company=seeded, treasury=booking['desk'], source='PARCEL', amount=100, mode='CASH')
    Payment.objects.create(company=seeded, treasury=other_desk, source='PARCEL', amount=900, mode='CASH')
    request = RequestFactory().get('/report', {'fmt': 'pdf'})
    request.company = seeded
    request.user = SimpleNamespace(is_superuser=False, has_priv=lambda code: code == 'BOOKING.statistique.read',
        branches=Branch.objects.filter(pk=branch.pk))
    with pytest.raises(Http404):
        unwrap(report)(request, 'production-agences')
    today = timezone.localdate()
    _cols, rows, total = agency_month(request, today, today)
    assert total['total'] == 100 and len(rows) == 1


def test_unified_refund_rolls_back_cancel_when_collection_session_missing(seeded, booking, admin_client):
    from apps.ticketing.models import Ticket
    from conftest import H
    route = booking['route']
    ticket = Ticket.objects.create(company=seeded, number='REFUND-ATOMIC', trip=booking['trip'],
        route=route, from_station=route.from_station, to_station=route.to_station, fare_class=booking['cls'],
        passenger_name='PASSENGER', paid_amount=1000, amount=1000, treasury=booking['desk'])
    response = admin_client.post('/transport/tresorerie/remboursements/',
        {'category': 'TICKET', 'object': ticket.pk, 'reason': 'Demande du voyageur'}, **H)
    ticket.refresh_from_db()
    assert ticket.status == 'PAID' and ticket.refunded_amount == 0
    assert ticket.penalty_amount == 0 and ticket.cancellation_reason == ''
    from apps.treasury.models import Operation
    assert not Operation.objects.filter(company=seeded, source='REFUND', source_ref=ticket.number).exists()
    assert response.status_code == 409
    assert 'session ouverte' in response.json()['error']


def test_closed_register_cannot_open_session(seeded, booking):
    from apps.treasury.models import CashSession
    Treasury.objects.filter(pk=booking['desk'].pk).update(closed=True)
    with pytest.raises(BusinessError, match='statut actuel'):
        S.open_cash_session(booking['desk'], booking['admin'], 0)
    assert not CashSession.objects.filter(treasury=booking['desk'], status='OPEN').exists()


def test_active_scheduled_session_still_blocks_overlapping_plan(seeded, booking):
    start = timezone.now()
    session = S.plan_session(booking['desk'], booking['admin'], start, title='Matin')
    S.activate_planned_session(session, booking['admin'], 0)
    with pytest.raises(BusinessError):
        S.plan_session(booking['desk'], booking['admin'], start + timedelta(minutes=30))


def test_shift_end_bounds_preserve_legacy_sessions_and_closure(seeded, booking, monkeypatch):
    from apps.treasury.models import CashSession
    session = S.open_cash_session(booking['desk'], booking['admin'], 0)
    end = session.scheduled_end
    monkeypatch.setattr(timezone, 'now', lambda: end)
    assert S.require_session(booking['admin'], booking['desk']).pk == session.pk
    monkeypatch.setattr(timezone, 'now', lambda: end + timedelta(microseconds=1))
    with pytest.raises(BusinessError) as failure:
        S.require_session(booking['admin'], booking['desk'])
    assert failure.value.code == 'SESSION_EXPIRED'
    session.refresh_from_db()
    assert session.status == CashSession.OPEN
    CashSession.objects.filter(pk=session.pk).update(scheduled_end=None)
    assert S.require_session(booking['admin'], booking['desk']).pk == session.pk
    CashSession.objects.filter(pk=session.pk).update(scheduled_end=end)
    S.close_cash_session(session, booking['admin'], {})
    session.refresh_from_db()
    assert session.status == CashSession.CLOSED


@pytest.mark.parametrize('at', ['before', 'start', 'end', 'after'])
def test_planned_session_activation_window(seeded, booking, monkeypatch, at):
    from apps.treasury.models import CashSession
    start = timezone.now() + timedelta(days=30)
    end = start + timedelta(hours=8)
    session = S.plan_session(booking['desk'], booking['admin'], start, end)
    now = {'before': start - timedelta(microseconds=1), 'start': start,
           'end': end, 'after': end + timedelta(microseconds=1)}[at]
    monkeypatch.setattr(timezone, 'now', lambda: now)
    if at in ('before', 'after'):
        with pytest.raises(BusinessError):
            S.activate_planned_session(session, booking['admin'], 0)
        session.refresh_from_db()
        assert session.status == CashSession.PLANNED
        assert not CashSession.objects.filter(treasury=booking['desk'], status=CashSession.OPEN).exists()
    else:
        S.activate_planned_session(session, booking['admin'], 0)
        assert S.require_session(booking['admin'], booking['desk']).pk == session.pk


def test_configured_paid_gift_parcel_requires_session_and_can_refund(seeded, booking):
    from apps.courier.models import Parcel
    from apps.courier.services import register_parcel, cancel_parcel
    from apps.treasury.models import PaymentMethod, Payment, Operation
    from apps.transport.models import ParcelType
    PaymentMethod.objects.update_or_create(company=seeded, code='GIFT',
        defaults={'label': 'Paid gift', 'requires_payment': True, 'mode': 'CASH'})

    def parcel():
        return Parcel(company=seeded, route=booking['route'], to_station=booking['route'].to_station,
            type=ParcelType.objects.get(company=seeded, code='STD'), sender_name='Sender', recipient_name='Recipient',
            count=1, weight=1, payment_mode='GIFT', treasury=booking['desk'])

    refused = parcel()
    with pytest.raises(BusinessError) as failure:
        register_parcel(refused, booking['admin'], branch=booking['branch'], price=500)
    assert failure.value.code == 'NO_OPEN_SESSION'
    assert not Parcel.objects.filter(pk=refused.pk).exists()
    S.open_cash_session(booking['desk'], booking['admin'], 0)
    accepted = register_parcel(parcel(), booking['admin'], branch=booking['branch'], price=500)
    payment = Payment.objects.get(parcel=accepted)
    assert payment.amount == 500 and payment.mode == 'CASH'
    cancel_parcel(accepted, 'Refund paid gift', booking['admin'])
    assert Operation.objects.get(company=seeded, source='REFUND', source_ref=accepted.number).amount == 500


def test_configured_paid_gift_baggage_can_refund(seeded, booking):
    from apps.courier.models import Baggage
    from apps.courier.services import register_baggage, cancel_baggage
    from apps.treasury.models import PaymentMethod, Payment, Operation
    from apps.transport.models import ParcelType
    PaymentMethod.objects.update_or_create(company=seeded, code='GIFT',
        defaults={'label': 'Paid gift', 'requires_payment': True, 'mode': 'CASH'})
    S.open_cash_session(booking['desk'], booking['admin'], 0)
    baggage = Baggage(company=seeded, trip=booking['trip'],
        type=ParcelType.objects.get(company=seeded, code='STD'), owner_name='Owner', phone='677000001',
        count=1, weight_kg=1, payment_mode='GIFT', treasury=booking['desk'])
    register_baggage(baggage, booking['admin'], branch=booking['branch'], price=500)
    collected = Payment.objects.get(baggage=baggage).amount
    assert collected > 0
    cancel_baggage(baggage, booking['admin'])
    assert Operation.objects.get(company=seeded, source='REFUND', source_ref=baggage.number).amount == collected


def test_failed_arrival_payment_leaves_no_partial_handover(seeded, booking):
    from apps.courier.models import Parcel
    from apps.courier.services import deliver
    from apps.treasury.models import Payment, TreasurySettings
    from apps.transport.models import ParcelType
    TreasurySettings.objects.create(company=seeded, partial_withdrawal=True)
    parcel = Parcel.objects.create(company=seeded, number='FAILED-COD', route=booking['route'],
        to_station=booking['route'].to_station, type=ParcelType.objects.filter(company=seeded).first(),
        count=3, received_count=3, status='RECEIVED', price=600, payment_mode='ON_ARRIVAL')
    with pytest.raises(BusinessError) as failure:
        deliver(parcel, 'ID', booking['admin'], booking['desk'], quantity=1)
    assert failure.value.code == 'NO_OPEN_SESSION'
    parcel.refresh_from_db()
    assert parcel.delivered_count == 0 and parcel.status == 'RECEIVED'
    assert not parcel.handovers.exists() and not Payment.objects.filter(parcel=parcel).exists()


def test_refund_lookup_hides_other_agency_reference(seeded, booking):
    from inspect import unwrap
    from types import SimpleNamespace
    from django.http import Http404
    from django.test import RequestFactory
    from apps.core.models import Branch
    from apps.ticketing.models import Ticket
    from apps.treasury.views import refund_lookup
    other = Branch.objects.create(company=seeded, code='REFUND-OTHER', name='Other')
    ticket = Ticket.objects.create(company=seeded, branch=other, number='PRIVATE-REFUND',
        route=booking['route'], from_station=booking['route'].from_station,
        to_station=booking['route'].to_station, fare_class=booking['cls'])
    request = RequestFactory().post('/refund', {'category': 'TICKET', 'object': ticket.pk})
    request.company = seeded
    request.user = SimpleNamespace(is_superuser=False,
        has_priv=lambda code: code != 'BOOKING.portee.all_branches',
        branches=Branch.objects.filter(pk=booking['branch'].pk))
    with pytest.raises(Http404):
        unwrap(refund_lookup)(request)
    ticket.refresh_from_db()
    assert ticket.status == 'PAID'


def test_completed_legacy_parcel_counter_backfill(seeded, booking):
    from importlib import import_module
    from types import SimpleNamespace
    from django.apps import apps
    from django.db import connection
    from apps.courier.models import Parcel
    from apps.transport.models import ParcelType
    shared = dict(company=seeded, route=booking['route'], to_station=booking['route'].to_station,
        type=ParcelType.objects.filter(company=seeded).first(), count=4)
    completed = Parcel.objects.create(**shared, number='LEGACY-DONE', status='DELIVERED', received_count=3)
    missing_received = Parcel.objects.create(**shared, number='LEGACY-NO-RECEIVED', status='DELIVERED', lost_count=1)
    partial = Parcel.objects.create(**shared, number='PARTIAL-KEEP', status='RECEIVED', received_count=4, delivered_count=1)
    migration = import_module('apps.courier.migrations.0007_backfill_delivered_count')
    migration.backfill_delivered_count(apps, SimpleNamespace(connection=connection))
    completed.refresh_from_db(); missing_received.refresh_from_db(); partial.refresh_from_db()
    assert completed.delivered_count == 3 and missing_received.delivered_count == 3
    assert partial.delivered_count == 1


def test_agency_production_keeps_identically_named_agencies_separate(seeded, booking):
    from types import SimpleNamespace
    from django.test import RequestFactory
    from apps.core.models import Branch
    from apps.stats.reports import agency_month
    from apps.treasury.models import Payment
    branch = booking['branch']
    other = Branch.objects.create(company=seeded, code='OTHER-NAME', name=branch.name)
    other_desk = Treasury.objects.create(company=seeded, code='OTHER-NAME', label='Other desk', branch=other)
    Payment.objects.create(company=seeded, treasury=booking['desk'], source='PARCEL', amount=100)
    Payment.objects.create(company=seeded, treasury=other_desk, source='PARCEL', amount=900)
    request = RequestFactory().get('/report')
    request.company = seeded
    request.user = SimpleNamespace(is_superuser=True)
    today = timezone.localdate()
    _columns, rows, total = agency_month(request, today, today)
    assert len(rows) == 2 and total['total'] == 1000
    assert {row['total'] for row in rows} == {100, 900}
