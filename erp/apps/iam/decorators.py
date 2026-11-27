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
