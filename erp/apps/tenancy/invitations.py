"""Initial owner handover with a local receipt across the two database commits."""
import hashlib
import logging
import secrets
from datetime import timedelta

from django.core.exceptions import ObjectDoesNotExist, ValidationError
from django.db import DatabaseError, IntegrityError
from django.utils import timezone

from apps.core import context
from apps.core.models import CompanyOwnership, OwnerActivationReceipt
from apps.iam.models import User
from apps.iam.services import passwords
from apps.tenancy import db as transaction

from .authorization import require_general_admin
from .context import TenantScope, current_scope, tenant_scope
from .databases import register_database
from .models import OwnerInvitation, Tenant

log = logging.getLogger(__name__)


def _invalid():
    return ValidationError("Invitation invalide, expirée ou déjà utilisée", code="invalid_invitation")


def _digest(raw):
    return hashlib.sha256(str(raw or "").encode()).hexdigest()


def _pending_owner(tenant):
    register_database(tenant)
    scope = TenantScope(tenant.pk, tenant.slug, tenant.database_alias)
    with tenant_scope(scope):
        ownership = CompanyOwnership.objects.select_related("owner").get(
            company_id=tenant.company_id, owner_id=tenant.owner_id,
        )
        if (ownership.activated_at is not None or ownership.owner.is_active
                or ownership.owner.has_usable_password()):
            raise _invalid()


def issue_owner_invite(tenant, actor):
    require_general_admin(actor)
    with transaction.atomic():
        tenant = Tenant.objects.select_for_update().get(pk=tenant.pk)
        if tenant.status != Tenant.Status.READY or tenant.owner_id is None:
            raise _invalid()
        try:
            _pending_owner(tenant)
        except ObjectDoesNotExist:
            raise _invalid()
        now = timezone.now()
        OwnerInvitation.objects.filter(tenant=tenant, used_at__isnull=True, revoked_at__isnull=True).update(revoked_at=now)
        raw = secrets.token_urlsafe(32)
        invitation = OwnerInvitation.objects.create(
            tenant=tenant, owner_id=tenant.owner_id, issued_by_id=actor.pk,
            token_hash=_digest(raw), expires_at=now + timedelta(hours=24),
        )
        from apps.audit.services import emit
        emit("ADMIN", "institutions", "invite", company=actor.company, user=actor,
             params={"tenant_id": str(tenant.pk), "invitation_id": str(invitation.pk)},
             label="Invitation de l'administrateur de l'entreprise créée")
        return raw


def _proof(raw, scope, lock=False):
    query = OwnerInvitation.objects.select_related("tenant")
    if lock:
        query = query.select_for_update()
    invitation = query.filter(token_hash=_digest(raw), revoked_at__isnull=True,
                              used_at__isnull=True, expires_at__gt=timezone.now(),
                              status__in=["ISSUED", "CLAIMED"]).first()
    if (invitation is None or invitation.tenant_id != scope.tenant_id
            or invitation.tenant.database_alias != scope.database
            or invitation.tenant.slug != scope.slug
            or invitation.tenant.status != Tenant.Status.READY
            or invitation.tenant.owner_id != invitation.owner_id):
        raise _invalid()
    return invitation


def accept_owner_invite(raw, password):
    origin = current_scope()
    if origin is None or origin.mode != "tenant":
        raise _invalid()
    with tenant_scope(TenantScope.control()):
        proof = _proof(raw, origin)
    try:
        with transaction.atomic():
            ownership = CompanyOwnership.objects.select_for_update().select_related("owner", "company").get(
                company_id=proof.tenant.company_id, owner_id=proof.owner_id,
            )
            owner = ownership.owner
            if (ownership.activated_at is not None or owner.is_active or owner.has_usable_password()
                    or OwnerActivationReceipt.objects.filter(pk=proof.pk).exists()):
                raise _invalid()
            passwords.validate_policy(owner, password)
            # A durable claim precedes the local commit. If the worker/request
            # stops, the same proof may retry only while no local activation exists.
            with tenant_scope(TenantScope.control()), transaction.atomic():
                claimed = _proof(raw, origin, lock=True)
                claimed.status = "CLAIMED"
                claimed.claimed_at = claimed.claimed_at or timezone.now()
                claimed.save(update_fields=["status", "claimed_at"])
            with context.acting_as(None, ownership.company):
                receipt = OwnerActivationReceipt.objects.create(
                    id=proof.pk, tenant_id=origin.tenant_id, company=ownership.company, owner_id=owner.pk,
                )
                passwords.set_password(owner, password, must_change=False)
                owner.status = User.ACTIVE
                owner.save(update_fields=["status"])
                ownership.activated_at = timezone.now()
                ownership.save(update_fields=["activated_at", "updated_at"])
                from apps.audit.services import emit
                emit("ADMIN", "utilisateurs", "activate", company=ownership.company, user=owner,
                     params={"invitation_id": str(proof.pk)}, security=True,
                     label="Administrateur de l'entreprise activé")
    except (ObjectDoesNotExist, IntegrityError):
        raise _invalid()
    # No password reset is possible after the local receipt, even if this
    # acknowledgement is interrupted. The receipt also permits reconciliation.
    try:
        with tenant_scope(TenantScope.control()), transaction.atomic():
            OwnerInvitation.objects.filter(pk=proof.pk, tenant_id=origin.tenant_id).update(
                status="ACTIVATED", used_at=receipt.accepted_at,
            )
        receipt.central_acknowledged_at = timezone.now()
        receipt.save(update_fields=["central_acknowledged_at"])
    except DatabaseError:
        log.warning("Owner activation acknowledgement pending: %s", proof.pk)
    return owner
