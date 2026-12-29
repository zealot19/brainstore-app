"""Explicit, one-use assistance; every request rechecks central authority."""
from contextlib import contextmanager
from contextvars import ContextVar
from datetime import timedelta
import hashlib
import secrets

from django.conf import settings
from django.core.exceptions import PermissionDenied, ValidationError
from django.db import DatabaseError
from django.utils import timezone

from apps.core import context
from apps.core.models import Branch, Company, SupportAccess
from apps.iam.models import User
from apps.tenancy import db as transaction
from .authorization import require_general_admin
from .context import TenantScope, current_scope, tenant_scope
from .models import SupportSession, Tenant

_support = ContextVar("brainstore_support_access", default=None)


def _invalid():
    return ValidationError("Assistance invalide, expirée ou déjà utilisée.")


def current_support():
    access = _support.get()
    scope = current_scope()
    if (access is not None and scope is not None and scope.mode == "tenant"
            and scope.tenant_id == access.tenant_id and scope.database == access._state.db):
        return access
    return None


def support_for(user):
    access = current_support()
    return access if access is not None and access.user_id == getattr(user, "pk", None) else None


def _source_authority(session):
    actor = User.objects.filter(pk=session.actor_id).first()
    require_general_admin(actor)
    if session.mfa_generation:
        from apps.iam.models import MfaDevice
        if not MfaDevice.objects.filter(user=actor, generation=session.mfa_generation, enabled_at__isnull=False).exists():
            raise PermissionDenied("Source MFA assurance has been revoked")
    elif getattr(settings, "REQUIRE_PRIVILEGED_MFA", True):
        raise PermissionDenied("Source MFA assurance is required")
    return actor


def open_support_session(actor, tenant, reason, expires_minutes=30):
    actor = require_general_admin(actor)
    reason = str(reason or "").strip()
    if (not 1 <= len(reason) <= 500 or isinstance(expires_minutes, bool)
            or not isinstance(expires_minutes, int) or not 1 <= expires_minutes <= 60):
        raise ValidationError("Saisissez un motif et une durée de 1 à 60 minutes.")
    generation = ""
    from apps.iam.mfa import requires_mfa, assured
    if requires_mfa(actor):
        request = context.get_request()
        if request is None or getattr(request.user, "pk", None) != actor.pk or not assured(request):
            raise PermissionDenied("Complete General Administrator MFA before opening support")
        generation = str(request.session["mfa_generation"])
    with transaction.atomic():
        tenant = Tenant.objects.select_for_update().get(pk=tenant.pk)
        if tenant.status != Tenant.Status.READY:
            raise _invalid()
        raw = secrets.token_urlsafe(32)
        session = SupportSession.objects.create(
            tenant=tenant, actor_id=actor.pk, actor_username=actor.username, reason=reason,
            token_hash=hashlib.sha256(raw.encode()).hexdigest(), mfa_generation=generation,
            expires_at=timezone.now()+timedelta(minutes=expires_minutes),
        )
        from apps.audit.services import emit
        if emit("ADMIN", "institutions", "support_issue", user=actor, company=actor.company,
                security=True, params={"support_session_id": str(session.pk), "tenant_id": str(tenant.pk), "reason": reason},
                label="Assistance temporaire autorisée") is None:
            raise ValidationError("Audit indisponible : assistance non autorisée.")
        return raw


def claim_support_session(raw):
    scope = current_scope()
    if scope is None or scope.mode != "tenant":
        raise _invalid()
    with tenant_scope(TenantScope.control()), transaction.atomic():
        session = SupportSession.objects.select_for_update().select_related("tenant").filter(
            token_hash=hashlib.sha256(str(raw or "").encode()).hexdigest(), used_at__isnull=True,
            revoked_at__isnull=True, expires_at__gt=timezone.now(),
        ).first()
        if (session is None or session.tenant_id != scope.tenant_id
                or session.tenant.database_alias != scope.database or session.tenant.slug != scope.slug
                or session.tenant.status != Tenant.Status.READY):
            raise _invalid()
        try:
            _source_authority(session)
        except PermissionDenied:
            raise _invalid() from None
        session.used_at = timezone.now()
        session.save(update_fields=["used_at"])
    # The proof is consumed first. A local failure requires a new authorization;
    # it can never produce two sessions or partially replace an employee account.
    try:
        return _create_local_access(scope, session)
    except Exception:
        close_failed_claim(session.pk)
        raise


def close_failed_claim(session_id):
    # Only a consumed authorization can reach local session setup.
    with tenant_scope(TenantScope.control()):
        SupportSession.objects.filter(pk=session_id, used_at__isnull=False,
                                      revoked_at__isnull=True).update(revoked_at=timezone.now())


