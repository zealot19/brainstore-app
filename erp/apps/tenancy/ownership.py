"""Local ownership is authoritative; directory acknowledgement is recoverable."""
import logging

from django.core.exceptions import PermissionDenied, ValidationError
from django.db import DatabaseError
from django.utils import timezone

from apps.core.errors import BusinessError
from apps.core.models import CompanyOwnership, OwnershipTransferReceipt
from apps.iam.models import User
from apps.tenancy import db as transaction
from .context import TenantContextError, TenantScope, current_scope, tenant_scope
from .models import Tenant

log = logging.getLogger(__name__)


def require_company_owner(actor):
    scope = current_scope()
    if (scope is None or scope.mode != "tenant" or actor is None
            or getattr(getattr(actor, "_state", None), "db", None) != scope.database):
        raise PermissionDenied("Company Administrator access required")
    current = User.objects.filter(pk=actor.pk, status=User.ACTIVE, is_superuser=True).first()
    if current is None or not CompanyOwnership.objects.filter(company_id=current.company_id, owner_id=current.pk).exists():
        raise PermissionDenied("Company Administrator access required")
    return current


def guard_user_save(user):
    scope = current_scope()
    if scope is not None and scope.mode=="agency":
        from apps.sync.capture import _suspended
        if user.is_superuser or (user.is_replica_reference and (user.status!=User.INACTIVE or user.has_usable_password())):
            raise PermissionDenied("Historical reference identities cannot become login administrators")
        if not _suspended() and user._state.adding:raise PermissionDenied("Create agency staff in the company cloud")
        return
    if scope is None or scope.mode != "tenant":
        return
    from apps.core.models import SupportAccess
    if SupportAccess.objects.filter(user_id=user.pk).exists():
        previous = User.objects.get(pk=user.pk)
        if any(getattr(previous, field) != getattr(user, field) for field in
               ("company_id", "password", "is_superuser", "username", "work_email", "status", "is_deleted")):
            raise PermissionDenied("Temporary support identities cannot be repurposed")
    owner = CompanyOwnership.objects.filter(company_id=user.company_id).first()
    if owner is None:  # The unready provisioning seed creates its owner first.
        return
    if user.is_superuser and owner.owner_id != user.pk:
        raise BusinessError("COMPANY_OWNER_TRANSFER", field="is_superuser")
    if owner.owner_id == user.pk and (not user.is_superuser or user.is_deleted
            or (owner.activated_at is not None and user.status != User.ACTIVE)):
        raise BusinessError("COMPANY_OWNER_TRANSFER", field="is_superuser")


def protect_user_identity(user, actor):
    from .support import deny_identity_changes
    deny_identity_changes()
    scope = current_scope()
    if scope is not None and scope.mode == "tenant":
        from apps.core.models import SupportAccess
        if SupportAccess.objects.filter(user_id=user.pk).exists():
            raise PermissionDenied("Temporary support identities cannot be edited")
        if CompanyOwnership.objects.filter(company_id=user.company_id, owner_id=user.pk).exists():
            require_company_owner(actor)
        return True
    return False


def transfer_ownership(actor, replacement, *, reason):
    scope = current_scope()
    reason = str(reason or "").strip()
    if not 1 <= len(reason) <= 500:
        raise ValidationError("Saisissez le motif du transfert (1 à 500 caractères).")
    if (scope is None or scope.mode != "tenant"
            or getattr(getattr(replacement, "_state", None), "db", None) != scope.database):
        raise PermissionDenied("The replacement must belong to this company database")
    require_company_owner(actor)
    with transaction.atomic():
        ownership = CompanyOwnership.objects.select_for_update().get(company_id=actor.company_id)
        previous = require_company_owner(actor)
        recipient = User.objects.select_for_update().filter(pk=replacement.pk, company_id=ownership.company_id).first()
        if (recipient is None or recipient.pk == previous.pk or not recipient.is_active
                or not recipient.has_usable_password()):
            raise ValidationError("Choisissez un autre utilisateur actif ayant déjà activé son compte.")
        ownership.owner = recipient
        ownership.activated_at = timezone.now()
        ownership.save(update_fields=["owner", "activated_at", "updated_at"])
        previous.is_superuser = False
        previous.save(update_fields=["is_superuser"])
        previous.profiles.clear()
        recipient.is_superuser = True
        recipient.save(update_fields=["is_superuser"])
        from apps.iam.services.sessions import end_user_sessions
        end_user_sessions(previous, "KILLED_BY_ADMIN")
        end_user_sessions(recipient, "KILLED_BY_ADMIN")
        from apps.iam.services.privileges import invalidate
        invalidate(ownership.company_id)
        receipt = OwnershipTransferReceipt.objects.create(
            company_id=ownership.company_id, tenant_id=scope.tenant_id,
            previous_owner_id=previous.pk, owner_id=recipient.pk, reason=reason,
        )
        from apps.audit.services import emit
        event = emit("ADMIN", "utilisateurs", "transfer_owner", user=previous, company=ownership.company,
                     params={"previous_owner_id": str(previous.pk), "new_owner_id": str(recipient.pk),
                             "receipt_id": str(receipt.pk), "reason": reason},
                     security=True, label="Transfert de l'administration de l'entreprise")
        if event is None:
            raise BusinessError("COMPANY_OWNER_AUDIT")
    try:
        acknowledge_transfer(receipt)
    except (DatabaseError, TenantContextError, ValidationError):
        log.warning("Company ownership directory acknowledgement pending: %s", receipt.pk)
    return ownership


def acknowledge_transfer(receipt):
    scope = current_scope()
    if scope is None or scope.mode != "tenant" or scope.tenant_id != receipt.tenant_id:
        raise PermissionDenied("Select the originating company")
    # Serialize with further transfers. Even a delayed older receipt publishes
    # the current local owner, never a stale owner from its historical payload.
    with transaction.atomic():
        ownership = CompanyOwnership.objects.select_for_update().get(company_id=receipt.company_id)
        with tenant_scope(TenantScope.control()), transaction.atomic():
            updated = Tenant.objects.filter(pk=scope.tenant_id, company_id=receipt.company_id,
                                            database_alias=scope.database).update(owner_id=ownership.owner_id)
            if not updated:
                raise ValidationError("Company directory identity mismatch")
        OwnershipTransferReceipt.objects.filter(company_id=receipt.company_id,
            central_acknowledged_at__isnull=True).update(central_acknowledged_at=timezone.now())


def owner_summary(tenant):
    """Return plain directory details, never a foreign-database model object."""
    from .databases import register_database
    register_database(tenant)
    with tenant_scope(TenantScope(tenant.pk, tenant.slug, tenant.database_alias)):
        row = CompanyOwnership.objects.select_related("owner").get(company_id=tenant.company_id)
        return {"username": row.owner.username, "email": row.owner.work_email,
                "name": row.owner.full_name, "activated": row.activated_at is not None and row.owner.is_active}
