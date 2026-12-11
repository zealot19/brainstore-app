from datetime import timedelta, time
from decimal import Decimal

import pytest
from django.utils import timezone

from tests_support.booking import setup_booking


@pytest.fixture
def bk(seeded, admin_client):
    return setup_booking(seeded)


def test_generation_respects_inclusive_dates_and_copies_catalogs(bk):
    from apps.transport.models import TimeBand, VoyageType
    from apps.trips.models import ScheduleSlot
    from apps.trips.services import generation_plan, generate
    day = timezone.localdate() + timedelta(days=5)
    band = TimeBand.objects.create(company=bk['trip'].company, code='AM', label='Morning', start_time=time(6), end_time=time(12))
    typ = VoyageType.objects.create(company=band.company, code='ADD', label='Additif')
    slot = ScheduleSlot.objects.create(company=band.company, route=bk['route'], fare_class=bk['cls'], seat_map=bk['seat_map'],
        weekdays=list(range(1, 8)), departs_at=time(8), arrives_at=time(12), valid_from=day, valid_to=day,
        time_band=band, voyage_type=typ)
    plan, _ = generation_plan(band.company, day-timedelta(days=1), day+timedelta(days=1))
    assert len(plan) == 1 and plan[0][0] == slot
    made, _, _ = generate(band.company, day, day, bk['admin'])
    assert made[0].time_band == band and made[0].voyage_type == typ


def test_dated_loyalty_uses_rule_for_sale_and_snapshot_reversal(bk):
    from apps.transport.models import LoyaltyRule
    from apps.ticketing.models import Customer, Ticket
    from apps.ticketing.services import earn_points, reverse_points
    day = timezone.localdate()
    co = bk['trip'].company
    LoyaltyRule.objects.create(company=co, label='Old', valid_to=day-timedelta(days=1), points_one_way=99)
    rule = LoyaltyRule.objects.create(company=co, label='Current', valid_from=day, valid_to=day, points_one_way=7)
    c = Customer.objects.create(company=co, code='C1', name='Client', phone='677000099')
    t = Ticket.objects.create(company=co, number='RULE', route=bk['route'], from_station=bk['stations']['BTA'],
        to_station=bk['stations']['YDE'], fare_class=bk['cls'], customer=c, passenger_name='Client', payment_mode='CASH')
    earn_points(t)
    assert t.points == 7
    rule.points_one_way = 99
    rule.save()
    reverse_points(t)
    c.refresh_from_db()
    assert c.points == 0


def test_fare_currency_converts_to_local_and_missing_rate_blocks(bk):
    from apps.core.models import Currency, ExchangeRate
    from apps.core.errors import BusinessError
    from apps.transport.services import fare_amount
    f = bk['route'].fares.first()
    f.currency = 'XTS'
    f.price = 10
    with pytest.raises(BusinessError):
        fare_amount(f, bk['route'], bk['stations']['YDE'])
    cur = Currency.objects.create(company=f.company, code='XTS', name='Test currency')
    ExchangeRate.objects.create(currency=cur, rate=Decimal('655.957'))
    assert fare_amount(f, bk['route'], bk['stations']['YDE']) == (6560, 0)


def test_expiry_snapshot_blocks_boarding_without_changing_money(bk):
    from apps.ticketing.services import sell, board
    from apps.transport.services import settings_for
    from apps.core.errors import BusinessError
    st = settings_for(bk['trip'].company)
    st.ticket_expiry_days = 2
    st.save()
    t, _ = sell(user=bk['admin'], trip=bk['trip'], seat=1, to_station=bk['stations']['YDE'], trip_type='ONE_WAY',
        passenger={'name':'Client'}, payment_mode='CASH', treasury=bk['desk'])
    assert t.expires_at is not None
    t.expires_at = timezone.now()-timedelta(seconds=1)
    t.save()
    with pytest.raises(BusinessError):
        board(t, bk['admin'])
    t.refresh_from_db()
    assert t.status == 'PAID' and t.paid_amount == 6000


def test_auto_transition_delays_are_inclusive(bk):
    from apps.transport.services import settings_for
    from apps.trips.services import run_auto_transitions
    now = timezone.now()
    st = settings_for(bk['trip'].company)
    st.departure_delay_hours = Decimal('2')
    st.arrival_delay_hours = Decimal('3')
    st.predeparture_check_required = False
    st.save()
    t = bk['trip']
    t.status_mode = 'AUTO'
    t.departs_at = now-timedelta(hours=2)
    t.arrives_at = now+timedelta(hours=1)
    t.save()
    assert not run_auto_transitions(now-timedelta(seconds=1))
    assert run_auto_transitions(now)[0][1] == 'start'
    assert not run_auto_transitions(t.arrives_at+timedelta(hours=3)-timedelta(seconds=1))
    assert run_auto_transitions(t.arrives_at+timedelta(hours=3))[0][1] == 'arrive'


