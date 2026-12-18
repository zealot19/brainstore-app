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
    from apps.core.models import Branch
    company=Company.objects.create(code="SYNC-TEST")
    branch=Branch.objects.create(company=company,code="HQ",name="HQ",city="Douala")
    settings.NODE_AGENCY_ID=str(branch.pk)
    return company


def test_push_does_not_acknowledge_failed_batch(agency, monkeypatch):
    from apps.iam.models import User
    from apps.espace.models import Task
    from apps.core.models import Branch
    from apps.sync.capture import snapshot
    branch=Branch.objects.get(company=agency)
    user=User.objects.create(company=agency,username='sender',work_email='sender@example.test',last_name='Sender',default_branch=branch)
    task=Task.objects.create(company=agency,user=user,title='Unsent task')
    row = ChangeLog.objects.create(entity="espace.task", object_id=task.pk, op="upsert",
                                   payload=snapshot(task), version=task.updated_at, origin_node=services.node_id())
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
