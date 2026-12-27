"""Read-only guard: on an agency node, master-owned (DOWN) config is read-only.

Blocks local writes to DOWN-registered config on agency instances, so config only
changes at the master and flows down. Exceptions:
- sync-apply writes (run under `suspend_capture()`) are allowed,
- `iam.user` is allowed (login tracking / password changes are
  legitimately written locally even though the user record is master-owned).
"""
from django.conf import settings
from django.core.exceptions import PermissionDenied
from django.db.models.signals import pre_save, pre_delete

from apps.sync import registry
from apps.sync.capture import _suspended

# Écritures locales légitimes sur des lignes « master » : suivi de connexion, mot de
# passe, préférences (iam.user) ; dernier test d'un serveur/compte de messagerie.
_UNSUPPORTED_FINANCIAL_APPS = {"accounting", "business", "payroll"}


def _unsupported_financial(label):
    return label.split(".", 1)[0] in _UNSUPPORTED_FINANCIAL_APPS or label == "ticketing.customer"


_ALLOW_LOCAL = {"iam.user", "messagerie.mailserver", "messagerie.mailaccount"}


def _readonly_here(label: str) -> bool:
    if _suspended():
        return False  # verified bootstrap and incoming sync apply
    installed_agency = getattr(settings, "AGENCY_MODE", False)
    syncing_agency = getattr(settings, "SYNC_ENABLED", False) and getattr(settings, "NODE_ROLE", "master") == "agency"
    if (installed_agency or syncing_agency) and _unsupported_financial(label):
        return True
    if not getattr(settings, "SYNC_ENABLED", False):
        return False
    if getattr(settings, "NODE_ROLE", "master") != "agency":
        return False
    if _suspended():
        return False  # applying an incoming change
    if label in _ALLOW_LOCAL:
        return False
    spec = registry.spec_for(label)
    if spec and spec.direction == registry.DOWN:
        return True
    # Company settings only flow down: an agency edit would never reach the cloud.
    from apps.sync import membership
    from apps.sync.security import _WRITABLE
    return membership.is_syncable(label) and label not in _WRITABLE and not (spec and spec.direction == registry.UP)



def require_financial_write(label: str):
    """Service-boundary check for updates that bypass Django model signals."""
    if _unsupported_financial(label) and _readonly_here(label):
        from django.utils.translation import gettext as _
        raise PermissionDenied(_("Cette opération financière n’est pas disponible sur une agence hors ligne. Utilisez la société en ligne. Les données existantes sont conservées."))


def _block(sender, instance, **kwargs):
    label = sender._meta.label_lower
    if _readonly_here(label):
        require_financial_write(label)
        raise PermissionDenied(
            f"« {sender._meta.verbose_name_plural} » se gère en ligne : créez ou modifiez-le sur la société "
            f"en ligne, il arrivera automatiquement sur cette agence."
        )


def connect():
    pre_save.connect(_block, dispatch_uid="sync_readonly_save")
    pre_delete.connect(_block, dispatch_uid="sync_readonly_delete")


def unsupported_financial_entry(entry):
    """Reject incomplete financial aggregates and their treasury cash legs.

    Inspect stored originals as well as payloads: an old caller must not relabel
    a business cash movement as manual or detach its reversal to evade review.
    Unknown or cyclic reversal provenance remains quarantined.
    """
    label = str(entry.get("entity", "")).lower()
    if _unsupported_financial(label):
        return True
    if label != "treasury.operation":
        return False
    from django.core.exceptions import ValidationError
    from apps.treasury.models import Operation
    payload = entry.get("payload")
    if not isinstance(payload, dict):
        return True
    def unsafe(source, group):
        return source in ("BUSINESS", "PAYROLL") or group in ("BUSINESS", "PAYROLL")
    if unsafe(payload.get("source"), payload.get("group")):
        return True
    try:
        existing = Operation.all_objects.filter(pk=entry.get("object_id")).first()
        candidates = [(payload.get("source"), payload.get("reversal_of_id"), payload.get("company_id"))]
        if existing is not None:
            if unsafe(existing.source, existing.group):
                return True
            candidates.append((existing.source, existing.reversal_of_id, existing.company_id))
        for source, parent_id, company_id in candidates:
            if source == "REVERSAL" and not parent_id:
                return True
            seen = set()
            while parent_id:
                identity = str(parent_id)
                if identity in seen or len(seen) >= 16:
                    return True
                seen.add(identity)
                parent = Operation.all_objects.filter(pk=parent_id).first()
                if parent is None or (company_id and str(parent.company_id) != str(company_id)):
                    return True
                if unsafe(parent.source, parent.group):
                    return True
                if parent.source == "REVERSAL" and not parent.reversal_of_id:
                    return True
                parent_id = parent.reversal_of_id
        return False
    except (ValidationError, ValueError, TypeError):
        return True
