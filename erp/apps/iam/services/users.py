"""Comptes utilisateurs : règles de gestion (§12.4) et transitions d'état (§11.1)."""
from apps.tenancy import db as transaction
from django.core.exceptions import PermissionDenied

from apps.audit.services import emit
from apps.core.errors import BusinessError
from apps.core.services.numbering import next_number
from apps.iam.models import PasswordResetToken, User
from apps.iam.services import passwords, sessions
from apps.iam.services.privileges import invalidate


def _protect_operator_identity(user, actor=None):
    from apps.core.context import get_user
    from apps.plateforme.models import PlatformOperatorGrant
    actor = actor or get_user()
    from apps.tenancy.ownership import protect_user_identity
    if protect_user_identity(user, actor):
        return
    if PlatformOperatorGrant.objects.filter(user_id=user.pk).exists() and not getattr(actor, "is_platform_operator", False):
        raise PermissionDenied("Seul un opérateur de plateforme peut modifier ce compte habilité.")


def active_superusers(company, exclude=None):
    qs = User.objects.filter(company=company, is_superuser=True, status=User.ACTIVE)
    if exclude is not None:
        qs = qs.exclude(pk=exclude.pk)
    return qs


def _ensure_superuser_remains(user):
    if user.is_superuser and not active_superusers(user.company, exclude=user).exists():
        raise BusinessError("LAST_SUPERUSER")


def check_user_licence(company, exclude=None):
    from apps.plateforme.models import strictest_licence_limit
    limit, module = strictest_licence_limit(company, "licence_max_users")
    if limit:
        qs = User.objects.filter(company=company, status__in=[User.ACTIVE, User.LOCKED])
        from apps.tenancy.context import current_scope
        scope = current_scope()
        if scope is not None and scope.mode == "tenant":
            qs = qs.filter(support_access__isnull=True)
        if exclude is not None:
            qs = qs.exclude(pk=exclude.pk)
        if qs.count() >= limit:
            raise BusinessError("LICENCE_MODULE_LIMIT", what="utilisateurs", n=limit, module=module.display_name)


@transaction.atomic
def save_user(user: User, *, actor, password="", profiles=None, branches=None, is_new=False, request=None):
    """Crée ou modifie un compte. Mot de passe vide à la création -> lien
    d'activation e-mailé et changement imposé à la première connexion."""
    _protect_operator_identity(user, actor)
    user.username = (user.username or "").strip().lower()
    user.last_name = (user.last_name or "").upper()
    if User.all_objects.filter(username__iexact=user.username).exclude(pk=user.pk).exists():
        raise BusinessError("USERNAME_EXISTS", field="username")
    if User.all_objects.filter(work_email__iexact=user.work_email).exclude(pk=user.pk).exists():
        raise BusinessError("EMAIL_EXISTS", field="work_email")

    before = None if is_new else User.objects.get(pk=user.pk)
    if user.is_superuser and (is_new or not before.is_superuser) and not actor.is_superuser:
        raise BusinessError("SUPERUSER_ONLY", field="is_superuser")
    if before is not None and before.is_superuser and not user.is_superuser:
        if not actor.is_superuser:
            raise BusinessError("SUPERUSER_ONLY", field="is_superuser")
        _ensure_superuser_remains(before)
    if is_new:
        check_user_licence(user.company)
    if is_new and not password and not (user.work_email or "").strip():
        # Without an address the activation link goes nowhere and the account can never sign in.
        raise BusinessError("PASSWORD_OR_EMAIL", field="new_password")
    if password:
        passwords.validate_policy(user, password, field="new_password")  # the user form field
    if not user.employee_no:
        user.employee_no = next_number(
            user.company, "USER", exists=lambda c: User.all_objects.filter(company=user.company, employee_no=c).exists())

    activation = False
    if is_new and not password:
        user.set_unusable_password()
        user.must_change_password = True
        activation = True
    user.save()
    if password:
        passwords.set_password(user, password, must_change=False)
    if profiles is not None:
        user.profiles.set(profiles)
    if branches is not None:
        ids = {b.pk for b in branches}
        if user.default_branch_id:
            ids.add(user.default_branch_id)
        user.branches.set(ids)
    elif user.default_branch_id and not user.branches.filter(pk=user.default_branch_id).exists():
        user.branches.add(user.default_branch_id)
    invalidate(user.company_id)
    if activation:
        passwords.send_link(user, PasswordResetToken.ACTIVATION, request)
    emit("ADMIN", "utilisateurs", "create" if is_new else "edit", obj=user,
         label=("Création" if is_new else "Modification") + f" du compte {user.username}")
    return user, activation


