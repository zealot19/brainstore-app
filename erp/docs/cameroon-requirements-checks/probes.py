"""Disposable diagnostics: assertions describe observed gaps, not acceptance passes."""
import json
from datetime import timedelta
from django.test import TestCase, override_settings
from django.utils import timezone
from apps.core.models import Company, Branch
from apps.sync.schema import schema_fingerprint

@override_settings(SYNC_TOKEN='assessment-only-token', SYNC_ENABLED=False)
class RequirementGapProbes(TestCase):
    def headers(self):
        return {'HTTP_AUTHORIZATION':'Bearer assessment-only-token','HTTP_X_SCHEMA_VERSION':schema_fingerprint()}

    def test_peer_snapshot_is_not_company_scoped(self):
        first=Company.objects.create(code='ASSESS_A')
        second=Company.objects.create(code='ASSESS_B')
        response=self.client.get('/api/v1/sync/snapshot/',**self.headers())
        assert response.status_code==200
        companies={str(e.get('object_id')) for e in response.json()['changes'] if e['entity']=='core.company'}
        assert {str(first.pk),str(second.pk)} <= companies

    def test_shared_peer_can_write_master_owned_branch_config(self):
        company=Company.objects.create(code='ASSESS')
        branch=Branch.objects.create(company=company,code='HQ',name='Original',city='Douala')
        response=self.client.post('/api/v1/sync/push/',json.dumps({'changes':[{
            'entity':'core.branch','object_id':str(branch.pk),'op':'upsert',
            'version':(timezone.now()+timedelta(seconds=1)).isoformat(),
            'origin_node':'assessment-agency','payload':{'name':'Peer changed configuration'}}]}),
            content_type='application/json',**self.headers())
        assert response.status_code==200 and response.json()['failed']==0
        branch.refresh_from_db();assert branch.name=='Peer changed configuration'
