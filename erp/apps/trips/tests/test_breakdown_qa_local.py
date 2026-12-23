"""QA-LOCAL-20261223-A DEF-021: a bus with an untreated breakdown cannot be assigned or depart."""
import pytest

from apps.core.errors import BusinessError
from apps.fleet.models import Breakdown
from apps.trips import services as svc
from tests_support.booking import setup_booking


@pytest.fixture
def bk(seeded):
    return setup_booking(seeded)


def test_open_breakdown_blocks_assignment_and_departure(bk):
    trip, bus = bk['trip'], bk['bus']
    Breakdown.objects.create(company=trip.company, vehicle=bus, description='Frein')
    with pytest.raises(BusinessError) as error:
        svc.check_vehicle(trip, bus)
    assert error.value.code == 'VEHICLE_BROKEN_DOWN'
    with pytest.raises(BusinessError) as error:
        svc.start_guards(trip)
    assert error.value.code == 'VEHICLE_BROKEN_DOWN'


def test_treated_breakdown_no_longer_blocks(bk):
    trip, bus = bk['trip'], bk['bus']
    Breakdown.objects.create(company=trip.company, vehicle=bus, description='Frein', status=Breakdown.FIXED)
    svc.check_vehicle(trip, bus)
