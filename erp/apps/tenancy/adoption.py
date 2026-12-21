"""Explicit source-frozen cutover with recoverable local/control acknowledgement."""
from datetime import timedelta
import hashlib
import json
import os
from pathlib import Path
import re
import stat
from types import SimpleNamespace
import uuid

from django.conf import settings
from django.core.exceptions import PermissionDenied,ValidationError
from django.db import connections,DatabaseError
from django.utils import timezone

from apps.core import context
from apps.core.models import Company,CompanySettings,CompanyOwnership,SupportAccess
from apps.iam.models import User,UserSession,MfaDevice,PasswordResetToken
from apps.iam import mfa
from . import db
from .authorization import require_general_admin
from .context import TenantScope,tenant_scope
from .forms import RESERVED_SLUGS
from .infrastructure import install_connection,read_manifest
from .migration import (_snapshot,_select,_inventory_report,_apply_owner_review,_verify_copy,
                        _source_files,_preparation_audit_digest,_write_report)
from .models import Tenant,MigrationActivation
from .native import inventory,json_bytes
from .storage import media_root,private_path
from .workers import system_context


def _authority(actor,password,mfa_code):
    require_general_admin(actor)
    actor=User.objects.get(pk=actor.pk)
    require_general_admin(actor)
    if not actor.check_password(password or ""):
        raise PermissionDenied("Fresh General Administrator password verification required")
    if mfa.requires_mfa(actor) and not mfa.verify(actor,mfa_code or ""):
        raise PermissionDenied("General Administrator MFA verification required")
    return actor


def _load_report(path):
    path=Path(path)
    if path.is_symlink() or not path.is_file() or (os.name!="nt" and stat.S_IMODE(path.stat().st_mode)&0o077):
        raise ValidationError("Use the private verified migration report")
    data=path.read_bytes();report=json.loads(data)
    if (report.get("format")!="brainstore-company-inventory/1" or report.get("state")!="VERIFIED_AWAITING_APPROVAL"
            or report.get("blockers") or report.get("owner",{}).get("review_required")
            or not report.get("source_quiesced") or report.get("source_changed_after_snapshot")
            or report.get("requires_final_quiesced_copy")):
        raise ValidationError("Prepare and review a final quiesced copy before activation")
    return report,hashlib.sha256(data).hexdigest()


def _scope(report,slug=None):
    target=report["target"]
    tenant=SimpleNamespace(pk=uuid.UUID(target["tenant_id"]),company_id=uuid.UUID(report["company_id"]),
        slug=slug or target["slug"],database_alias=target["database_alias"])
    install_connection(tenant.database_alias,read_manifest(tenant)["connection"])
    return tenant,TenantScope(tenant.pk,tenant.slug,tenant.database_alias)


def _state_digest(alias,receipt_id):
    from apps.audit.models import AuditEvent
    proof=inventory(connections[alias],connections[alias].vendor,
                    exclude_rows={AuditEvent._meta.db_table:(AuditEvent._meta.pk.column,{str(receipt_id)})})
    return hashlib.sha256(json_bytes(proof)).hexdigest()


def _receipt(job,report):
    from apps.audit.models import AuditEvent
    rows=AuditEvent.objects.filter(function="migration_activate",params__migration_activation_id=str(job.pk))
    event=rows.first()
    if event is not None:
        binding=CompanyOwnership.objects.filter(company_id=job.tenant.company_id).first()
        if (rows.count()!=1 or event.company_id!=job.tenant.company_id or event.params.get("report_sha256")!=job.report_sha256
                or binding is None or binding.owner_id!=job.owner_id
                or _state_digest(job.tenant.database_alias,event.pk)!=event.params.get("state_sha256")):
            raise ValidationError("Committed migration activation evidence differs")
    return event


def _verify_target(job,report,snapshot,selected,reader):
    from apps.audit.models import AuditEvent
    event=AuditEvent.objects.get(pk=report["generated_audit_id"])
    if (event.company_id!=job.tenant.company_id or event.function!="migration_prepare"
            or _preparation_audit_digest(job.tenant.database_alias,event.pk)!=report["generated_audit_sha256"]
            or _verify_copy(snapshot,selected,job.tenant.database_alias,reader,generated_audit_id=event.pk)!=report["verification"]):
        raise ValidationError("Prepared migration target differs from its verified report")
    for name,expected in report["files"].items():
        path=private_path(media_root(),name)
        if not path.is_file() or path.stat().st_size!=expected["bytes"] or hashlib.sha256(path.read_bytes()).hexdigest()!=expected["sha256"]:
            raise ValidationError("Prepared migration file differs")


