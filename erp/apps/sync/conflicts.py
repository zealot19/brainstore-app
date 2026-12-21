"""Quarantined stock attempts, retained evidence and explicit reviewed rejection."""
import hashlib
import json
from copy import deepcopy

from django.apps import apps
from django.core.exceptions import PermissionDenied
from apps.tenancy import db as transaction
from django.utils import timezone
from django.utils.dateparse import parse_datetime

from apps.audit.services import emit
from apps.core.errors import BusinessError
from apps.sync.models import SyncConflict,RejectedStockAttempt

STOCK_ENTITIES={'business.stocklot','business.stockmove','business.stockcount','business.transformation'}


def fingerprint(entry):
    return hashlib.sha256(json.dumps(entry,sort_keys=True,separators=(',',':'),default=str).encode()).hexdigest()


def stock_entry(entry):
    """Keep model fields and known causality metadata; unknown input keys are not evidence."""
    model=apps.get_model(entry['entity'])
    allowed={field.attname for field in model._meta.concrete_fields}|{'__base_version__'}
    return {key:deepcopy(entry.get(key)) for key in ['entity','object_id','op','version','origin_node']} | {
        'payload':{key:value for key,value in (entry.get('payload') or {}).items() if key in allowed}}


def record_stock_conflict(entry,local):
    from apps.sync.capture import snapshot
    company_id=getattr(local,'company_id',None) or (entry.get('payload') or {}).get('company_id')
    branch_id=None
    warehouse=getattr(local,'warehouse',None)
    if warehouse is None and getattr(local,'lot_id',None):warehouse=local.lot.warehouse
    if warehouse is not None:branch_id=warehouse.branch_id
    raw=entry.get('version')
    version=parse_datetime(raw) if isinstance(raw,str) else raw
    obj,_=SyncConflict.objects.get_or_create(fingerprint=fingerprint(entry),defaults={
        'company_id':company_id,'branch_id':branch_id,'entity':entry['entity'],'object_id':str(entry['object_id']),
        'local_version':getattr(local,'updated_at',None),'remote_version':version,'resolution':'MANUAL',
        'details':{'reason':'Stock predecessor differs or is unknown','local':snapshot(local),'remote':stock_entry(entry)}})
    return obj


class StockBatchConflict(Exception):
    def __init__(self,records,batch_size=0):
        self.records=records
        self.batch_size=batch_size or len(records)
        super().__init__('Stock batch requires reviewed reconciliation.')


def batch_conflict(entry,changes):
    obj=SyncConflict.objects.get(fingerprint=fingerprint(entry))
    values={field.attname:getattr(obj,field.attname) for field in obj._meta.concrete_fields if not field.primary_key}
    values['details']=deepcopy(values['details'])
    stock=[stock_entry(row) for row in changes if row.get('entity') in STOCK_ENTITIES]
    values['details']['batch_changes']=stock
    values['details']['batch_fingerprints']=[fingerprint(row) for row in changes if row.get('entity') in STOCK_ENTITIES]
    return StockBatchConflict([values],len(changes))


def retain_conflicts(error):
    for values in error.records:
        key=values['fingerprint']
        obj,created=SyncConflict.objects.get_or_create(fingerprint=key,defaults=values)
        if not created and not obj.details.get('batch_changes'):
            obj.details=values['details'];obj.save(update_fields=['details'])


@transaction.atomic
def reject_stock_attempts(conflict,user,reason):
    from apps.transport.scope import all_branches
    obj=SyncConflict.objects.select_for_update().get(pk=conflict.pk)
    if (obj.company_id!=user.company_id or not user.is_active or not user.has_priv('ADMIN.replication.review')
            or (not all_branches(user) and not user.branches.filter(pk=obj.branch_id).exists())):raise PermissionDenied
    reason=(reason or '').strip()
    if not reason or len(reason)>500:raise BusinessError('SYNC_REVIEW_REASON')
    if obj.resolved_at:return obj
    keys=obj.details.get('batch_fingerprints') or [obj.fingerprint]
    if not obj.fingerprint or obj.resolution!='MANUAL':raise BusinessError('SYNC_REVIEW_REASON')
    for key in keys:RejectedStockAttempt.objects.get_or_create(fingerprint=key,defaults={'conflict':obj})
    obj.resolved_at=timezone.now();obj.resolved_by=user;obj.resolution_reason=reason;obj.resolution='LOCAL_WINS'
    obj.save(update_fields=['resolved_at','resolved_by','resolution_reason','resolution'])
    event=emit('ADMIN','replication','review',obj=obj,company=obj.company,user=user,force=True,
        label='Réconciliation de stock · état local conservé',params={'reason':reason,'rejected_stock_count':len(keys)})
    if event is None:raise BusinessError('SYNC_REVIEW_AUDIT')
    return obj
