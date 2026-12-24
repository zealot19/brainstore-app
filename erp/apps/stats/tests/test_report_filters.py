import pytest
from django.urls import reverse

from apps.stats.filters import report_filters
from tests_support.booking import setup_booking


@pytest.fixture
def bk(seeded, admin_client):
    from apps.ticketing.services import sell
    from apps.transport.models import Route
    b = setup_booking(seeded)
    for seat in (1, 2):
        sell(user=b['admin'], trip=b['trip'], seat=seat, to_station=b['stations']['YDE'], trip_type='ONE_WAY',
             passenger={'name': f'P{seat}'}, payment_mode='CASH', treasury=b['desk'])
    other = Route.objects.create(company=seeded, code='OTHER-R', label='Other', from_station=b['route'].from_station,
                                 to_station=b['stations']['YDE'])
    b['other_route'] = other
    return b


def _report(client, key, **params):
    day = params.pop('day')
    return client.get(reverse('stats:report', args=[key]), {'du': day, 'au': day, **params})


def test_ticket_report_filters_by_route_vehicle_class_and_cashier(admin_client, bk):
    from django.utils import timezone
    day = timezone.localdate().isoformat()
    rows = lambda **p: _report(admin_client, 'billets', day=day, **p).context['rows']
    assert sum(r['n'] for r in rows()) == 2
    assert sum(r['n'] for r in rows(trajet=bk['route'].pk)) == 2
    assert rows(trajet=bk['other_route'].pk) == []
    assert sum(r['n'] for r in rows(categorie=bk['cls'].pk, caissier=bk['admin'].pk)) == 2
    if bk['trip'].vehicle_id:
        assert sum(r['n'] for r in rows(vehicule=bk['trip'].vehicle_id)) == 2


def test_report_shows_applied_filters_and_only_relevant_choices(admin_client, bk):
    from django.utils import timezone
    day = timezone.localdate().isoformat()
    response = _report(admin_client, 'recettes', day=day, trajet=bk['other_route'].pk)
    assert response.context['applied'] == [f"Trajet : {bk['other_route'].code} · Other"]
    assert response.context['total']['montant'] == 0
    names = [f['name'] for f in response.context['filters']]
    assert 'trajet' in names and 'caissier' in names
    assert report_filters('sessions') == ['agence', 'caisse', 'caissier']
    assert 'trajet' not in report_filters('flux')


def test_launcher_lists_filters_per_report(admin_client, bk):
    html = admin_client.get(reverse('stats:launcher')).content.decode()
    assert 'data-filters="agence,trajet,categorie,vehicule,destination,caisse,caissier,mode"' in html
    assert 'data-filter="vehicule"' in html
