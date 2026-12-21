"""Bounded, documented exit bundles and encrypted inspection-only import."""
import base64
import hashlib
import io
import json
import re
import uuid
import zipfile
from pathlib import Path,PurePosixPath

from django.apps import apps
from django.conf import settings
from apps.tenancy.storage import media_root, backup_root
from django.core import serializers
from django.core.exceptions import PermissionDenied
from django.core.serializers.json import DjangoJSONEncoder
from django.db import IntegrityError
from apps.tenancy import db as transaction
from django.db.models import FileField,BinaryField,Sum,Q
from django.utils import timezone

from apps.audit.services import emit,sanitize
from apps.core.errors import BusinessError
from apps.core.models import Attachment
from apps.dataio.models import PortabilityArchive
from apps.plateforme.services import archive,backups
from apps.sync.security import _SHARED,_BRANCH_PATH

MODULES={'ACCOUNTING','BUSINESS','BOOKING','HRPAYROLL'}
MAX_BYTES=64*1024*1024
MAX_MEMBERS=2000
MAX_ROWS=100000
SECRET=re.compile(r'password|secret|token|credential|api.?key|_enc$',re.I)
README=b'''Brainstore portability/1. UTF-8 JSON/NDJSON; source UUIDs and exact amounts retained.
manifest.json: company/module/branch/page identity, SHA-256 member checksums and file links.
records.ndjson: Django-style {model,pk,fields}; pages may contain external FK references.
audit.ndjson: source audit IDs and record links; identify audit IDs together with source_node.
identities.json: actor IDs/display identities only, never login credentials or roles.
files/*.bin: exact bytes; manifest file_links maps source record/field/path to each member.
Import here is inspection only: no operational transactions are activated or reposted.
Checksums detect corruption; a plain ZIP does not authenticate its author.
Pause writes and combine all pages for a consistent migration dataset.
'''


def authorize(company,user,importing=False):
    privilege='ADMIN.routines.import' if importing else 'ADMIN.routines.export_data'
    if (not user.is_active or not user.is_superuser or user.company_id!=company.pk
            or not user.has_priv(privilege) or not user.has_priv('ADMIN.historique.export')):raise PermissionDenied


def _json(value):return json.dumps(value,ensure_ascii=False,sort_keys=True,cls=DjangoJSONEncoder,separators=(',',':')).encode()


def _row(obj,exclude=()):
    fields=[field.name for field in obj._meta.get_fields() if getattr(field,'serialize',False) and field.name not in exclude]
    row=serializers.serialize('python',[obj],fields=fields)[0]
    row['pk']=str(row['pk'])
    return json.loads(_json(row))


def _models(modules):
    result={};omitted=[]
    for module in modules:
        for model in backups.module_models(module):
            label=model._meta.label_lower
            if label=='audit.auditevent':continue
            if model._meta.pk.get_internal_type()!='UUIDField' or any(isinstance(f,BinaryField) or SECRET.search(f.name) for f in model._meta.concrete_fields):
                omitted.append(label);continue
            result[label]=model
    return result,sorted(set(omitted))


def _rows(model,company,branch):
    qs=backups.scoped_queryset(model,company)
    if branch is None or model._meta.label_lower in _SHARED:return qs
    label=model._meta.label_lower
    paths={'accounting.entryline':'entry__branch','payroll.payrun':'payslips__branch'}
    path=paths.get(label) or _BRANCH_PATH.get(label)
    if path is None and any(field.name=='branch' for field in model._meta.concrete_fields):path='branch'
    if path is None:
        # Period/configuration records without transaction ownership are references.
        if label in {'payroll.payperiod','accounting.accountingperiod'}:return qs
        return qs.none()
    return qs.filter(**{path:branch}).distinct()


