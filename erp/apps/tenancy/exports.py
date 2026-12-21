"""Durable, authorized full-company native database and media export."""
from datetime import timedelta
import hashlib
import io
import json
from pathlib import Path
import tempfile
import uuid
import zipfile

from django.conf import settings
from django.core.exceptions import PermissionDenied, ValidationError
from django.utils import timezone

from apps.core import context
from apps.core.models import Company, CompanyOwnership
from apps.iam.models import User
from apps.plateforme.services import archive
from . import db
from .authorization import require_general_admin
from .capture import company_operation
from .context import current_scope, TenantScope, tenant_scope
from .databases import register_database
from .keys import rewrap_legacy_fields
from .models import ExportJob, Tenant
from .native import capture_database, json_bytes
from .storage import backup_root, media_root, private_path
from .support import current_support


def authorize_export(tenant, actor):
    scope = current_scope()
    if (scope is None or actor is None or current_support() is not None
            or getattr(getattr(actor, "_state", None), "db", None) != scope.database):
        raise PermissionDenied("Company export requires its administrator")
    fresh = User.objects.filter(pk=actor.pk).first()
    if fresh is None or not fresh.is_active:
        raise PermissionDenied
    if scope.mode == "control":
        require_general_admin(fresh)
        return "GENERAL", fresh
    if (scope.mode != "tenant" or scope.tenant_id != tenant.pk or scope.database != tenant.database_alias
            or fresh.company_id != tenant.company_id
            or not CompanyOwnership.objects.filter(company_id=tenant.company_id, owner=fresh).exists()):
        raise PermissionDenied
    return "OWNER", fresh


def _audit(actor, tenant, action, **params):
    from apps.audit.services import emit
    if emit("ADMIN", "sauvegardes", action, company=actor.company, user=actor, security=True,
            params=dict(params, tenant_id=str(tenant.pk)), label="Export complet de l'entreprise") is None:
        raise ValidationError("Audit unavailable; export refused")


def export_company(tenant, actor, *, request_key=None):
    tenant = Tenant.objects.get(pk=tenant.pk)
    kind, actor = authorize_export(tenant, actor)
    if tenant.status != Tenant.Status.READY:
        raise ValidationError("Company unavailable")
    try:
        key = uuid.UUID(str(request_key)) if request_key is not None else uuid.uuid4()
    except ValueError:
        raise ValidationError("Invalid export request identifier") from None
    with tenant_scope(TenantScope.control()), db.atomic():
        job, created = ExportJob.objects.get_or_create(request_key=key,
            defaults={"tenant": tenant, "actor_id": actor.pk, "actor_kind": kind})
        if (job.tenant_id, job.actor_id, job.actor_kind) != (tenant.pk, actor.pk, kind):
            raise PermissionDenied
    if created:
        try:
            _audit(actor, tenant, "export_request", export_id=str(job.pk))
        except Exception:
            ExportJob.objects.filter(pk=job.pk).update(status="FAILED", last_error="AUDIT")
            raise
    return job


def _root():
    root = backup_root()/"exports"
    root.mkdir(parents=True, mode=0o700, exist_ok=True)
    return root


def _completeness(company):
    from apps.sync.models import Site, SyncPeer
    sites = list(Site.objects.filter(company=company, is_central=False).values("code", "status", "last_sync_at"))
    peers = SyncPeer.objects.filter(company=company, revoked_at__isnull=True).count()
    return {"scope": "cloud_database_snapshot", "includes_unreceived_agency_work": False,
            "requires_agency_reconciliation": bool(sites or peers), "active_agency_peers": peers,
            "sites": [dict(row, last_sync_at=row["last_sync_at"].isoformat() if row["last_sync_at"] else None) for row in sites],
            "historical_backup_artifacts_included": False,
            "note": "An offline agency can have unsent work even if its last reported state was connected."}