def test_seed_adds_operational_types_without_replacing_user_default(bk):
    from apps.transport.models import VoyageType
    from apps.transport.seeds import seed_company
    co = bk['trip'].company
    custom = VoyageType.objects.create(company=co, code='CUSTOM', label='Custom', is_default=True)
    seed_company(co)
    seed_company(co)
    assert set(VoyageType.objects.filter(company=co).values_list('code', flat=True)) >= {'DEPART', 'COMPLEMENT', 'ADDITIF'}
    assert VoyageType.objects.get(company=co, is_default=True) == custom


def test_schedule_editor_rejects_cross_company_catalog_and_invalid_period(bk):
    from types import SimpleNamespace
    from apps.core.models import Company
    from apps.transport.models import TimeBand
    from apps.trips.forms import ScheduleForm
    other = Company.objects.create(code='OTHER')
    band = TimeBand.objects.create(company=other, code='AM', label='AM', start_time=time(6), end_time=time(12))
    form = ScheduleForm(data={'route': bk['route'].pk, 'fare_class':bk['cls'].pk, 'seat_map':bk['seat_map'].pk,
        'weekdays':['1'], 'departs_at':'08:00', 'arrives_at':'12:00', 'status':'ACTIVE', 'time_band':band.pk,
        'valid_from':'2026-12-11','valid_to':'2026-12-10'}, request=SimpleNamespace(company=bk['trip'].company))
    assert not form.is_valid()
    assert 'time_band' in form.errors and 'valid_to' in form.errors


def test_category_revenue_snapshots_preserve_zero_and_explicit_override(bk):
    from apps.trips.models import Trip
    from apps.trips.services import category_commission_rate, save_trip
    bus = bk['bus']
    bus.ticket_retention_rate = 0
    bus.parcel_retention_rate = 30
    bus.baggage_retention_rate = 20
    bus.save()
    original = bk['trip']
    trip = Trip(company=original.company, route=bk['route'], fare_class=bk['cls'], seat_map=bk['seat_map'], vehicle=bus,
        departs_at=original.departs_at+timedelta(days=10), arrives_at=original.arrives_at+timedelta(days=10))
    save_trip(trip, True, bk['admin'])
    assert category_commission_rate(trip, 'TICKET') == 0
    assert category_commission_rate(trip, 'PARCEL') == 30
    bus.parcel_retention_rate = 90
    bus.save()
    trip.refresh_from_db()
    assert category_commission_rate(trip, 'PARCEL') == 30
    trip2 = Trip(company=original.company, route=bk['route'], fare_class=bk['cls'], seat_map=bk['seat_map'], vehicle=bus,
        retention_rate=5, departs_at=original.departs_at+timedelta(days=11), arrives_at=original.arrives_at+timedelta(days=11))
    save_trip(trip2, True, bk['admin'])
    assert category_commission_rate(trip2, 'PARCEL') == 5
    trip2.retention_rate = 9
    save_trip(trip2, False, bk['admin'])
    assert category_commission_rate(trip2, 'PARCEL') == 9


def test_existing_trip_rate_backfill_preserves_legacy_financial_totals(bk):
    import importlib
    from django.apps import apps
    trip = bk['trip']
    trip.revenue_rates = {}
    trip.save()
    bus = bk['bus']
    bus.ticket_retention_rate = 85
    bus.save()
    migration = importlib.import_module('apps.trips.migrations.0003_snapshot_existing_revenue_rates')
    migration.snapshot_rates(apps, None)
    trip.refresh_from_db()
    assert trip.revenue_rates == {'TICKET':'15.000', 'BAGGAGE':'15.000', 'PARCEL':'15.000'}


def test_custom_cash_mode_preserves_cash_guards_and_refund_policy(bk):
    from apps.core.errors import BusinessError
    from apps.ticketing.services import sell, penalty_for
    from apps.treasury.models import PaymentMethod, RefundPolicy, Payment
    co = bk['trip'].company
    PaymentMethod.objects.create(company=co, code='COUNTER', label='Au comptoir', mode='CASH')
    args = dict(user=bk['admin'], trip=bk['trip'], seat=1, to_station=bk['stations']['YDE'], trip_type='ONE_WAY',
        passenger={'name':'Custom'}, payment_mode='COUNTER', treasury=bk['desk'])
    with pytest.raises(BusinessError):
        sell(**args, amount_received=100)
    ticket, change = sell(**args, amount_received=10000)
    assert change == 4000
    assert ticket.get_payment_mode_display() == 'Au comptoir'
    assert Payment.objects.get(ticket=ticket).mode == 'CASH'
    RefundPolicy.objects.create(company=co, category='TICKET', value=50)
    assert penalty_for(ticket, 'Demande du voyageur') == 3000
    assert penalty_for(ticket, 'Voyage annulé') == 0