def _cursor(context,value):
    if not value:return None
    try:
        if len(value)>4096:raise ValueError
        item=json.loads(base64.urlsafe_b64decode(value+'='*(-len(value)%4)))
        if item['context']!=context:raise ValueError
        uuid.UUID(item['pk'])
        return item
    except (ValueError,KeyError,TypeError):raise BusinessError('BUNDLE_CURSOR') from None


def export_bundle(company,user,modules,branch=None,limit=5000,cursor=None):
    authorize(company,user)
    modules=sorted(set(modules))
    if not modules or not set(modules)<=MODULES or not isinstance(limit,int) or not 1<=limit<=10000:raise BusinessError('BUNDLE_FORMAT')
    if branch is not None and branch.company_id!=company.pk:raise PermissionDenied
    context=hashlib.sha256(_json([str(company.pk),modules,str(branch.pk) if branch else None])).hexdigest()
    start=_cursor(context,cursor)
    models,omitted=_models(modules)
    if start and start['model'] not in models:raise BusinessError('BUNDLE_CURSOR')
    records=[];objects=[];keys=set();total=0;next_cursor=None
    for label,model in sorted(models.items()):
        if start and label<start['model']:continue
        qs=_rows(model,company,branch).order_by('pk')
        if start and label==start['model']:qs=qs.filter(pk__gt=start['pk'])
        for obj in qs.iterator(chunk_size=1000):
            if len(records)>=limit:
                last=records[-1]
                next_cursor=base64.urlsafe_b64encode(_json({'context':context,'model':last['model'],'pk':last['pk']})).decode().rstrip('=')
                break
            row=_row(obj);total+=len(_json(row))+1
            if total>MAX_BYTES:raise BusinessError('BUNDLE_LIMIT')
            records.append(row);objects.append(obj);keys.add((label,str(obj.pk)))
        if next_cursor:break
    for obj in Attachment.objects.filter(company=company).iterator(chunk_size=1000):
        if (obj.object_type,str(obj.object_id)) in keys:
            records.append(_row(obj));objects.append(obj)
    from apps.audit.models import AuditEvent
    audit=[];audit_objects=[]
    for obj in AuditEvent.objects.filter(company=company,module_code__in=modules).order_by('id').iterator(chunk_size=1000):
        if branch is not None and (obj.object_type,obj.object_id) not in keys:continue
        row=_row(obj,exclude={'queries','url','user_agent','ip'})
        for field in ['params','response','diff']:
            value=sanitize(row['fields'].get(field,{}))
            row['fields'][field]={'_truncated':True} if isinstance(value,dict) and value.get('_truncated') else value
        audit.append(row);audit_objects.append(obj)
        if len(audit)>MAX_ROWS:raise BusinessError('BUNDLE_LIMIT')
    members={'README.txt':README,'records.ndjson':b''.join(_json(row)+b'\n' for row in records),
             'audit.ndjson':b''.join(_json(row)+b'\n' for row in audit)}
    actor_ids=set()
    from apps.iam.models import User
    for obj in objects+audit_objects:
        for field in obj._meta.concrete_fields:
            if field.is_relation and field.related_model==User and getattr(obj,field.attname):actor_ids.add(getattr(obj,field.attname))
    identities=[{'id':str(actor.pk),'username':actor.username,'display_name':actor.full_name}
                for actor in User.objects.filter(company=company,pk__in=actor_ids)]
    members['identities.json']=_json(identities)
    links=[];root=media_root().resolve()
    for obj in objects+audit_objects:
        for field in obj._meta.concrete_fields:
            if not isinstance(field,FileField):continue
            value=getattr(obj,field.name);name=value.name if value else ''
            if not name:continue
            path=(root/name).resolve()
            if not path.is_relative_to(root) or not path.is_file():raise BusinessError('BUNDLE_FILE')
            member='files/'+hashlib.sha256(name.encode()).hexdigest()+'.bin'
            if member not in members:
                if path.stat().st_size>MAX_BYTES or sum(map(len,members.values()))+path.stat().st_size>MAX_BYTES:raise BusinessError('BUNDLE_LIMIT')
                members[member]=path.read_bytes()
            links.append({'record_type':obj._meta.label_lower,'record_id':str(obj.pk),'field':field.name,'path':name,'member':member})
    if sum(map(len,members.values()))>MAX_BYTES or len(members)+1>MAX_MEMBERS:raise BusinessError('BUNDLE_LIMIT')
    manifest={'format':'brainstore-portability/1','export_id':str(uuid.uuid4()),'company_id':str(company.pk),'company_code':company.code,
        'modules':modules,'branch_id':str(branch.pk) if branch else None,'created_at':timezone.now().isoformat(),
        'source_node':getattr(settings,'NODE_ID',''),'record_count':len(records),'audit_count':len(audit),
        'file_count':len([key for key in members if key.startswith('files/')]),'file_links':links,'omitted_models':omitted,
        'next_cursor':next_cursor,'page_limit':limit,'checksums':{key:hashlib.sha256(value).hexdigest() for key,value in members.items()}}
    out=io.BytesIO()
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as target:
        target.writestr('manifest.json',_json(manifest))
        for name,data in members.items():target.writestr(name,data)
    data=out.getvalue()
    if len(data)>MAX_BYTES:raise BusinessError('BUNDLE_LIMIT')
    inspect_bundle(data,company)
    event=emit('ADMIN','portabilite','export',company=company,user=user,force=True,
        label='Export portable · '+', '.join(modules),params={'export_id':manifest['export_id'],'records':len(records),'branch_id':manifest['branch_id']})
    if event is None:raise BusinessError('EXPORT_AUDIT')
    return data


