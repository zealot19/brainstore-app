"""A refreshed profile link re-created in the cloud replaces its local twin (CI: iam.profilefunction clash)."""
import json
import uuid

import pytest
from django.core import serializers
from django.core.exceptions import ValidationError

from apps.agency.module_refresh import _adopt_cloud_row


@pytest.fixture
def link(seeded):
    from apps.iam.models import FunctionCatalog, Profile, ProfileFunction
    profile = Profile.objects.filter(company=seeded).first()
    function = FunctionCatalog.objects.exclude(pk__in=ProfileFunction.objects.filter(profile=profile).values('function')).first()
    local = ProfileFunction.objects.create(profile=profile, function=function)
    row = json.loads(serializers.serialize('json', [local]))[0]
    row['pk'] = str(uuid.uuid4())
    entry, = serializers.deserialize('json', json.dumps([row]))
    return ProfileFunction, local, entry


def test_cloud_link_replaces_local_twin(link):
    model, local, entry = link
    assert _adopt_cloud_row(model, 'iam.profilefunction', entry, {'installation_id': str(uuid.uuid4())})
    assert not model.objects.filter(pk=local.pk).exists()
    assert model.objects.filter(pk=entry.object.pk, profile=local.profile, function=local.function).exists()


def test_local_twin_with_pending_upload_stops_reconciliation(link):
    from apps.sync.models import ChangeLog
    model, local, entry = link
    node = str(uuid.uuid4())
    ChangeLog.objects.filter(entity='iam.profilefunction', object_id=str(local.pk)).update(origin_node=node, synced_at=None)
    if not ChangeLog.objects.filter(entity='iam.profilefunction', object_id=str(local.pk)).exists():
        pytest.skip('capture disabled in this configuration')
    with pytest.raises(ValidationError):
        _adopt_cloud_row(model, 'iam.profilefunction', entry, {'installation_id': node})
    assert model.objects.filter(pk=local.pk).exists()
