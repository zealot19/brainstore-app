"""Concurrent stock attempts retain evidence instead of silently dropping writes."""
from decimal import Decimal
from datetime import timedelta
import pytest
from django.utils import timezone
from django.test import override_settings
from apps.sync.apply import apply_change
from apps.sync.capture import snapshot
from apps.sync.models import SyncConflict,ChangeLog
from tests_support.business import setup_business


@pytest.fixture
def stock(seeded):
    ctx=setup_business(seeded)
    ctx['wh'].branch=ctx['branch'];ctx['wh'].save()
    return ctx,ctx['filter'].lots.get()


def incoming(lot,quantity,base=None):
    stamp=timezone.now()+timedelta(seconds=1)
    payload=dict(snapshot(lot),qty_on_hand=str(quantity),updated_at=stamp.isoformat())
    if base is not None:payload['__base_version__']=base.isoformat()
    return {'entity':'business.stocklot','object_id':str(lot.pk),'op':'upsert','payload':payload,
            'version':stamp.isoformat(),'origin_node':'stock-peer'}


def test_unknown_stock_base_retains_both_attempts_and_requires_review(stock):
    ctx,lot=stock;change=incoming(lot,7)
    assert apply_change(change)=='conflict'
    lot.refresh_from_db();assert lot.qty_on_hand==Decimal(10)
    conflict=SyncConflict.objects.get(entity='business.stocklot',object_id=str(lot.pk))
    assert conflict.company_id==lot.company_id and conflict.branch_id==ctx['branch'].pk
    assert conflict.resolution=='MANUAL' and conflict.details['remote']['payload']['qty_on_hand']=='7'
    assert conflict.details['local']['qty_on_hand']=='10.000'
    assert apply_change(change)=='conflict' and SyncConflict.objects.count()==1


def test_known_stock_base_applies_once_and_replay_keeps_balance(stock):
    _,lot=stock;change=incoming(lot,9,lot.updated_at)
    assert apply_change(change)=='applied'
    assert apply_change(change) in {'applied','ignored'}
    lot.refresh_from_db();assert lot.qty_on_hand==Decimal(9)
    assert not SyncConflict.objects.exists()


@override_settings(SYNC_ENABLED=True)
def test_local_stock_capture_remembers_the_version_it_changed(stock):
    _,lot=stock;old=lot.updated_at
    lot.qty_on_hand=9;lot.save(update_fields=['qty_on_hand','updated_at'])
    change=ChangeLog.objects.filter(entity='business.stocklot',object_id=lot.pk).latest('id')
    assert change.payload['__base_version__']==old.isoformat()


def test_provider_credentials_are_never_replica_entities():
    from apps.sync.membership import is_syncable_model
    from apps.treasury.models import MobileMoneyAccount,MobileMoneyIntent
    assert not is_syncable_model(MobileMoneyAccount) and not is_syncable_model(MobileMoneyIntent)


def test_conflicting_stock_batch_does_not_apply_its_paired_movement(stock):
    import uuid
    from apps.business.models import StockMove
    from apps.sync.services import apply_batch
    _,lot=stock
    original=lot.moves.first();payload=snapshot(original);new_id=uuid.uuid4();payload['id']=str(new_id)
    movement={'entity':'business.stockmove','object_id':str(new_id),'op':'upsert','payload':payload,
              'version':timezone.now().isoformat(),'origin_node':'stock-peer'}
    ok,failed=apply_batch([incoming(lot,7),movement])
    assert ok==0 and failed==2
    assert not StockMove.objects.filter(pk=new_id).exists()
    assert SyncConflict.objects.get().details['batch_changes']


def test_review_retains_rejected_stock_attempts_and_allows_safe_retry(stock):
    import uuid
    from apps.business.models import StockMove
    from apps.sync.services import apply_batch
    from apps.sync.conflicts import reject_stock_attempts
    _,lot=stock
    original=lot.moves.first();payload=snapshot(original);new_id=uuid.uuid4();payload['id']=str(new_id)
    movement={'entity':'business.stockmove','object_id':str(new_id),'op':'upsert','payload':payload,
              'version':timezone.now().isoformat(),'origin_node':'stock-peer'}
    changes=[incoming(lot,7),movement]
    assert apply_batch(changes)==(0,2)
    conflict=SyncConflict.objects.get()
    reject_stock_attempts(conflict,stock[0]['admin'],'Physical count checked; source transaction reconciled')
    assert apply_batch(changes)==(2,0)
    lot.refresh_from_db();assert lot.qty_on_hand==10 and not StockMove.objects.filter(pk=new_id).exists()
    conflict.refresh_from_db();assert conflict.resolved_by_id==stock[0]['admin'].pk and conflict.resolved_at


def test_replication_status_separates_company_history_and_central_targets(seeded):
    from apps.core.models import Company
    from apps.iam.models import User
    from apps.sync.models import SyncBatch
    from apps.sync.services import status,central_site
    other=Company.objects.create(code='OTHER-SYNC-STATUS')
    foreign=User.objects.create(company=other,username='foreign-sync',last_name='Other')
    batch=SyncBatch.objects.create(direction='SEND',user=foreign)
    assert batch.pk not in [row.pk for row in status(seeded)['batches']]
    assert central_site(seeded).pk!=central_site(other).pk


