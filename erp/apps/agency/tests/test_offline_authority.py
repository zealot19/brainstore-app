"""Distributed writers must use the agency that owns the resource."""
import uuid
from types import SimpleNamespace
from apps.plateforme.services.licences import issue as issue_test_licence
import pytest
from django.core.exceptions import PermissionDenied
from django.test import override_settings
from apps.agency.tests.test_pairing import agency, offer, identity
from apps.tenancy.tests.test_owner_support import owned_company, colleague

pytestmark = pytest.mark.django_db(databases="__all__", transaction=True)

@pytest.fixture
def enrolled(agency):
    from apps.agency.pairing import redeem_pairing
    from apps.agency.tests.test_pairing import URL
    return redeem_pairing(URL, offer(agency).code, identity(), software_key=issue_test_licence(agency[0].code,"ADMIN")).installation

def test_cloud_cannot_mutate_agency_owned_capacity(enrolled):
    from apps.agency.authority import require_branch_authority
    with pytest.raises(PermissionDenied):
        require_branch_authority(enrolled.company, enrolled.branch)

def test_local_server_requires_ready_identity_and_exact_branch(enrolled):
    from apps.agency.authority import require_branch_authority
    with override_settings(AGENCY_MODE=True, AGENCY_INSTALLATION_ID=str(enrolled.pk)):
        with pytest.raises(PermissionDenied):
            require_branch_authority(enrolled.company, enrolled.branch)
        enrolled.state = "READY"
        enrolled.save(update_fields=["state"])
        require_branch_authority(enrolled.company, enrolled.branch)
        with pytest.raises(PermissionDenied):
            require_branch_authority(enrolled.company, None)
    with override_settings(AGENCY_MODE=True, AGENCY_INSTALLATION_ID=str(uuid.uuid4())):
        with pytest.raises(PermissionDenied):
            require_branch_authority(enrolled.company, enrolled.branch)

def test_revoked_local_server_is_fenced(enrolled):
    from django.utils import timezone
    from apps.agency.authority import require_branch_authority
    enrolled.state = "READY"
    enrolled.revoked_at = timezone.now()
    enrolled.save(update_fields=["state", "revoked_at"])
    with override_settings(AGENCY_MODE=True, AGENCY_INSTALLATION_ID=str(enrolled.pk)):
        with pytest.raises(PermissionDenied):
            require_branch_authority(enrolled.company, enrolled.branch)

def test_cloud_unassigned_branch_compatible(agency):
    from apps.agency.authority import require_branch_authority
    require_branch_authority(agency[0], agency[1])

def test_number_namespace_is_bounded_and_distinct():
    from apps.agency.authority import format_agency_reference
    assert format_agency_reference("A1", "2026-000001", max_length=20) == "A1-2026-000001"
    assert format_agency_reference("A2", "2026-000001", max_length=20) != "A1-2026-000001"
    with pytest.raises(ValueError):
        format_agency_reference("A1", "X" * 20, max_length=20)
    with pytest.raises(ValueError):
        format_agency_reference("", "1", max_length=20)


def test_stock_owner_gate_precedes_configuration_or_mutation(enrolled):
    from apps.business.stock import entry
    from apps.business.models import Warehouse, StockLot
    warehouse = Warehouse.objects.create(company=enrolled.company, branch=enrolled.branch, code="OFFLINE", name="Offline")
    with pytest.raises(PermissionDenied):
        entry(enrolled.company, object(), warehouse, 1, 1, "MANUAL_IN")
    assert not StockLot.objects.filter(warehouse=warehouse).exists()

def test_local_number_uses_central_namespace(enrolled):
    from apps.transport.services import next_number
    enrolled.state = "READY"
    enrolled.save(update_fields=["state"])
    with override_settings(AGENCY_MODE=True, AGENCY_INSTALLATION_ID=str(enrolled.pk)):
        number = next_number(enrolled.company, "ticket", enrolled.branch)
    assert number.startswith(enrolled.reference_namespace + "-")

def test_ticket_sale_checks_owner_before_configuration(enrolled):
    from apps.ticketing.services import sell
    trip = SimpleNamespace(company=enrolled.company, branch=enrolled.branch)
    with pytest.raises(PermissionDenied):
        sell(user=None, trip=trip, seat=1, to_station=None, trip_type="ONE_WAY", passenger={}, payment_mode="CASH", treasury=None)