def inspect_bundle(data,company):
    if not isinstance(data,bytes) or len(data)>MAX_BYTES:raise BusinessError('BUNDLE_LIMIT')
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as source:
            info=source.infolist();names=[item.filename for item in info]
            if (len(info)>MAX_MEMBERS or len(set(names))!=len(names) or sum(item.file_size for item in info)>MAX_BYTES
                    or any(PurePosixPath(name).is_absolute() or '..' in PurePosixPath(name).parts or '\\' in name for name in names)):raise ValueError
            manifest=json.loads(source.read('manifest.json'))
            if manifest.get('company_id')!=str(company.pk):raise PermissionDenied
            if manifest.get('format')!='brainstore-portability/1' or not isinstance(manifest.get('modules'),list) or not manifest['modules'] or not set(manifest['modules'])<=MODULES:raise ValueError
            checksums=manifest['checksums']
            if set(names)!={'manifest.json',*checksums}:raise ValueError
            members={}
            for name,digest in checksums.items():
                if name not in {'README.txt','records.ndjson','audit.ndjson','identities.json'} and not re.fullmatch(r'files/[a-f0-9]{64}\.bin',name):raise ValueError
                content=source.read(name)
                if hashlib.sha256(content).hexdigest()!=digest:raise ValueError
                members[name]=content
        records=[json.loads(line) for line in members['records.ndjson'].splitlines() if line]
        audit=[json.loads(line) for line in members['audit.ndjson'].splitlines() if line]
        identities=json.loads(members['identities.json'])
        if len(records)>MAX_ROWS or len(audit)>MAX_ROWS or len(records)!=manifest['record_count'] or len(audit)!=manifest['audit_count']:raise ValueError
        allowed,_=_models(manifest['modules']);allowed['core.attachment']=Attachment
        lookup={}
        for row in records+audit:
            label=row['model'];pk=str(row['pk']);fields=row['fields']
            if (label,pk) in lookup:raise ValueError
            if label!='audit.auditevent' and label not in allowed:raise ValueError
            if fields.get('company',str(company.pk))!=str(company.pk):raise PermissionDenied
            lookup[(label,pk)]=row
        for row in records:
            if row['model']=='core.attachment' and (row['fields']['object_type'],str(row['fields']['object_id'])) not in lookup:raise ValueError
        expected_links=set()
        for (label,pk),row in lookup.items():
            model=apps.get_model(label)
            for field in model._meta.concrete_fields:
                if isinstance(field,FileField) and row['fields'].get(field.name):
                    expected_links.add((label,pk,field.name,row['fields'][field.name]))
        actual_links=set()
        linked_members=set()
        for link in manifest['file_links']:
            identity=(link['record_type'],str(link['record_id']),link['field'],link['path'])
            if identity in actual_links:raise ValueError
            actual_links.add(identity);linked_members.add(link['member'])
            if link['member']!='files/'+hashlib.sha256(link['path'].encode()).hexdigest()+'.bin':raise ValueError
            row=lookup[(link['record_type'],str(link['record_id']))]
            if row['fields'][link['field']]!=link['path'] or link['member'] not in members:raise ValueError
        file_members={name for name in members if name.startswith('files/')}
        if actual_links!=expected_links or linked_members!=file_members or len(file_members)!=manifest['file_count']:raise ValueError
        return {'manifest':manifest,'records':records,'audit':audit,'identities':identities}
    except PermissionDenied:raise
    except (ValueError,KeyError,TypeError,zipfile.BadZipFile,RuntimeError,UnicodeError,RecursionError,LookupError,AttributeError):raise BusinessError('BUNDLE_FORMAT') from None