def test_peer_stock_aggregate_is_rejected_before_any_partial_apply(stock,client):
    import json,uuid
    from apps.business.models import StockMove
    from tests_support.sync import provision_peer
    from apps.sync.schema import schema_fingerprint
    ctx,lot=stock
    peer=provision_peer(lot.company,ctx['branch']);peer.write_entities=['business.stocklot','business.stockmove'];peer.save()
    one=incoming(lot,7);one['origin_node']='test-peer'
    original=lot.moves.first();payload=snapshot(original);new_id=uuid.uuid4();payload['id']=str(new_id)
    two={'entity':'business.stockmove','object_id':str(new_id),'op':'upsert','payload':payload,
         'version':timezone.now().isoformat(),'origin_node':'test-peer'}
    response=client.post('/api/v1/sync/push/',json.dumps({'changes':[one,two]}),content_type='application/json',
        HTTP_AUTHORIZATION='Bearer test-scoped-peer-credential',HTTP_X_SCHEMA_VERSION=schema_fingerprint())
    # Whole business aggregates are unavailable upstream until complete child
    # delivery is qualified; admission must refuse even an older peer grant.
    assert response.status_code==403
    lot.refresh_from_db();assert lot.qty_on_hand==10
    assert not StockMove.objects.filter(pk=new_id).exists()
    assert not SyncConflict.objects.exists()


def test_peer_cannot_claim_a_provider_verified_treasury_receipt(stock):
    from apps.treasury.models import Operation
    from apps.treasury.services import make_operation
    from apps.sync.security import authorize_entry
    from django.core.exceptions import PermissionDenied
    from tests_support.sync import provision_peer
    ctx,_=stock
    peer=provision_peer(ctx['admin'].company,ctx['branch']);peer.write_entities=['treasury.operation'];peer.save()
    op=make_operation(ctx['admin'].company,kind='RECEIPT',group='BRANCH',treasury=ctx['desk'],amount=100,
        label='Unverified attempt',user=ctx['admin'],source='MANUAL')
    entry={'entity':'treasury.operation','object_id':str(op.pk),'op':'upsert',
           'payload':dict(snapshot(op),source='MOBILE_MONEY'),'version':op.updated_at.isoformat(),'origin_node':'test-peer'}
    with pytest.raises(PermissionDenied):authorize_entry(peer,entry,writing=True)


def test_conflict_review_routes_require_scope_and_retain_evidence(stock,client):
    from conftest import PWD,H
    from tests_support.roles import user_with_rights
    from apps.core.models import Branch
    ctx,lot=stock;apply_change(incoming(lot,7));conflict=SyncConflict.objects.get()
    admin=ctx['admin']
    assert client.post('/connexion/',{'username':admin.username,'password':PWD}).status_code==302
    path='/surveillance/replication/conflits/'+str(conflict.pk)+'/'
    response=client.get(path)
    assert response.status_code==200 and response.json()['details']['remote']['payload']['qty_on_hand']=='7'
    response=client.post(path+'rejeter/',{'reason':'Reviewed local stock'},**H)
    assert response.status_code==400
    conflict.refresh_from_db();assert conflict.resolved_at is None
    other=Branch.objects.filter(company=lot.company).exclude(pk=ctx['branch'].pk).first()
    viewer=user_with_rights(lot.company,'other-stock-reviewer',other,['ADMIN.replication.read','ADMIN.replication.review'])
    viewer.set_password(PWD);viewer.save()
    from django.urls import reverse
    client.post(reverse('iam:logout'))
    assert client.post('/connexion/',{'username':viewer.username,'password':PWD}).status_code==302
    assert client.get(path).status_code==404


def test_bootstrap_cannot_advance_past_a_stock_conflict(stock):
    from unittest.mock import patch
    from apps.sync import services
    from apps.sync.models import SyncCursor
    ctx,lot=stock
    with override_settings(NODE_ROLE='agency',SYNC_MASTER_URL='https://central.example.test/api/v1',SYNC_TOKEN='test-peer-token'):
        with patch('apps.sync.services.request_json',return_value={'changes':[incoming(lot,7)],'cursor':999}):
            with pytest.raises(services.SyncUnavailable):services.bootstrap(lot.company)
    assert SyncCursor.get(lot.company).pull_cursor!=999
    lot.refresh_from_db();assert lot.qty_on_hand==10
    assert SyncConflict.objects.filter(company=lot.company).exists()


def test_conflict_export_is_audited(stock,client):
    from conftest import PWD
    from apps.audit.models import AuditEvent
    ctx,lot=stock;apply_change(incoming(lot,7));conflict=SyncConflict.objects.get()
    client.post('/connexion/',{'username':ctx['admin'].username,'password':PWD})
    response=client.get('/surveillance/replication/conflits/'+str(conflict.pk)+'/')
    assert response.status_code==200
    assert AuditEvent.objects.filter(company=lot.company,object_id=str(conflict.pk),function='export',user=ctx['admin']).exists()


def test_replication_status_rejects_an_actor_from_another_company(seeded):
    from apps.core.models import Company
    from apps.iam.models import User
    from apps.sync.services import status
    from django.core.exceptions import PermissionDenied
    other=Company.objects.create(code='FOREIGN-STATUS-ACTOR')
    actor=User.objects.create(company=other,username='foreign-status-actor',last_name='Other',is_superuser=True)
    with pytest.raises(PermissionDenied):status(seeded,actor)
