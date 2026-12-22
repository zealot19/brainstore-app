from datetime import timedelta

import pytest
from django.utils import timezone
from apps.agency.tests.test_pairing import agency
from apps.tenancy.tests.test_owner_support import owned_company
from apps.core.errors import BusinessError
from apps.core.models import Branch
from apps.plateforme.models import InstalledModule
from apps.plateforme.services import bundled, licences

pytestmark = pytest.mark.django_db(databases='__all__', transaction=True)


def test_branch_activation_from_catalogue_does_not_activate_other_agencies_or_company(agency):
    company, branch, owner = agency
    other = Branch.objects.create(company=company, code='BUE', name='Buea', city='Buea')
    cards = bundled.catalogue(company, branch)
    assert len(cards) == 5 and [card['code'] for card in cards if card['active']] == ['ADMIN']
    key = licences.issue(company.code, 'BOOKING')
    bundled.activate_branch_module(company, branch, 'BOOKING', key, owner)
    bundled.activate_branch_module(company, branch, 'BOOKING', key, owner)
    assert set(bundled.live_branch_licences(company, branch)) == {'BOOKING'}
    assert not bundled.live_branch_licences(company, other)
    assert [card['code'] for card in bundled.catalogue(company) if card['active']] == ['ADMIN']


@pytest.mark.parametrize('case', ['foreign', 'wrong_module', 'expired'])
def test_invalid_activation_leaves_bundled_module_locked(agency, case):
    company, branch, owner = agency
    key = licences.issue(company.code if case != 'foreign' else 'OTHER',
                         'BOOKING' if case != 'wrong_module' else 'ACCOUNTING',
                         timezone.localdate() - timedelta(days=1) if case == 'expired' else None)
    with pytest.raises(BusinessError):
        bundled.activate_branch_module(company, branch, 'BOOKING', key, owner)
    assert not InstalledModule.objects.filter(company=company, code='BOOKING').exists()
