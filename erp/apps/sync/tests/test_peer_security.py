"""A replica credential is authority for one company/branch, never a global key."""
import hashlib
import json
from datetime import timedelta
from django.apps import apps
from django.test import TestCase, override_settings
from django.utils import timezone
from apps.core.models import Company, Branch
from apps.sync.schema import schema_fingerprint

@override_settings(SYNC_TOKEN='legacy-global-token')
class PeerSecurityTests(TestCase):
    def setUp(self):
        self.company=Company.objects.create(code='PEER_A')
        self.branch=Branch.objects.create(company=self.company,code='A',name='A',city='Douala')
        self.other=Company.objects.create(code='PEER_B')
        self.other_branch=Branch.objects.create(company=self.other,code='B',name='B',city='Yaoundé')

    def headers(self,token='scoped-test-token'):
        return {'HTTP_AUTHORIZATION':'Bearer '+token,'HTTP_X_SCHEMA_VERSION':schema_fingerprint()}

    def peer(self,**overrides):
        self.assertIn('syncpeer',apps.all_models['sync'],'Replication requires an explicit scoped peer identity')
        data=dict(company=self.company,branch=self.branch,node_id='test-agency',
            token_digest=hashlib.sha256(b'scoped-test-token').hexdigest(),
            read_entities=['core.company','core.branch','espace.task'],write_entities=['espace.task'],
            expires_at=timezone.now()+timedelta(days=1))
        data.update(overrides)
        return apps.get_model('sync','SyncPeer').objects.create(**data)

    def test_legacy_global_token_is_rejected(self):
        assert self.client.get('/api/v1/sync/ping/',**self.headers('legacy-global-token')).status_code==401

    def test_snapshot_contains_only_peer_company_and_branch(self):
        self.peer()
        response=self.client.get('/api/v1/sync/snapshot/',**self.headers())
        assert response.status_code==200
        changes=response.json()['changes']
        companies={e['object_id'] for e in changes if e['entity']=='core.company'}
        branches={e['object_id'] for e in changes if e['entity']=='core.branch'}
        assert companies=={str(self.company.pk)} and branches=={str(self.branch.pk)}

    def test_revocation_expiry_and_inactive_company_deny_access(self):
        peer=self.peer(revoked_at=timezone.now())
        assert self.client.get('/api/v1/sync/ping/',**self.headers()).status_code==401
        peer.revoked_at=None;peer.expires_at=timezone.now()-timedelta(seconds=1);peer.save()
        assert self.client.get('/api/v1/sync/ping/',**self.headers()).status_code==401
        peer.expires_at=timezone.now()+timedelta(days=1);peer.save()
        self.company.is_active=False;self.company.save()
        assert self.client.get('/api/v1/sync/ping/',**self.headers()).status_code==401

    def push(self,entry):
        return self.client.post('/api/v1/sync/push/',json.dumps({'changes':[entry]}),content_type='application/json',**self.headers())

    def test_peer_cannot_write_master_owned_configuration(self):
        self.peer(write_entities=['core.branch'])
        response=self.push({'entity':'core.branch','object_id':str(self.branch.pk),'op':'upsert',
            'payload':{'name':'Injected'},'version':timezone.now().isoformat(),'origin_node':'test-agency'})
        assert response.status_code==403
        self.branch.refresh_from_db();assert self.branch.name=='A'

    def test_heartbeat_cannot_impersonate_another_branch(self):
        self.peer()
        response=self.client.post('/api/v1/sync/heartbeat/',json.dumps({'agency_id':str(self.other_branch.pk)}),content_type='application/json',**self.headers())
        assert response.status_code==403

    def test_cursor_advances_over_invisible_changes(self):
        from apps.sync.models import ChangeLog
        self.peer()
        row=ChangeLog.objects.create(entity='core.branch',object_id=self.other_branch.pk,op='upsert',
            payload={'company_id':str(self.other.pk),'name':'Private'},version=timezone.now(),origin_node='central')
        response=self.client.get('/api/v1/sync/pull/?since=0&node=someone-else',**self.headers())
        assert response.status_code==200 and response.json()['changes']==[] and response.json()['cursor']==row.pk

    def user(self,branch=None):
        from apps.iam.models import User
        branch=branch or self.branch
        return User.objects.create(company=branch.company,username='user-'+branch.code,work_email=branch.code+'@example.test',last_name='User',default_branch=branch)

    def task_entry(self,user,**changes):
        import uuid
        entry={'entity':'espace.task','object_id':str(uuid.uuid4()),'op':'upsert','origin_node':'test-agency',
            'version':timezone.now().isoformat(),'payload':{'company_id':str(self.company.pk),'user_id':str(user.pk),'title':'Offline task'}}
        entry.update(changes)
        return entry

    def test_owned_transaction_retries_keep_one_record(self):
        from apps.espace.models import Task
        self.peer();entry=self.task_entry(self.user())
        for _ in range(2):
            response=self.push(entry)
            assert response.status_code==200 and response.json()['failed']==0
        assert Task.objects.filter(pk=entry['object_id']).count()==1

    def test_cross_company_fk_and_forged_origin_are_denied(self):
        self.peer();user=self.user(self.other_branch)
        assert self.push(self.task_entry(user)).status_code==403
        assert self.push(self.task_entry(self.user(),origin_node='central')).status_code==403

    def test_same_company_other_branch_data_is_not_visible_or_reassignable(self):
        from apps.espace.models import Task
        branch=Branch.objects.create(company=self.company,code='REMOTE',name='Remote',city='Bamenda')
        user=self.user(branch)
        task=Task.objects.create(company=self.company,user=user,title='Other branch private')
        self.peer()
        changes=self.client.get('/api/v1/sync/snapshot/',**self.headers()).json()['changes']
        assert str(task.pk) not in {e['object_id'] for e in changes}
        assert self.push(self.task_entry(self.user(),object_id=str(task.pk))).status_code==403
        assert self.push(self.task_entry(user)).status_code==403

    def test_mixed_unauthorized_batch_rolls_back_all_writes(self):
        from apps.espace.models import Task
        self.peer();entry=self.task_entry(self.user())
        bad=dict(entry,entity='core.branch',object_id=str(self.branch.pk),payload={'name':'Injected'})
        response=self.client.post('/api/v1/sync/push/',json.dumps({'changes':[entry,bad]}),content_type='application/json',**self.headers())
        assert response.status_code==403 and not Task.objects.filter(pk=entry['object_id']).exists()

    def test_upstream_files_and_malformed_model_names_are_denied(self):
        self.peer();entry=self.task_entry(self.user())
        entry['payload']['__media__']={'file':{'name':'another-company/file','b64':'aA=='}}
        assert self.push(entry).status_code==403
        assert self.push(dict(entry,entity='not-a-model')).status_code==403

    def test_pull_preserves_scoped_tombstones(self):
        from apps.espace.models import Task
        from apps.sync.models import ChangeLog
        from apps.sync.capture import snapshot
        self.peer();user=self.user();obj=Task.objects.create(company=self.company,user=user,title='Deleted')
        pk=str(obj.pk);payload=snapshot(obj);obj.delete()
        row=ChangeLog.objects.create(entity='espace.task',object_id=pk,op='delete',payload=payload,
            version=timezone.now(),origin_node='central')
        changes=self.client.get('/api/v1/sync/pull/',**self.headers()).json()['changes']
        assert any(e['object_id']==pk and e['op']=='delete' for e in changes)

    def test_job_result_is_limited_to_own_branch(self):
        from apps.sync.models import OnlineBookingJob
        import uuid
        self.peer()
        job=OnlineBookingJob.objects.create(agency=self.other_branch,trip_id=uuid.uuid4(),passenger_name='Private')
        response=self.client.post('/api/v1/sync/jobs/result/',json.dumps({'job_id':str(job.pk),'status':'done'}),content_type='application/json',**self.headers())
        assert response.status_code==404
        job.refresh_from_db();assert job.status=='pending'

    def test_replication_requires_a_valid_version_and_matching_payload_timestamp(self):
        self.peer();entry=self.task_entry(self.user())
        assert self.push(dict(entry,version='invalid')).status_code==403
        assert self.push(dict(entry,version=None)).status_code==403
        entry['payload']['updated_at']='2099-01-01T00:00:00+00:00'
        assert self.push(entry).status_code==403

    def test_outbox_never_sends_other_company_or_master_owned_rows(self):
        from apps.sync import services
        from apps.sync.models import ChangeLog
        from apps.sync.capture import snapshot
        from apps.espace.models import Task
        from unittest.mock import patch
        from django.test import override_settings
        self.peer();own=Task.objects.create(company=self.company,user=self.user(),title='Own')
        foreign=Task.objects.create(company=self.other,user=self.user(self.other_branch),title='Foreign')
        for obj in [own,foreign,self.branch]:
            ChangeLog.objects.create(entity=obj._meta.label_lower,object_id=obj.pk,op='upsert',payload=snapshot(obj),
                version=timezone.now(),origin_node='test-agency')
        sent=[]
        def receive(url,token,method,body):
            sent.extend(body['changes']);return {'failed':0}
        with override_settings(NODE_ROLE='agency',NODE_ID='test-agency',NODE_AGENCY_ID=str(self.branch.pk),SYNC_TOKEN='scoped-test-token',SYNC_MASTER_URL='https://central.example'),patch('apps.sync.services.request_json',side_effect=receive):
            services.push(self.company)
        assert {e['object_id'] for e in sent}=={str(own.pk)}
        assert ChangeLog.objects.get(object_id=foreign.pk).synced_at is None

    def test_provisioning_stores_only_digest_and_revokes_immediately(self):
        import io
        from django.core.management import call_command
        stream=io.StringIO()
        call_command('sync_peer',node='provisioned-node',branch=str(self.branch.pk),read=['core.company','core.branch'],stdout=stream)
        raw=stream.getvalue().split('SYNC_TOKEN=',1)[1].splitlines()[0]
        peer=apps.get_model('sync','SyncPeer').objects.get(node_id='provisioned-node')
        assert peer.token_digest==hashlib.sha256(raw.encode()).hexdigest() and peer.token_digest!=raw
        assert self.client.get('/api/v1/sync/ping/',**self.headers(raw)).status_code==200
        call_command('sync_peer',node='provisioned-node',revoke=True,stdout=io.StringIO())
        assert self.client.get('/api/v1/sync/ping/',**self.headers(raw)).status_code==401

    def test_only_one_nonrevoked_replica_can_own_a_branch(self):
        from django.db import transaction,IntegrityError
        self.peer()
        with self.assertRaises(IntegrityError),transaction.atomic():
            self.peer(node_id='another-replica',token_digest=hashlib.sha256(b'another-token').hexdigest())

    def test_m2m_downstream_links_use_scoped_natural_identity(self):
        from apps.iam.models import User,Profile
        from apps.sync.capture import m2m_object_id
        from apps.sync.models import ChangeLog
        user=self.user();role=Profile.objects.create(company=self.company,name='Role')
        user.profiles.add(role)
        label=User.profiles.through._meta.label_lower
        peer=self.peer(read_entities=['iam.user','iam.profile',label])
        payload={'user_id':str(user.pk),'profile_id':str(role.pk)}
        pk=m2m_object_id(label,payload)
        ChangeLog.objects.create(entity=label,object_id=pk,op='upsert',payload=payload,version=timezone.now(),origin_node='central')
        response=self.client.get('/api/v1/sync/pull/',**self.headers())
        assert any(e['object_id']==pk for e in response.json()['changes'])

    def provider_operation(self):
        from apps.treasury.models import Treasury,Operation
        desk=Treasury.objects.create(company=self.company,branch=self.branch,code='MOMO',kind='MOBILE_MONEY',label='Verified merchant')
        operation=Operation.objects.create(company=self.company,treasury=desk,kind='RECEIPT',amount=10000,
            source='MOBILE_MONEY',source_ref='provider-confirmed-reference',status='VALIDATED')
        self.peer(read_entities=['core.company','core.branch','treasury.treasury','treasury.operation'],write_entities=['treasury.operation'])
        return operation

    def test_peer_cannot_relabel_and_rewrite_existing_provider_money(self):
        operation=self.provider_operation();stamp=timezone.now()+timedelta(seconds=1)
        response=self.push({'entity':'treasury.operation','object_id':str(operation.pk),'op':'upsert',
            'payload':{'source':'MANUAL','amount':1,'updated_at':stamp.isoformat()},
            'version':stamp.isoformat(),'origin_node':'test-agency'})
        assert response.status_code==403
        operation.refresh_from_db();assert operation.source=='MOBILE_MONEY' and operation.amount==10000

    def test_peer_cannot_relabel_and_delete_existing_provider_money(self):
        operation=self.provider_operation();stamp=timezone.now()+timedelta(seconds=1)
        response=self.push({'entity':'treasury.operation','object_id':str(operation.pk),'op':'delete',
            'payload':{'source':'MANUAL','updated_at':stamp.isoformat()},
            'version':stamp.isoformat(),'origin_node':'test-agency'})
        assert response.status_code==403
        operation.refresh_from_db();assert not operation.is_deleted and operation.source=='MOBILE_MONEY'

    def test_pull_never_returns_a_transferred_contracts_old_branch_payload(self):
        from datetime import date
        from apps.hr.models import Person,ContractType,Contract,Department,Position,PersonChild
        from apps.sync.models import ChangeLog
        from apps.sync.capture import snapshot
        destination=Branch.objects.create(company=self.company,code='DEST',name='Destination',city='Yaoundé')
        person=Person.objects.create(company=self.company,matricule='TRANSFER',last_name='Transfer',first_name='QA',birth_date=date(1990,1,1))
        kind=ContractType.objects.create(company=self.company,code='PERM',label='Permanent')
        department=Department.objects.create(company=self.company,code='OPS',name='Operations')
        position=Position.objects.create(company=self.company,code='STAFF',label='Staff')
        contract=Contract.objects.create(company=self.company,person=person,contract_type=kind,branch=self.branch,department=department,position=position,
            hired_on=date(2020,1,1),start_date=date(2020,1,1),base_salary=100000)
        before=ChangeLog.objects.create(entity='hr.contract',object_id=contract.pk,op='upsert',payload=snapshot(contract),
            version=contract.updated_at,origin_node='central')
        contract.branch=destination;contract.base_salary=200000;contract.save()
        after=ChangeLog.objects.create(entity='hr.contract',object_id=contract.pk,op='upsert',payload=snapshot(contract),
            version=contract.updated_at,origin_node='central')
        child=PersonChild.objects.create(person=person,full_name='Dependent QA',birth_date=date(2015,1,1))
        ChangeLog.objects.create(entity='hr.personchild',object_id=child.pk,op='upsert',payload=snapshot(child),version=child.updated_at,origin_node='central')
        from apps.treasury.models import Treasury
        private_bank=Treasury.objects.create(company=self.company,branch=self.branch,code='A-PRIVATE',kind='BANK',label='Private A')
        foreign_link=dict(snapshot(contract),bank_id=str(private_bank.pk))
        ChangeLog.objects.create(entity='hr.contract',object_id=contract.pk,op='upsert',payload=foreign_link,version=contract.updated_at,origin_node='central')
        self.peer(branch=destination,read_entities=['core.company','core.branch','hr.contract','hr.person','hr.personchild','hr.contracttype','hr.department','hr.position','treasury.treasury'])
        response=self.client.get('/api/v1/sync/pull/',**self.headers())
        assert response.status_code==200
        records=[row for row in response.json()['changes'] if row['entity']=='hr.contract']
        assert records and all(row['payload']['branch_id']==str(destination.pk) for row in records)
        assert all(row['payload']['base_salary']==200000 for row in records)
        assert all(row['payload']['bank_id'] is None for row in records)
        assert any(row['object_id']==str(child.pk) for row in response.json()['changes'])
        assert response.json()['cursor']>=after.pk
        snapshot_response=self.client.get('/api/v1/sync/snapshot/',**self.headers())
        assert any(row['object_id']==str(child.pk) for row in snapshot_response.json()['changes'])