def _create_local_access(scope, session):
    with transaction.atomic():
        company = Company.objects.get(pk=session.tenant.company_id, is_active=True)
        identifier = session.pk.hex
        user = User(company=company, username="support."+identifier[:22],
                    work_email="support+"+identifier+"@platform.invalid", last_name="Assistance · "+session.actor_username,
                    employee_no="SUP-"+identifier[:12], job_title="Assistance plateforme",
                    default_branch=Branch.objects.filter(company=company, status=Branch.ACTIVE).first(),
                    status=User.ACTIVE, is_superuser=False, must_change_password=False)
        user.set_unusable_password()
        user.save()
        access = SupportAccess.objects.create(central_session_id=session.pk, tenant_id=scope.tenant_id,
            company=company, user=user, actor_id=session.actor_id, actor_username=session.actor_username,
            reason=session.reason, expires_at=session.expires_at)
        from apps.audit.services import emit
        if emit("ADMIN", "utilisateurs", "support_enter", user=user, company=company, security=True,
                params={"support": audit_identity(access)}, label="Début de l'assistance temporaire") is None:
            raise ValidationError("Audit indisponible : assistance non ouverte.")
        return access


def audit_identity(access):
    return {"actor_id": str(access.actor_id), "username": access.actor_username,
            "session_id": str(access.central_session_id), "reason": access.reason}


def valid_support_access(access):
    scope = current_scope()
    if (scope is None or scope.mode != "tenant" or access._state.db != scope.database
            or access.tenant_id != scope.tenant_id):
        return False
    try:
        local = SupportAccess.objects.filter(pk=access.pk, user_id=access.user_id, company_id=access.company_id,
            revoked_at__isnull=True, expires_at__gt=timezone.now()).exists()
        if not local:
            return False
        with tenant_scope(TenantScope.control()):
            session = SupportSession.objects.select_related("tenant").filter(pk=access.central_session_id,
                tenant_id=scope.tenant_id, actor_id=access.actor_id, used_at__isnull=False,
                revoked_at__isnull=True, expires_at__gt=timezone.now()).first()
            if (session is None or session.tenant.database_alias != scope.database
                    or session.tenant.company_id != access.company_id or session.tenant.status != Tenant.Status.READY):
                return False
            _source_authority(session)
        return True
    except (DatabaseError, PermissionDenied):
        return False


@contextmanager
def support_scope(access):
    if not valid_support_access(access):
        raise PermissionDenied("Support authorization expired or revoked")
    token = _support.set(access)
    try:
        yield access
    finally:
        _support.reset(token)


def revoke_support_session(actor, session_id):
    actor = require_general_admin(actor)
    with transaction.atomic():
        session = SupportSession.objects.select_for_update().get(pk=session_id)
        session.revoked_at = session.revoked_at or timezone.now()
        session.save(update_fields=["revoked_at"])
        from apps.audit.services import emit
        if emit("ADMIN", "institutions", "support_revoke", user=actor, company=actor.company,
                security=True, params={"support_session_id": str(session.pk)},
                label="Assistance temporaire révoquée") is None:
            raise ValidationError("Audit indisponible : révocation non enregistrée.")


def deny_identity_changes(user=None):
    scope = current_scope()
    if scope is not None and scope.mode=="agency" and (user is None or getattr(user,"is_replica_reference",False)):
        raise PermissionDenied("Les comptes et les profils de l’agence se gèrent sur la société en ligne.")
    is_technical = (user is not None and scope is not None and scope.mode == "tenant"
                    and SupportAccess.objects.filter(user_id=user.pk).exists())
    if current_support() is not None or is_technical:
        raise PermissionDenied("L’assistance est en lecture seule : les comptes et les droits se modifient par l’administrateur de l’entreprise.")


def record_support_request(access, request, status_code):
    """Both audit contexts must retain the real actor before data is returned."""
    from apps.audit.services import emit
    metadata = {"support": audit_identity(access), "tenant_id": str(access.tenant_id),
                "request_method": request.method, "response_status": status_code}
    try:
        local = emit("ADMIN", "assistance", "support_request", user=access.user, company=access.user.company,
                     security=True, params=metadata, label="Requête d'assistance en lecture seule")
        if local is None:
            return False
        with tenant_scope(TenantScope.control()):
            session = SupportSession.objects.get(pk=access.central_session_id)
            actor = _source_authority(session)
            central = emit("ADMIN", "institutions", "support_request", user=actor, company=actor.company,
                           security=True, params=metadata, label="Requête d'assistance en lecture seule")
            return central is not None
    except (DatabaseError, PermissionDenied, SupportSession.DoesNotExist):
        return False


@contextmanager
def without_support():
    """System jobs cannot inherit a caller's temporary support permission."""
    token = _support.set(None)
    try:
        yield
    finally:
        _support.reset(token)
