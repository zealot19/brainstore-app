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
    return bool(spec and spec.direction == registry.DOWN)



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
            f"Configuration en lecture seule sur une instance agence : {label} "
            f"(à modifier sur le master)."
        )


def connect():
    pre_save.connect(_block, dispatch_uid="sync_readonly_save")
    pre_delete.connect(_block, dispatch_uid="sync_readonly_delete")
