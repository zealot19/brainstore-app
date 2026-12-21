"""Support identities cannot authenticate with a password or ordinary backend."""
from django.utils import timezone
from apps.core.models import SupportAccess


class SupportBackend:
    def authenticate(self, request, **kwargs):
        return None

    def get_user(self, user_id):
        from .context import current_scope
        scope = current_scope()
        if scope is None or scope.mode != "tenant":
            return None
        access = SupportAccess.objects.select_related("user").filter(user_id=user_id,
            expires_at__gt=timezone.now(), revoked_at__isnull=True).first()
        return access.user if access is not None and access.user.is_active else None