def _claim(report,digest,actor,slug,confirmation,reason):
    with db.atomic():
        job=MigrationActivation.objects.select_for_update().select_related("tenant").filter(tenant_id=uuid.UUID(report["target"]["tenant_id"])).first()
        if job is not None:
            if job.report_sha256!=digest or job.tenant.slug!=slug or job.tenant.company_code!=confirmation:
                raise ValidationError("Activation request differs from the existing reviewed company")
            if job.status=="READY" or (job.lease_expires_at and job.lease_expires_at>timezone.now()):
                return job,None
        else:
            if Tenant.objects.filter(company_id=report["company_id"]).exists() or Tenant.objects.filter(slug=slug).exists() or Tenant.objects.filter(company_code=confirmation).exists():
                raise ValidationError("Company identity, address or code is already registered")
            tenant=Tenant.objects.create(id=uuid.UUID(report["target"]["tenant_id"]),slug=slug,name=report["activation_name"],
                database_alias=report["target"]["database_alias"],company_code=confirmation,company_id=uuid.UUID(report["company_id"]),
                owner_id=uuid.UUID(report["owner"]["proposed_id"]),country_code=report["activation_country"],
                country_version=report["activation_country_version"],status=Tenant.Status.PROVISIONING)
            job=MigrationActivation.objects.create(tenant=tenant,report_sha256=digest,source_fingerprint=report["source_fingerprint"],
                actor_id=actor.pk,owner_id=uuid.UUID(report["owner"]["proposed_id"]),reason=reason)
        job.actor_id=actor.pk;job.reason=reason;job.status="PREPARING";job.last_error=""
        job.lease_token=uuid.uuid4();job.lease_expires_at=timezone.now()+timedelta(minutes=15)
        job.save()
        return job,job.lease_token


def _commit_local(job,report,snapshot,selected,reader):
    from django.contrib.sessions.models import Session
    from apps.audit.models import AuditEvent
    from apps.plateforme.models import PlatformOperatorGrant,InstalledModule
    from apps.plateforme import manifests
    from apps.plateforme.services.catalogue import sync_catalog
    from apps.sync.models import SyncPeer
    with system_context(),db.atomic():
        company=Company.objects.select_for_update().get(pk=job.tenant.company_id)
        with context.acting_as(None,company):
            existing=_receipt(job,report)
            if existing is not None:
                return existing
            _verify_target(job,report,snapshot,selected,reader)
            owner=User.objects.get(pk=job.owner_id,company=company,status=User.ACTIVE,is_superuser=True,is_deleted=False)
            if not owner.has_usable_password() or User.all_objects.filter(company=company,is_superuser=True).count()!=1:
                raise ValidationError("Exactly one reviewed administrator is required")
            binding=CompanyOwnership.objects.filter(company=company).first()
            if binding is not None:
                raise ValidationError("An unrecognized ownership binding already exists")
            now=timezone.now()
            CompanyOwnership.objects.create(company=company,owner=owner,activated_at=now)
            ended=UserSession.objects.filter(user__company=company,ended_at__isnull=True).update(ended_at=now,end_reason="KILLED_BY_ADMIN")
            Session.objects.all().delete()
            MfaDevice.objects.all().delete()
            PasswordResetToken.objects.all().delete()
            SupportAccess.objects.all().delete()
            PlatformOperatorGrant.objects.all().delete()
            peers=SyncPeer.objects.filter(company=company,revoked_at__isnull=True).update(revoked_at=now)
            manifest=manifests.get("ADMIN")
            sync_catalog(manifest)
            InstalledModule.objects.get_or_create(company=company,code="ADMIN",defaults={"name":manifest["name"],
                "semver":manifest["version"],"manifest":manifest,"is_system":True})
            from apps.audit.services import emit
            params={"migration_activation_id":str(job.pk),"report_sha256":job.report_sha256,
                "operator_id":str(job.actor_id),"reason":job.reason,"ended_sessions":ended,"revoked_agency_peers":peers}
            event=emit("ADMIN","institutions","migration_activate",company=company,user=None,security=True,
                params=params,label="Activation approuvée de l'entreprise migrée")
            if event is None:
                raise ValidationError("Local migration activation audit unavailable")
            params["state_sha256"]=_state_digest(job.tenant.database_alias,event.pk)
            # Complete this new receipt within the same transaction, before it
            # becomes visible. Existing audit history is never rewritten.
            AuditEvent.objects.filter(pk=event.pk).update(params=params)
            event.params=params
            return event


