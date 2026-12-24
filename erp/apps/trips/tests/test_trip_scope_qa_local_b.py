"""QA-LOCAL-20261223-B · DEF-LOCAL-B-002 : un voyage planifié par une autre agence (Douala) mais qui part
d'une gare de Bamenda est visible et vendable à Bamenda ; il reste invisible pour une agence sans lien."""
import pytest
from django.test import RequestFactory

from apps.core.models import Branch
from apps.transport.scope import trip_scope
from apps.trips.models import Trip
from tests_support.booking import setup_booking


def _request(user, *branches):
    rq = RequestFactory().get('/')
    user.is_superuser = False
    user.has_priv = lambda code: code != 'BOOKING.portee.all_branches'
    user.branches.set(branches)
    rq.user, rq.company = user, user.company
    return rq


@pytest.fixture
def bk(seeded):
    data = setup_booking(seeded)
    company = seeded
    douala = Branch.objects.create(company=company, code='QDLA', name='Douala')
    bamenda = Branch.objects.create(company=company, code='QBDA', name='Bamenda')
    other = Branch.objects.create(company=company, code='QKRI', name='Kribi')
    start = data['route'].from_station
    start.branch = bamenda
    start.save(update_fields=['branch'])
    Trip.objects.filter(pk=data['trip'].pk).update(branch=douala)
    data.update(douala=douala, bamenda=bamenda, other=other)
    return data


def test_departure_branch_sees_a_trip_planned_elsewhere(bk):
    qs = Trip.objects.filter(pk=bk['trip'].pk)
    assert trip_scope(qs, _request(bk['admin'], bk['bamenda'])).exists()
    assert trip_scope(qs, _request(bk['admin'], bk['douala'])).exists()
    assert not trip_scope(qs, _request(bk['admin'], bk['other'])).exists()