def _capture(tenant, actor, directory):
    company = Company.objects.get(pk=tenant.company_id)
    with context.acting_as(None, company), company_operation(exclusive=True):
        converted = rewrap_legacy_fields()
        from apps.audit.services import emit
        local_actor = actor if actor._state.db == tenant.database_alias else None
        if emit("ADMIN", "sauvegardes", "export_capture", company=company, user=local_actor, security=True,
                params={"tenant_id": str(tenant.pk), "operator_id": str(actor.pk),
                        "operator_kind": "OWNER" if local_actor else "GENERAL", "converted_fields": converted},
                label="Capture native de l'entreprise") is None:
            raise ValidationError("Company audit unavailable; export refused")
        database, report, filenames = capture_database(tenant.database_alias, directory)
        completeness = _completeness(company)
        captured = timezone.now().isoformat()
        payloads = {database.name: database.read_bytes(), "database-inventory.json": json_bytes(report)}
        for name in filenames:
            source = private_path(media_root(), name)
            if not source.is_file():
                raise ValidationError("A referenced company file is missing; export is incomplete")
            payloads["media/"+name] = source.read_bytes()
        manifest = {"format": "brainstore-company-export/1", "tenant_id": str(tenant.pk),
            "company_id": str(tenant.company_id), "company_code": company.code, "slug": tenant.slug,
            "country_code": tenant.country_code, "country_version": tenant.country_version,
            "application_release": getattr(settings, "APPLICATION_RELEASE", "development-unreleased"),
            "captured_at": captured, "database": database.name, "completeness": completeness,
            "excluded": ["platform_credentials", "database_connection_passwords", "private_recovery_keys", "logs", "historical_backup_artifacts"],
            "files": {name: {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()} for name, data in payloads.items()}}
        total = sum(len(data) for data in payloads.values())
        if total > getattr(settings, "SAAS_EXPORT_MAX_BYTES", 512*1024*1024):
            raise ValidationError("Export exceeds the configured capture size limit")
        output = io.BytesIO()
        with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as package:
            package.writestr("manifest.json", json_bytes(manifest))
            for name, data in payloads.items():
                package.writestr(name, data)
        return manifest, archive.pack({"kind": "COMPANY", "company_id": str(company.pk)}, output.getvalue())


def run_company_export(job):
    identifier = getattr(job, "pk", job)
    with tenant_scope(TenantScope.control()), db.atomic():
        job = ExportJob.objects.select_for_update().select_related("tenant").get(pk=identifier)
        expired = job.status == "RUNNING" and job.lease_expires_at and job.lease_expires_at <= timezone.now()
        if job.status != "QUEUED" and not expired:
            return job
        job.status, job.lease_token = "RUNNING", uuid.uuid4()
        job.lease_expires_at = timezone.now()+timedelta(minutes=30)
        job.last_error = ""
        job.save()
        token = job.lease_token
    tenant = job.tenant
    try:
        if tenant.status != Tenant.Status.READY:
            raise PermissionDenied
        with tenant_scope(TenantScope.control()):
            alias = register_database(tenant)
            general = User.objects.filter(pk=job.actor_id).first() if job.actor_kind == "GENERAL" else None
            if general is not None:
                authorize_export(tenant, general)
        with tenant_scope(TenantScope(tenant.pk, tenant.slug, alias, cache_epoch=tenant.cache_epoch)):
            actor = User.objects.filter(pk=job.actor_id).first() if job.actor_kind == "OWNER" else general
            if job.actor_kind == "OWNER":
                authorize_export(tenant, actor)
            if actor is None:
                raise PermissionDenied
            root = _root()
            with tempfile.TemporaryDirectory(prefix="capture-", dir=root) as directory:
                manifest, data = _capture(tenant, actor, directory)
                filename = root/(job.pk.hex+"-"+token.hex+".bsc")
                with filename.open("xb") as stream:
                    filename.chmod(0o600); stream.write(data)
            checksum = hashlib.sha256(data).hexdigest()
        with tenant_scope(TenantScope.control()), db.atomic():
            updated = ExportJob.objects.filter(pk=job.pk, status="RUNNING", lease_token=token).update(
                status="COMPLETE", file_path=str(filename), checksum_sha256=checksum,
                manifest=manifest, finished_at=timezone.now(), lease_token=None, lease_expires_at=None)
            if not updated:
                filename.unlink(missing_ok=True)
    except Exception as error:
        with tenant_scope(TenantScope.control()):
            ExportJob.objects.filter(pk=job.pk, status="RUNNING", lease_token=token).update(
                status="FAILED", last_error=type(error).__name__, lease_token=None, lease_expires_at=None,
                finished_at=timezone.now())
    job.refresh_from_db()
    return job


def export_path(job, actor):
    job = ExportJob.objects.select_related("tenant").get(pk=job.pk)
    authorize_export(job.tenant, actor)
    if job.status != "COMPLETE":
        raise ValidationError("Export is not complete")
    with tenant_scope(TenantScope(job.tenant_id, job.tenant.slug, job.tenant.database_alias)):
        root = _root().resolve()
        path = Path(job.file_path).resolve()
        if not path.is_relative_to(root) or path.name.split("-", 1)[0] != job.pk.hex or not path.is_file():
            raise PermissionDenied
    if hashlib.sha256(path.read_bytes()).hexdigest() != job.checksum_sha256:
        raise ValidationError("Export checksum differs from its capture record")
    _audit(actor, job.tenant, "export_download", export_id=str(job.pk))
    return path
