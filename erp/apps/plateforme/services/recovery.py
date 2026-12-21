"""Read-only recovery diagnostics. Configuration is evidence to inspect, not certification."""
from datetime import timedelta
from pathlib import Path

from django.conf import settings
from apps.tenancy.storage import media_root
from django.utils import timezone

from apps.plateforme.models import Backup, InstalledModule


def recovery_status(company,now=None):
    now=now or timezone.now()
    issues=[]
    def missing(code,detail):issues.append({'code':code,'detail':detail})
    if not getattr(settings,'BACKUP_ENCRYPTION_KEY',''):
        missing('dedicated_backup_key','Configure a dedicated backup encryption key and escrow it separately.')
    for code,setting in [('offsite_copy','RECOVERY_OFFSITE_EVIDENCE'),('restore_drill','RECOVERY_RESTORE_DRILL_EVIDENCE')]:
        evidence=getattr(settings,setting,'')
        if not evidence or not Path(evidence).is_file():missing(code,'No readable operator evidence file: '+setting)
    def available(backup):
        if backup is None or not backup.file_path:
            return False
        from django.core.exceptions import PermissionDenied
        from .backups import artifact_path
        try:
            return artifact_path(backup).is_file()
        except (PermissionDenied, OSError):
            return False
    modules=[]
    for module in InstalledModule.objects.filter(company=company).exclude(status=InstalledModule.UNINSTALLED):
        last=Backup.objects.filter(company=company,module_code=module.code,kind=Backup.DATA,status=Backup.DONE).order_by('-started_at').first()
        fresh=bool(last and last.started_at<=now and now-last.started_at<=timedelta(minutes=15)
                   and available(last))
        modules.append({'module':module.code,'last_success':last.started_at.isoformat() if last else None,'fresh':fresh})
        if not fresh:missing('backup_freshness',module.code+': no available data snapshot within 15 minutes.')
        failed=Backup.objects.filter(company=company,module_code=module.code,status=Backup.FAILED).order_by('-started_at').first()
        if failed and (last is None or failed.started_at>last.started_at):missing('backup_failed',module.code+': latest attempt failed.')
    if not modules:missing('backup_freshness','No installed modules with recovery evidence.')
    from apps.tenancy.db import connection
    if getattr(settings,'NODE_ROLE','master')=='master' and connection.vendor!='postgresql':
        missing('central_postgresql','Central deployment uses no PostgreSQL PITR evidence; module archives are insufficient.')
    if not getattr(settings,'RECOVERY_PITR_EVIDENCE','') or not Path(getattr(settings,'RECOVERY_PITR_EVIDENCE','')).is_file():
        missing('pitr_evidence','No readable point-in-time recovery verification evidence.')
    from django.db.models import Q
    from apps.treasury.models import MobileMoneyIntent
    unresolved=MobileMoneyIntent.objects.filter(company=company).filter(
        Q(state='REVIEW')|Q(state='PENDING',created_at__lte=now-timedelta(minutes=5))).count()
    if unresolved:missing('unresolved_payments',str(unresolved)+' payment reference(s) require reconciliation.')
    return {'company_id':str(company.pk),'checked_at':now.isoformat(),'ready':not issues,
            'meaning':'Readiness indicators only; operator evidence and measured drills require independent review.',
            'targets':{'rpo_minutes':15,'rto_minutes':240},'modules':modules,'issues':issues}


def recovery_inventory(company):
    """Read-only digest inventory, produced before and after an isolated drill.

    Includes soft-deleted rows. Credentials and record contents are never exported.
    Exact data comparison is deliberate; audit may grow but must not lose evidence.
    """
    import hashlib
    import json
    from django.core import serializers
    from django.db.models import FileField
    from apps.plateforme.services.backups import module_models,scoped_queryset
    models={model for m in InstalledModule.objects.filter(company=company) for model in module_models(m.code)}
    entities={};files={};root=media_root().resolve()
    for model in sorted(models,key=lambda m:m._meta.label_lower):
        rows=[]
        for obj in scoped_queryset(model,company).order_by('pk').iterator():
            label=model._meta.label_lower
            # Operational state legitimately changes while making/restoring a snapshot.
            if label=='plateforme.installedmodule':continue
            row=json.loads(serializers.serialize('json',[obj]))[0]
            rows.append(hashlib.sha256(json.dumps(row,sort_keys=True,separators=(',',':')).encode()).hexdigest())
            for field in model._meta.concrete_fields:
                if not isinstance(field,FileField):continue
                name=getattr(obj,field.name).name
                if not name:continue
                path=(root/name).resolve()
                if not path.is_relative_to(root):
                    files[name]='OUTSIDE_MEDIA_ROOT';continue
                if not path.is_file():files[name]='MISSING';continue
                digest=hashlib.sha256()
                with path.open('rb') as stream:
                    for block in iter(lambda:stream.read(1024*1024),b''):digest.update(block)
                files[name]=digest.hexdigest()
        entities[model._meta.label_lower]=rows
    return {'format':'brainstore-recovery-inventory/1','company_id':str(company.pk),
            'captured_at':timezone.now().isoformat(),'entities':entities,'files':files}


def compare_inventory(expected,actual):
    differences=[]
    if expected.get('format')!=actual.get('format') or expected.get('company_id')!=actual.get('company_id'):
        differences.append('inventory_identity')
    for model,rows in expected.get('entities',{}).items():
        present=actual.get('entities',{}).get(model,[])
        matches=set(rows)<=set(present) if model=='audit.auditevent' else rows==present
        if not matches:differences.append(model)
    for name,digest in expected.get('files',{}).items():
        if digest in {'MISSING','OUTSIDE_MEDIA_ROOT'} or actual.get('files',{}).get(name)!=digest:
            differences.append('media:'+name)
    return {'matches':not differences,'differences':differences}
