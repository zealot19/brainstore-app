"""Fail-closed authorization at the replica boundary, before reading/writing files."""
import hashlib
from copy import copy
from django.apps import apps
from django.core.exceptions import PermissionDenied, ObjectDoesNotExist, ValidationError
from django.db.models import Q, F
from django.utils import timezone
from django.utils.dateparse import parse_datetime
from apps.sync import membership, registry
from apps.sync.models import SyncPeer

# Company-wide reference data is intentionally shared between branches. Transactions
# without a known ownership path stay unavailable, even if added to a peer's grant.
_SHARED = set('''core.companysettings core.currency core.exchangerate iam.modulecatalog
 iam.functioncatalog iam.privilegecatalog iam.profile iam.profilemodule iam.profilefunction
 iam.profileprivilege plateforme.installedmodule documents.documenttemplate
 documents.documenttemplateversion dataio.importroutine dataio.importroutinefield audit.audittrigger
 transport.settings transport.station transport.seatmap transport.fareclass transport.parcelnature
 transport.parceltype transport.operationtype transport.route transport.routestop transport.fare
 transport.timeband transport.voyagetype transport.loyaltyrule fleet.vehiclebrand fleet.vehiclecategory
 fleet.fueltype fleet.transmissiontype fleet.tractiontype fleet.vehicletag fleet.vehiclemodel
 fleet.documenttype fleet.interventiontype fleet.crewtype fleet.fleetsettings fleet.vehicle
 fleet.vehicledocument fleet.intervention fleet.breakdown trips.commissionrule trips.roadfeerule
 trips.scheduleslot ticketing.customer treasury.treasurysettings treasury.denomination treasury.valuetype
 treasury.paymentmethod treasury.refundpolicy hr.hrsettings hr.hrsettingsversion hr.department
 hr.salarycategory hr.workschedule hr.position hr.grade hr.contracttype hr.expensetype hr.scale
 hr.rule hr.ruleversion hr.ruleschedule hr.allowance hr.salarybase hr.deduction hr.leavepermission hr.holiday
 accounting.fiscalyear accounting.account accounting.journal accounting.entrytemplate accounting.importsource
 business.bizsettings business.bizsettingsversion business.family business.unit business.promotion
 business.article business.pricerange business.packaging business.operationnature'''.split())
_GLOBAL = {'iam.modulecatalog','iam.functioncatalog','iam.privilegecatalog'}
_BRANCH_PATH = {
 'espace.task':'user__default_branch', 'espace.userpreference':'user__default_branch',
 'espace.contact':'owner__default_branch', 'messagerie.internalmessage':'sender__default_branch',
 'messagerie.internalrecipient':'user__default_branch', 'trips.predeparturecheck':'trip__branch',
 'trips.tripevent':'trip__branch', 'ticketing.loyaltymove':'ticket__branch', 'ticketing.seathold':'trip__branch',
 'courier.parcelhandover':'parcel__branch', 'treasury.cashsession':'treasury__branch',
 'treasury.explanationrequest':'treasury__branch','treasury.operation':'treasury__branch',
 'treasury.payment':'treasury__branch', 'hr.person':'contracts__branch',
 'hr.personexperience':'person__contracts__branch','hr.personeducation':'person__contracts__branch',
 'hr.personchild':'person__contracts__branch','hr.persondocument':'person__contracts__branch',
 'hr.contractallowance':'contract__branch', 'hr.leaverequest':'contract__branch',
 'hr.absence':'contract__branch','hr.suspension':'contract__branch','hr.careermove':'contract__branch',
 'hr.mission':'contract__branch','hr.training':'contract__branch','payroll.payitemassignment':'contract__branch',
 'payroll.loan':'contract__branch','payroll.loaninstallment':'loan__contract__branch',
 'payroll.payslipline':'payslip__branch','business.stocklot':'warehouse__branch',
 'business.stockmove':'lot__warehouse__branch','business.stockcount':'warehouse__branch',
 'business.transformation':'warehouse__branch','business.documentline':'document__branch',
 'business.contractevent':'contract__branch','business.allocation':'settlement__branch',
 'business.cashcount':'treasury__branch','business.possession':'treasury__branch',
 'business.bankstatement':'treasury__branch','business.bankstatementline':'statement__treasury__branch',
}
# Only explicitly branch-owned transaction models can be written upstream. A grant
# cannot turn arbitrary configuration or privileged identity into an upstream model.
_WRITABLE = set(_BRANCH_PATH) | set('''trips.trip ticketing.ticket courier.baggage courier.parcel
 courier.parcelevent hr.contract hr.externalstaff hr.internship hr.transfer payroll.payslip
 business.document business.settlement business.operation'''.split())