@transaction.atomic
def stage_bundle(company,user,data):
    authorize(company,user,importing=True)
    parsed=inspect_bundle(data,company)
    checksum=hashlib.sha256(data).hexdigest()
    existing=PortabilityArchive.objects.filter(company=company,checksum=checksum).first()
    if existing:return existing
    from apps.plateforme.models import InstalledModule
    mod=InstalledModule.objects.filter(company=company,code='ADMIN').first()
    encrypted=archive.pack({'payload_type':'portability/1','company_id':str(company.pk)},data)
    used=PortabilityArchive.objects.filter(company=company).aggregate(n=Sum('size_bytes'))['n'] or 0
    if mod and mod.quota_max_mb and used+mod.storage_used_bytes+len(encrypted)>mod.quota_max_mb*1048576:raise BusinessError('QUOTA_EXCEEDED')
    folder=backup_root()/str(company.pk)/'portability';folder.mkdir(parents=True,exist_ok=True)
    path=folder/(checksum+'.bsk');path.write_bytes(encrypted);path.chmod(0o600)
    summary={key:parsed['manifest'].get(key) for key in ['format','modules','branch_id','created_at','record_count','audit_count','file_count','next_cursor','export_id']}
    try:
        with transaction.atomic():obj=PortabilityArchive.objects.create(company=company,checksum=checksum,artifact_path=str(path),
            size_bytes=len(encrypted),manifest=summary,created_by=user)
    except IntegrityError:return PortabilityArchive.objects.get(company=company,checksum=checksum)
    event=emit('ADMIN','portabilite','import',obj=obj,company=company,user=user,force=True,
        label='Archive importée pour contrôle',params={'checksum':checksum,'operational_activation':False})
    if event is None:raise BusinessError('EXPORT_AUDIT')
    return obj


def read_bundle(receipt,user):
    authorize(receipt.company,user)
    current=PortabilityArchive.objects.get(pk=receipt.pk,company=user.company)
    root=(backup_root()/str(current.company_id)/'portability').resolve()
    path=Path(current.artifact_path).resolve()
    if not path.is_relative_to(root):raise PermissionDenied
    try:metadata,data=archive.unpack(path.read_bytes())
    except OSError:raise BusinessError('BUNDLE_FILE') from None
    if metadata.get('payload_type')!='portability/1' or metadata.get('company_id')!=str(current.company_id) or hashlib.sha256(data).hexdigest()!=current.checksum:raise BusinessError('BUNDLE_FORMAT')
    inspect_bundle(data,current.company)
    return data
