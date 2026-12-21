from django.contrib.auth.backends import ModelBackend
from django.db.models import Q

from apps.iam.models import User


class UsernameOrEmailBackend(ModelBackend):
    """Connexion par identifiant ou e-mail professionnel (insensible à la casse)."""

    def user_can_authenticate(self, user):
        allowed = super().user_can_authenticate(user) and user.company.is_active
        if allowed:
            from apps.tenancy.context import current_scope
            scope = current_scope()
            if scope is not None and scope.mode == "tenant":
                from apps.core.models import SupportAccess
                if SupportAccess.objects.filter(user_id=user.pk).exists():
                    return False
        return allowed

    def authenticate(self, request, username=None, password=None, **kwargs):
        user = User.objects.filter(Q(username__iexact=username) | Q(work_email__iexact=username)).first()
        if user and user.check_password(password or "") and self.user_can_authenticate(user):
            return user
        return None

    def get_user(self, user_id):
        user = User.objects.filter(pk=user_id).first()
        return user if user and self.user_can_authenticate(user) else None
