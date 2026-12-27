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


def test_branch_grant_allows_admin_first_and_limits_key_to_one_agency(agency, tmp_path):
    from django.test import override_settings
    from apps.agency.tests.test_pairing import URL, identity, offer
    from apps.agency.pairing import redeem_pairing
    from apps.plateforme.services.agency_entitlements import issue_agency_grant, verify_agency_grant

    company, branch, owner = agency
    installation = redeem_pairing(URL, offer(agency).code, identity(),
                                  software_key=licences.issue(company.code, 'ADMIN')).installation
    other = Branch.objects.create(company=company, code='BUE', name='Buea', city='Buea')
    key = licences.issue(company.code, 'BOOKING', max_branches=1)
    with override_settings():
        empty = issue_agency_grant(installation.peer)
        assert verify_agency_grant(empty, company.pk, branch.pk, installation.pk, empty['public_key'])['modules'] == {}
        bundled.activate_branch_module(company, branch, 'BOOKING', key, owner)
        with pytest.raises(BusinessError, match='agences'):
            bundled.activate_branch_module(company, other, 'BOOKING', key, owner)
        grant = issue_agency_grant(installation.peer)
        assert set(grant['payload']['modules']) == {'BOOKING'}


def test_first_activation_seeds_module_reference_data(agency):
    """QA-LOCAL-20261223-B · DEF-LOCAL-B-008 : une société créée en ligne reçoit les données de référence
    de chaque module à son activation (correspondances d'import, journaux, types système, barèmes)."""
    from apps.accounting.models import ImportSource, Journal
    from apps.hr.models import SalaryCategory
    from apps.transport.models import OperationType
    company, branch, owner = agency
    for code in ('BOOKING', 'HRPAYROLL', 'ACCOUNTING', 'BUSINESS'):
        bundled.activate_company_module(company, code, licences.issue(company.code, code), owner)
    assert ImportSource.objects.filter(company=company, source_code='BOOKING.TICKETS').exists()
    assert Journal.objects.filter(company=company, code='BKG').exists()
    assert OperationType.objects.filter(company=company, code='REMBRES', is_system=True).exists()
    assert SalaryCategory.objects.filter(company=company).exists()


def test_branch_inherits_live_company_licences_within_agency_limit(agency):
    company, branch, owner = agency
    other = Branch.objects.create(company=company, code='BUE', name='Buea', city='Buea')
    bundled.activate_company_module(company, 'BOOKING', licences.issue(company.code, 'BOOKING', max_branches=1), owner)
    bundled.activate_company_module(company, 'BUSINESS', licences.issue(
        company.code, 'BUSINESS', timezone.localdate() + timedelta(days=30)), owner)
    assert set(bundled.inherit_company_licences(company, branch)) == {'BOOKING', 'BUSINESS'}
    assert set(bundled.live_branch_licences(company, branch)) == {'BOOKING', 'BUSINESS'}
    # The BOOKING key allows one agency: the second branch only gets BUSINESS.
    assert bundled.inherit_company_licences(company, other) == ['BUSINESS']
    # Nothing left to add, and live branch licences are kept as they are.
    assert bundled.inherit_company_licences(company, branch) == []


def test_branch_keeps_its_own_live_licence(agency):
    company, branch, owner = agency
    own = licences.issue(company.code, 'BOOKING', timezone.localdate() + timedelta(days=10))
    bundled.activate_branch_module(company, branch, 'BOOKING', own, owner)
    bundled.activate_company_module(company, 'BOOKING', licences.issue(company.code, 'BOOKING'), owner)
    assert bundled.inherit_company_licences(company, branch) == []
    assert bundled.live_branch_licences(company, branch)['BOOKING']['expires_on'] is not None
