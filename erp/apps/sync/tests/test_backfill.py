"""Online changes made while the change log was off still reach the paired agencies."""
import json
from datetime import timedelta

import pytest
from django.test import override_settings
from django.utils import timezone

from apps.core.models import Branch
from apps.sync.management.commands.sync_backfill import backfill
from apps.sync.models import ChangeLog, SyncPeer
from apps.sync.schema import schema_fingerprint
from apps.transport.models import SeatMap


def test_saas_platform_logs_changes_by_default():
    import importlib
    source = importlib.util.find_spec("config.settings.saas").origin
    assert 'SYNC_ENABLED = env_bool("SYNC_ENABLED", True)' in open(source).read()


def test_nothing_to_resend_without_a_paired_agency(seeded):
    with override_settings(SYNC_ENABLED=True):
        assert backfill() == 0


def test_change_made_with_capture_off_reaches_the_agency(seeded, client):
    from tests_support.sync import provision_peer
    provision_peer(seeded, Branch.objects.filter(company=seeded).first())
    SyncPeer.objects.update(created_at=timezone.now() - timedelta(hours=1),
                            read_entities=["core.company", "core.branch", "transport.seatmap"])
    with override_settings(SYNC_ENABLED=False):
        plan = SeatMap.objects.create(company=seeded, code="BUS70", label="Bus 70", layout=[["1", "_", "2"]])
    assert not ChangeLog.objects.filter(entity="transport.seatmap", object_id=plan.pk).exists()
    with override_settings(SYNC_ENABLED=True):
        assert backfill() > 0
    queued = ChangeLog.objects.get(entity="transport.seatmap", object_id=plan.pk, op="upsert")
    h = {"HTTP_AUTHORIZATION": "Bearer test-scoped-peer-credential", "HTTP_X_SCHEMA_VERSION": schema_fingerprint()}
    changes = json.loads(client.get(f"/api/v1/sync/pull/?since={queued.id - 1}", **h).content)["changes"]
    assert any(e["entity"] == "transport.seatmap" and e["object_id"] == str(plan.pk) for e in changes)