@transaction.atomic
def lock(user, note, actor=None):
    _protect_operator_identity(user, actor)
    if user.status != User.ACTIVE:
        raise BusinessError("STATUS_INCOMPATIBLE")
    _ensure_superuser_remains(user)
    user.status = User.LOCKED
    user.lock_reason = note or ""
    user.save(update_fields=["status", "lock_reason"])
    sessions.end_user_sessions(user, "KILLED_BY_ADMIN")
    emit("ADMIN", "utilisateurs", "lock", obj=user, label=f"Compte verrouillé · {user.username}",
         params={"motif": note}, security=True)


@transaction.atomic
def unlock(user, note="", actor=None):
    _protect_operator_identity(user, actor)
    if user.status != User.LOCKED:
        raise BusinessError("STATUS_INCOMPATIBLE")
    check_user_licence(user.company, exclude=user)
    user.status = User.ACTIVE
    user.failed_logins = 0
    user.lock_reason = ""
    user.save(update_fields=["status", "failed_logins", "lock_reason"])
    emit("ADMIN", "utilisateurs", "unlock", obj=user, label=f"Compte déverrouillé · {user.username}", security=True)


@transaction.atomic
def deactivate(user, note="", actor=None):
    _protect_operator_identity(user, actor)
    if user.status not in (User.ACTIVE, User.LOCKED):
        raise BusinessError("STATUS_INCOMPATIBLE")
    _ensure_superuser_remains(user)
    user.status = User.INACTIVE
    user.save(update_fields=["status"])
    sessions.end_user_sessions(user, "ACCOUNT_DISABLED")
    from apps.messagerie.models import MailAccount
    for acc in MailAccount.objects.filter(user=user, is_active=True):
        acc.is_active = False
        acc.save(update_fields=["is_active"])
    emit("ADMIN", "utilisateurs", "deactivate", obj=user, label=f"Compte désactivé · {user.username}", security=True)


@transaction.atomic
def reactivate(user, note="", actor=None):
    _protect_operator_identity(user, actor)
    if user.status != User.INACTIVE:
        raise BusinessError("STATUS_INCOMPATIBLE")
    check_user_licence(user.company, exclude=user)
    user.status = User.ACTIVE
    user.failed_logins = 0
    user.save(update_fields=["status", "failed_logins"])
    emit("ADMIN", "utilisateurs", "reactivate", obj=user, label=f"Compte réactivé · {user.username}", security=True)


def reset_password(user, request=None, actor=None):
    _protect_operator_identity(user, actor)
    if user.status != User.ACTIVE:
        raise BusinessError("STATUS_INCOMPATIBLE")
    user.must_change_password = True
    user.save(update_fields=["must_change_password"])
    sessions.end_user_sessions(user, "PASSWORD_CHANGED")
    url = passwords.send_link(user, PasswordResetToken.RESET, request)
    emit("ADMIN", "utilisateurs", "password_reset", obj=user,
         label=f"Mot de passe réinitialisé · {user.username}", security=True)
    return url


def deletable(user):
    """Jamais de suppression physique d'un compte qui s'est connecté : désactiver."""
    if user.username == "admin":
        return False, "Le compte « admin » n'est pas supprimable"
    if user.last_login_at:
        return False, "Le compte s'est déjà connecté : désactivez-le plutôt"
    return True, ""


@transaction.atomic
def delete_user(user):
    _protect_operator_identity(user)
    ok, reason = deletable(user)
    if not ok:
        raise BusinessError("NOT_DELETABLE")
    _ensure_superuser_remains(user)
    user.status = User.INACTIVE
    user.soft_delete()
    sessions.end_user_sessions(user, "ACCOUNT_DISABLED")
    from django.utils import timezone
    user.reset_tokens.filter(used_at__isnull=True).update(used_at=timezone.now())
    emit("ADMIN", "utilisateurs", "delete", obj=user, label=f"Compte supprimé · {user.full_name}")


@transaction.atomic
def change_own_password(request, old, new, confirm):
    user = request.user
    was_operator = user.is_platform_operator
    if not user.check_password(old or ""):
        raise BusinessError("PASSWORD_WRONG", field="old")
    if new != confirm:
        raise BusinessError("PASSWORD_CONFIRM", field="confirm")
    passwords.validate_policy(user, new, field="new")
    passwords.set_password(user, new)
    if was_operator:
        from apps.plateforme.models import PlatformOperatorGrant
        PlatformOperatorGrant.bind_credentials(user)
    from django.contrib.auth import update_session_auth_hash
    update_session_auth_hash(request, user)
    keep = sessions.current(request)
    if keep is not None:
        # la clé de session a pu changer (cycle_key) : on réaligne l'empreinte
        keep.session_key_hash = keep.hash_key(request.session.session_key)
        keep.save(update_fields=["session_key_hash", "updated_at"])
    sessions.end_user_sessions(user, "PASSWORD_CHANGED", keep=keep)
    emit("ADMIN", "utilisateurs", "password_change", obj=user, label=f"Mot de passe changé · {user.username}",
         security=True)
