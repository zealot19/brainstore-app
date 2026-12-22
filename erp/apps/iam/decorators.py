"""Garde des vues : privilège requis (refus par défaut)."""
from functools import wraps

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied


def require_priv(*codes, any_of=False):
    def deco(view):
        @login_required
        @wraps(view)
        def wrapped(request, *args, **kwargs):
            eff = request.user.has_priv
            ok = any(eff(c) for c in codes) if any_of else all(eff(c) for c in codes)
            if not ok:
                raise PermissionDenied("Vous n'avez pas le droit d'accéder à cet écran.")
            return view(request, *args, **kwargs)
        return wrapped
    return deco


def require_module(code):
    """Gate login-only module functions in SaaS/agency; preserve standalone."""
    def deco(view):
        @login_required
        @wraps(view)
        def wrapped(request, *args, **kwargs):
            from django.conf import settings
            from apps.tenancy.context import current_scope
            from apps.iam.services.privileges import _module_status
            scope = current_scope()
            protected = (getattr(settings, "AGENCY_MODE", False)
                or (getattr(settings, "SAAS_ENABLED", False) and scope is not None and scope.mode == "tenant"))
            if protected and _module_status(request.user.company_id).get(code) in (None, "UNINSTALLED"):
                raise PermissionDenied("Une licence valide pour ce module est requise.")
            return view(request, *args, **kwargs)
        return wrapped
    return deco
