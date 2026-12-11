"""Vehicle category commissions are frozen when first assigned to a trip."""
from datetime import timedelta

import pytest

from apps.trips.models import Trip
from apps.trips.services import category_commission_rate, save_trip
from tests_support.booking import setup_booking


@pytest.mark.parametrize('ticket_rate, override', [(5, None), (0, None), (5, 8)])
def test_late_vehicle_assignment_snapshots_specific_rates(seeded, ticket_rate, override):
    booking = setup_booking(seeded, open_session=False)
    vehicle = booking['bus']
    vehicle.retention_rate = 15
    vehicle.ticket_retention_rate = ticket_rate
    vehicle.parcel_retention_rate = 30
    vehicle.save()
    original = booking['trip']
    trip = Trip(company=seeded, route=booking['route'], fare_class=booking['cls'],
                seat_map=booking['seat_map'], retention_rate=override,
                departs_at=original.departs_at + timedelta(days=1),
                arrives_at=original.arrives_at + timedelta(days=1))
    save_trip(trip, True, booking['admin'], branch=booking['branch'])
    assert trip.revenue_rates == {}
    trip.vehicle = vehicle
    save_trip(trip, False, booking['admin'])
    trip.refresh_from_db()
    expected = {'TICKET': ticket_rate, 'PARCEL': 30, 'BAGGAGE': 15} if override is None else dict.fromkeys(
        ['TICKET', 'PARCEL', 'BAGGAGE'], override)
    assert {kind: category_commission_rate(trip, kind) for kind in expected} == expected
    assert {kind: float(rate) for kind, rate in trip.revenue_rates.items()} == expected
    assert trip.retention_rate == (15 if override is None else override)

    # Later catalogue edits and ordinary trip edits must not reprice the snapshot.
    vehicle.ticket_retention_rate = 60
    vehicle.parcel_retention_rate = 70
    vehicle.retention_rate = 80
    vehicle.save()
    trip.refresh_from_db()
    save_trip(trip, False, booking['admin'])
    trip.refresh_from_db()
    assert {kind: category_commission_rate(trip, kind) for kind in expected} == expected
