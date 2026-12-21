"""Global authority is explicit and is valid only in the control database."""
from django.core.exceptions import PermissionDenied

from .context import current_scope
from .models import PlatformAuthority


def require_general_admin(actor):
    scope = current_scope()
    if (scope is None or scope.mode != "control" or actor is None
            or not getattr(actor, "is_active", False)
            or getattr(getattr(actor, "_state", None), "db", None) != "default"
            or not actor.is_platform_operator
            or not PlatformAuthority.objects.filter(pk=1, user_id=actor.pk).exists()):
        raise PermissionDenied("General Administrator access required")
    return actor