_WRITABLE -= {label for label,path in _BRANCH_PATH.items() if 'contracts' in path.split('__')}
_PARENT = {'core.exchangerate':'currency', 'iam.profilemodule':'profile','iam.profilefunction':'profile',
 'iam.profileprivilege':'profile','documents.documenttemplateversion':'template',
 'dataio.importroutinefield':'routine','transport.routestop':'route','hr.ruleversion':'rule','hr.ruleschedule':'rule',
 'hr.hrsettingsversion':'settings','business.bizsettingsversion':'settings','business.pricerange':'article',
 # Child rows with several links: without a named parent they were never replicated.
 'ticketing.loyaltymove':'customer','courier.parcelevent':'parcel','hr.contractallowance':'contract',
 'payroll.loaninstallment':'loan','business.documentline':'document',
 'business.allocation':'settlement','business.bankstatementline':'statement'}
_AUDIT = {'created_by','updated_by','validated_by','closed_by','uploaded_by','checked_by','user'}


def authenticate_peer(request):
    auth = request.headers.get('Authorization','')
    if not auth.startswith('Bearer ') or not 16 <= len(auth[7:]) <= 512:
        return None
    digest = hashlib.sha256(auth[7:].encode()).hexdigest()
    return SyncPeer.objects.select_related('company','branch').filter(token_digest=digest,
        revoked_at__isnull=True,expires_at__gt=timezone.now(),company__is_active=True,
        branch__is_deleted=False,branch__status='ACTIVE',branch__company_id=F('company_id')).first()


def _company_path(model,seen=()):
    label=model._meta.label_lower
    if label=='core.company':return 'pk'
    if label in _GLOBAL:return None
    if label in seen:raise PermissionDenied
    names={f.name for f in model._meta.concrete_fields}
    if 'company' in names:return 'company_id'
    parent=_PARENT.get(label)
    if parent is None:
        candidates=[f for f in model._meta.concrete_fields if f.is_relation and f.name not in _AUDIT]
        if len(candidates)!=1:raise PermissionDenied
        parent=candidates[0].name
    related=model._meta.get_field(parent).remote_field.model
    path=_company_path(related,seen+(label,))
    if path is None:raise PermissionDenied
    return parent+'__'+path


def scope_queryset(model,peer):
    manager=getattr(model,'all_objects',model._base_manager)
    qs=manager.all()
    label=model._meta.label_lower
    if hasattr(peer, 'licensed_modules'):
        from apps.agency.replication_policy import module_for
        if module_for(label) not in peer.licensed_modules:
            raise PermissionDenied
        if label == 'treasury.operation':
            # Historical reversals may conceal an unlicensed financial origin.
            qs = qs.exclude(source__in=['BUSINESS', 'PAYROLL', 'REVERSAL']).exclude(
                group__in=['BUSINESS', 'PAYROLL']).filter(reversal_of__isnull=True)
    if model._meta.auto_created:
        for f in model._meta.concrete_fields:
            if f.is_relation:
                qs=qs.filter(**{f.name+'__in':scope_queryset(f.remote_field.model,peer)})
        return qs
    if not membership.is_syncable_model(model):raise PermissionDenied
    path=_company_path(model)
    if path:qs=qs.filter(**{path:peer.company_id})
    if label in _SHARED or label=='core.company' or label=='core.branch':return qs
    if label=='iam.user':return qs.filter(is_superuser=False).filter(Q(default_branch_id=peer.branch_id)|Q(branches=peer.branch_id)).distinct()
    path=_BRANCH_PATH.get(label)
    if path is None and any(f.name=='branch' for f in model._meta.concrete_fields):path='branch'
    if path is None:raise PermissionDenied
    return qs.filter(**{path:peer.branch_id}).distinct()


def _candidate_in_scope(obj,peer):
    label=obj._meta.label_lower
    if label=='core.company':return obj.pk==peer.company_id
    if hasattr(obj,'company_id') and obj.company_id!=peer.company_id:return False
    # Writes have forward ownership paths only. Reverse ownership (person/contracts)
    # is readable but not sufficient authority to manufacture new shared people.
    path=_BRANCH_PATH.get(label) or ('branch' if hasattr(obj,'branch_id') else None)
    if not path:return False
    current=obj
    try:
        for name in path.split('__'):current=getattr(current,name)
        return getattr(current,'pk',None)==peer.branch_id
    except (ObjectDoesNotExist,AttributeError,ValueError):return False


