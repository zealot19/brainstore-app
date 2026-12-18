"""Moteur de synchro porté : capture CDC, application idempotente, LWW, points d'accès."""
import json

import pytest
from django.test import override_settings
from django.utils import timezone

from apps.core.models import Branch
from apps.sync.apply import apply_change
from apps.sync.capture import snapshot
from apps.sync.models import ChangeLog
from apps.sync.schema import schema_fingerprint


@override_settings(SYNC_ENABLED=True)
def test_capture_and_idempotent_apply(seeded):
    b = Branch.objects.create(company=seeded, code="KRI", name="Kribi", city="Kribi")
    cl = ChangeLog.objects.filter(entity="core.branch", object_id=b.pk).last()
    assert cl and cl.op == "upsert" and cl.payload["code"] == "KRI"
    entry = {"entity": "core.branch", "object_id": str(b.pk), "op": "upsert",
             "payload": dict(snapshot(b), name="Kribi (central)"), "version": timezone.now().isoformat()}
    assert apply_change(entry) == "applied"
    assert Branch.objects.get(pk=b.pk).name == "Kribi (central)"
    old = dict(entry, payload=dict(entry["payload"], name="ancien"), version="2000-01-01T00:00:00+00:00")
    assert apply_change(old) == "skipped"   # ligne locale plus récente


@override_settings(SYNC_TOKEN="secret")
def test_endpoints_require_token_and_schema(seeded, client):
    from tests_support.sync import provision_peer
    provision_peer(seeded,Branch.objects.filter(company=seeded).first())
    assert client.get("/api/v1/sync/ping/").status_code == 401
    h = {"HTTP_AUTHORIZATION": "Bearer test-scoped-peer-credential", "HTTP_X_SCHEMA_VERSION": "x"}
    assert client.get("/api/v1/sync/ping/", **h).status_code == 409
    h["HTTP_X_SCHEMA_VERSION"] = schema_fingerprint()
    assert client.get("/api/v1/sync/ping/", **h).status_code == 200
    r = client.get("/api/v1/sync/snapshot/", **h)
    assert any(e["entity"] == "core.branch" for e in json.loads(r.content)["changes"])


def test_replication_screen_on_master(admin_client):
    r = admin_client.get("/surveillance/replication/")
    assert r.status_code == 200 and "serveur central" in r.content.decode()
    r = admin_client.post("/surveillance/replication/exporter/", HTTP_X_REQUESTED_WITH="fetch")
    assert r.status_code == 400
