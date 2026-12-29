"""Resource ownership fences; never infer distributed authority from local copies.

This fences known enrollments, not an allocation/lease protocol. Revocation on a
fully disconnected copy takes effect only when approved metadata reaches it.
"""
import re
from uuid import UUID
from django.conf import settings
from django.core.exceptions import PermissionDenied
from apps.tenancy.context import current_scope


def agency_mode():
    scope = current_scope()
    return bool(getattr(settings, "AGENCY_MODE", False) or (scope and scope.mode == "agency"))


def local_installation():
    from apps.agency.models import AgencyInstallation
    try:
        installation_id = UUID(str(getattr(settings, "AGENCY_INSTALLATION_ID", "")))
    except (ValueError, TypeError, AttributeError):
        raise PermissionDenied("Agency installation identity is required")
    installation = AgencyInstallation.objects.filter(pk=installation_id, revoked_at__isnull=True, state="READY").first()
    if installation is None:
        raise PermissionDenied("L’installation de l’agence n’est pas prête ou a été révoquée.")
    return installation


def require_branch_authority(company, branch):
    """One agency owns its branch; the cloud must relay rather than confirm."""
    from apps.agency.models import AgencyInstallation
    if branch is not None and branch.company_id != company.pk:
        raise PermissionDenied("Foreign company branch")
    if agency_mode():
        installation = local_installation()
        if installation.company_id != company.pk or branch is None or installation.branch_id != branch.pk:
            raise PermissionDenied("Cet élément ne relève pas de cette agence.")
        return installation
    if branch is not None and AgencyInstallation.objects.filter(company=company, branch=branch, revoked_at__isnull=True).exists():
        raise PermissionDenied("Cette opération doit être confirmée par l’agence concernée ; la demande en ligne reste en attente.")
    return None


def format_agency_reference(namespace, reference, *, max_length):
    """Never truncate evidence identifiers to fit legacy column lengths."""
    if not re.fullmatch(r"[A-Z0-9]{1,10}", namespace or ""):
        raise ValueError("Invalid centrally assigned agency reference namespace")
    value = f"{namespace}-{reference}"
    if len(value) > max_length:
        raise ValueError("Agency reference exceeds the document field length")
    return value