def finalize_activation(job,token,actor,receipt_id):
    with tenant_scope(TenantScope.control()),db.atomic():
        actor=User.objects.get(pk=actor.pk)
        require_general_admin(actor)
        current=MigrationActivation.objects.select_for_update().select_related("tenant").get(pk=job.pk)
        if current.status=="READY":
            return current
        if current.lease_token!=token or not current.lease_expires_at or current.lease_expires_at<=timezone.now():
            raise ValidationError("Migration activation lease expired or was replaced")
        from apps.audit.services import emit
        if emit("ADMIN","institutions","migration_activate",company=actor.company,user=actor,security=True,
                params={"tenant_id":str(current.tenant_id),"migration_activation_id":str(current.pk),"report_sha256":current.report_sha256},
                label="Entreprise migrée activée") is None:
            raise ValidationError("Control migration audit unavailable")
        # Preserve an inactive legacy company. It is adopted as suspended until
        # an explicit General Administrator lifecycle action reactivates it.
        with tenant_scope(TenantScope(current.tenant_id,current.tenant.slug,current.tenant.database_alias)):
            active=Company.objects.get(pk=current.tenant.company_id).is_active
        current.tenant.status=Tenant.Status.READY if active else Tenant.Status.SUSPENDED
        current.tenant.save(update_fields=["status","updated_at"])
        current.status="READY";current.local_receipt_id=receipt_id;current.completed_at=timezone.now()
        current.lease_token=current.lease_expires_at=None;current.save()
        return current


def activate_migration(report_path,actor,*,source_alias,slug,confirmation,reason,password,mfa_code=None,
                       source_media_root=None,legacy_field_key=None,owner_review=None,source_quiesced=False):
    actor=_authority(actor,password,mfa_code)
    if source_quiesced is not True:
        raise ValidationError("Explicit quiesced-source maintenance approval is required")
    slug=str(slug).strip().lower();reason=str(reason or "").strip()
    if slug in RESERVED_SLUGS or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",slug) or len(slug)>80 or not 1<=len(reason)<=500:
        raise ValidationError("Choose a valid company address and cutover reason")
    report,digest=_load_report(report_path)
    already=MigrationActivation.objects.select_related("tenant").filter(tenant_id=uuid.UUID(report["target"]["tenant_id"])).first()
    if already is not None and already.status=="READY":
        if already.report_sha256!=digest or already.tenant.slug!=slug or already.tenant.company_code!=confirmation:
            raise ValidationError("Completed activation differs from this request")
        return already
    snapshot=_snapshot(source_alias);snapshot["source_alias"]=source_alias
    selected,blockers=_select(snapshot,report["company_id"])
    current=_inventory_report(snapshot,selected,blockers,source_alias,report["company_id"])
    if owner_review is not None:
        selected,current=_apply_owner_review(snapshot,selected,current,owner_review)
    if (current["blockers"] or current["source_fingerprint"]!=report["source_fingerprint"]
            or current.get("owner_review_sha256")!=report.get("owner_review_sha256")
            or _source_files(snapshot,selected,source_media_root)!=report["files"]):
        raise ValidationError("Source company or reviewed decisions changed after verification")
    from cryptography.fernet import Fernet
    reader=Fernet(legacy_field_key.encode() if isinstance(legacy_field_key,str) else legacy_field_key) if legacy_field_key else None
    target,scope=_scope(report,slug)
    with tenant_scope(scope):
        company=Company.objects.get(pk=target.company_id)
        if company.code!=str(confirmation).strip():
            raise ValidationError("Type the exact source company code to confirm cutover")
        preferences=CompanySettings.objects.get(company=company)
        report=dict(report,activation_name=preferences.name,activation_country=preferences.country_code,
                    activation_country_version=preferences.country_profile_version or "legacy-unreviewed")
    job,token=_claim(report,digest,actor,slug,str(confirmation).strip(),reason)
    if token is None:
        return job
    try:
        with tenant_scope(scope):
            receipt=_commit_local(job,report,snapshot,selected,reader)
        completed=finalize_activation(job,token,actor,receipt.pk)
        _write_report(Path(report_path).with_name("activation-receipt.json"),{"state":"ACTIVATED","tenant_id":str(completed.tenant_id),
            "migration_activation_id":str(completed.pk),"report_sha256":digest,"company_url_prefix":"/"+slug+"/"})
        return completed
    except Exception as error:
        with tenant_scope(TenantScope.control()):
            MigrationActivation.objects.filter(pk=job.pk,lease_token=token).exclude(status="READY").update(
                status="FAILED",last_error=type(error).__name__,lease_token=None,lease_expires_at=None)
        raise
