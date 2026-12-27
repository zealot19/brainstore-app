"""Company settings only flow down: an agency must refuse to edit them, never keep them silently."""
import pytest
from django.core.exceptions import PermissionDenied
from django.test import override_settings

from apps.sync import membership
from apps.sync.capture import suspend_capture
from apps.sync.guard import _readonly_here
from apps.sync.security import _WRITABLE
from apps.transport.models import Station

# AGENCY_MODE also needs an agency tenant scope; the guard reads the node role.
AGENCY = dict(SYNC_ENABLED=True, NODE_ROLE="agency")


def test_agency_refuses_to_create_a_station(seeded):
    with override_settings(**AGENCY), pytest.raises(PermissionDenied, match="se gère en ligne"):
        Station.objects.create(company=seeded, code="KRI", label="Kribi")
    assert not Station.objects.filter(code="KRI").exists()


def test_downloaded_station_still_applies_at_the_agency(seeded):
    with override_settings(**AGENCY), suspend_capture():
        Station.objects.create(company=seeded, code="KRI", label="Kribi")
    assert Station.objects.filter(code="KRI").exists()


def test_platform_still_edits_stations(seeded):
    with override_settings(AGENCY_MODE=False, SYNC_ENABLED=True, NODE_ROLE="master"):
        Station.objects.create(company=seeded, code="KRI", label="Kribi")


def test_every_synced_table_is_either_uploaded_or_read_only_at_the_agency():
    with override_settings(**AGENCY):
        for model in membership.syncable_models():
            label = model._meta.label_lower
            if label in _WRITABLE:
                continue
            assert _readonly_here(label) or label in {"iam.user", "core.attachment", "messagerie.mailserver", "messagerie.mailaccount"}, label


@pytest.mark.parametrize("label", ["trips.trip", "ticketing.ticket", "courier.parcel", "treasury.cashsession",
                                   "treasury.payment", "espace.task"])
def test_daily_agency_work_stays_writable(label):
    with override_settings(**AGENCY):
        assert not _readonly_here(label)