def authorize_entry(peer,entry,writing=False):
    try:
        label=entry['entity'].lower()
        model=apps.get_model(label)
        op=entry['op']
        payload=entry.get('payload') or {}
        if op not in ('upsert','delete') or not isinstance(payload,dict):raise PermissionDenied
        grants=peer.write_entities if writing else peer.read_entities
        if label not in grants:raise PermissionDenied
        if hasattr(peer, 'licensed_modules') and label == 'treasury.operation':
            from apps.sync.guard import unsupported_financial_entry
            if unsupported_financial_entry(entry):
                raise PermissionDenied
        if writing:
            from apps.sync.guard import unsupported_financial_entry
            if unsupported_financial_entry(entry):raise PermissionDenied
        qs=scope_queryset(model,peer)
        if model._meta.auto_created:
            if writing:raise PermissionDenied
            from apps.sync.capture import m2m_object_id
            keys={}
            for f in model._meta.concrete_fields:
                if f.is_relation:
                    value=payload.get(f.attname)
                    if value is None or not scope_queryset(f.remote_field.model,peer).filter(pk=value).exists():raise PermissionDenied
                    keys[f.attname]=str(value)
            if not keys or m2m_object_id(label,keys)!=str(entry['object_id']):raise PermissionDenied
            return True
        if not writing:
            existing=qs.filter(pk=entry['object_id']).first()
            if existing is None:
                if op!='delete' or not payload:return False
                if model._base_manager.filter(pk=entry['object_id']).exists():return False
            obj=copy(existing) if existing is not None else model(pk=entry['object_id'])
            for f in model._meta.concrete_fields:
                if f.attname not in payload:continue
                value=payload[f.attname]
                if f.is_relation and value is not None:
                    related=f.remote_field.model
                    target=related._base_manager.filter(pk=value).first()
                    if target is None:return False
                    if related._meta.label_lower=='core.company':
                        if target.pk!=peer.company_id:return False
                    elif hasattr(target,'company_id') and target.company_id!=peer.company_id:return False
                    if f.name not in _AUDIT and not scope_queryset(related,peer).filter(pk=target.pk).exists():return False
                setattr(obj,f.attname,f.target_field.to_python(value) if f.is_relation else f.to_python(value))
            if label=='core.company':return str(obj.pk)==str(peer.company_id)
            if hasattr(obj,'company_id') and str(obj.company_id)!=str(peer.company_id):return False
            if label in _SHARED or label=='core.branch':return True
            # Reverse ownership is established by the current scoped queryset;
            # forward ownership must also match the historical payload itself.
            path=_BRANCH_PATH.get(label) or ('branch' if hasattr(obj,'branch_id') else None)
            if path:
                owner_model=model
                for name in path.split('__'):
                    field=owner_model._meta.get_field(name)
                    if field.one_to_many or field.many_to_many:return existing is not None
                    owner_model=field.related_model
                return _candidate_in_scope(obj,peer)
            return existing is not None
        version=parse_datetime(entry.get('version') or '')
        if version is None or timezone.is_naive(version):raise PermissionDenied
        if 'updated_at' in payload and parse_datetime(payload['updated_at']) != version:raise PermissionDenied
        spec=registry.spec_for(label)
        if (spec and spec.direction==registry.DOWN) or label not in _WRITABLE:raise PermissionDenied
        if entry.get('origin_node')!=peer.node_id:raise PermissionDenied
        if model._meta.auto_created:raise PermissionDenied # links are DOWN until explicitly supported
        existing=model._base_manager.filter(pk=entry['object_id']).first()
        if existing is not None and not qs.filter(pk=existing.pk).exists():raise PermissionDenied
        if label=='treasury.operation' and existing is not None and existing.source=='MOBILE_MONEY':raise PermissionDenied
        if op=='delete' and existing is None:raise PermissionDenied
        obj=copy(existing) if existing else model(pk=entry['object_id'])
        fields={f.attname:f for f in model._meta.concrete_fields}
        for name,value in payload.items():
            if name=='__media__':raise PermissionDenied # files require a separate scoped upload channel
            f=fields.get(name)
            if f is None or f.primary_key:continue
            if f.is_relation and value is not None:
                related=f.remote_field.model
                target=related._base_manager.filter(pk=value).first()
                if target is None:raise PermissionDenied
                if related._meta.label_lower=='core.company':
                    if target.pk!=peer.company_id:raise PermissionDenied
                elif hasattr(target,'company_id') and target.company_id!=peer.company_id:raise PermissionDenied
                elif related._meta.label_lower not in _GLOBAL and not scope_queryset(related,peer).filter(pk=target.pk).exists():raise PermissionDenied
            setattr(obj,name,f.to_python(value) if not f.is_relation else f.target_field.to_python(value))
        if label=='treasury.operation' and getattr(obj,'source','')=='MOBILE_MONEY':raise PermissionDenied
        if not _candidate_in_scope(obj,peer):raise PermissionDenied
        return True
    except (LookupError,KeyError,ValueError,TypeError,ValidationError,ObjectDoesNotExist,AttributeError) as exc:
        raise PermissionDenied from exc


def readable_entry(peer,entry):
    try:return authorize_entry(peer,entry)
    except PermissionDenied:return False


def scoped_snapshot(peer):
    from apps.sync.capture import snapshot,m2m_object_id
    result=[]
    for label in peer.read_entities:
        try:
            model=apps.get_model(label)
            rows=scope_queryset(model,peer)
        except (LookupError,PermissionDenied):continue
        for obj in rows.iterator():
            payload=snapshot(obj)
            if label=='core.companysettings':payload.pop('replication_secret_enc',None)
            if model._meta.auto_created:
                payload={f.attname:str(getattr(obj,f.attname)) for f in model._meta.concrete_fields if f.is_relation}
                pk=m2m_object_id(label,payload)
            else:pk=str(obj.pk)
            version=getattr(obj,'updated_at',None)
            entry={'entity':label,'object_id':pk,'op':'upsert','payload':payload,'version':version.isoformat() if version else None}
            if readable_entry(peer,entry):result.append(entry)
    return result
