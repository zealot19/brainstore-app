"""Synchronization validates its protocol before modifying local records."""
import json

import pytest
from django.core.exceptions import ValidationError
from django.utils import timezone

from apps.core.models import Branch, Company
from apps.sync.apply import apply_change
from apps.sync.schema import schema_fingerprint


@pytest.mark.parametrize("payload", [[], "invalid", {"changes": [1]}, {"changes": "bad"}])
def test_push_rejects_invalid_shapes(db, settings, client, payload):
    from tests_support.sync import provision_peer
    company=Company.objects.create(code="BOUNDARY")
    branch=Branch.objects.create(company=company,code="HQ",name="HQ",city="Douala")
    provision_peer(company,branch)
    response = client.post("/api/v1/sync/push/", json.dumps(payload), content_type="application/json",
                           HTTP_AUTHORIZATION="Bearer test-scoped-peer-credential", HTTP_X_SCHEMA_VERSION=schema_fingerprint())
    assert response.status_code == 400


def test_sync_cannot_modify_instance_local_models(db):
    with pytest.raises(ValidationError):
        apply_change({"entity": "sessions.session", "object_id": "injected", "op": "upsert",
                      "payload": {"session_data": "data", "expire_date": timezone.now().isoformat()}})


def test_out_of_order_delete_does_not_remove_newer_row(db):
    company = Company.objects.create(code="SYNC")
    branch = Branch.objects.create(company=company, code="HQ", name="Headquarters", city="Douala")
    result = apply_change({"entity": "core.branch", "object_id": str(branch.pk), "op": "delete",
                           "version": "2000-01-01T00:00:00+00:00"})
    assert result == "skipped"
    assert Branch.objects.filter(pk=branch.pk).exists()
