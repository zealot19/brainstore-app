"""A failed synchronization entry must remain eligible for retry."""
import uuid

import pytest
from django.utils import timezone

from apps.core.models import Company
from apps.sync import services
from apps.sync.models import ChangeLog, SyncBatch, SyncCursor


@pytest.fixture
def agency(db, settings):
    settings.NODE_ROLE = "agency"
    settings.SYNC_MASTER_URL = "https://central.example/api/v1"
    settings.SYNC_TOKEN = "test-peer-token"
    return Company.objects.create(code="SYNC-TEST")


def test_push_does_not_acknowledge_failed_batch(agency, monkeypatch):
    row = ChangeLog.objects.create(entity="core.branch", object_id=uuid.uuid4(), op="upsert",
                                   payload={}, version=timezone.now(), origin_node=services.node_id())
    monkeypatch.setattr(services, "request_json", lambda *a, **kw: {"received": 1, "applied": 0, "failed": 1})
    batch = services.push(agency)
    row.refresh_from_db()
    assert row.synced_at is None
    assert batch.status == SyncBatch.PARTIAL


def test_pull_does_not_advance_past_failed_entry(agency, monkeypatch):
    cursor = SyncCursor.get()
    monkeypatch.setattr(services, "request_json", lambda *a, **kw: {
        "changes": [{"entity": "no_such_app.object", "object_id": str(uuid.uuid4()), "op": "upsert"}],
        "cursor": cursor.pull_cursor + 50})
    batch = services.pull(agency)
    cursor.refresh_from_db()
    assert cursor.pull_cursor == 0
    assert batch.ops_error == 1
