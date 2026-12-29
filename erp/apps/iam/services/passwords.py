"""Politique de mots de passe, historique, jetons de réinitialisation/activation."""
import hashlib
import secrets
from datetime import timedelta

from django.contrib.auth.hashers import check_password
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.urls import reverse
from django.utils import timezone

from apps.core.errors import BusinessError
from apps.core.services.company import settings_for
from apps.iam.models import PasswordHistory, PasswordResetToken

HISTORY = 5
TOKEN_HOURS = 24


def validate_policy(user, password, field="password"):
    s = settings_for(user.company)
    n = max(8, s.password_min_length or 8)
    if len(password or "") < n:
        raise BusinessError("PASSWORD_TOO_SHORT", field=field, n=n)
    try:
        validate_password(password, user)
    except ValidationError as error:
        raise BusinessError("PASSWORD_POLICY", field=field, detail=" ".join(error.messages)) from error
    for h in PasswordHistory.objects.filter(user=user)[:HISTORY]:
        if check_password(password, h.hash):
            raise BusinessError("PASSWORD_REUSED", field=field)


def set_password(user, password, must_change=False):
    """Change le mot de passe (politique déjà validée) et tient l'historique (5)."""
    from apps.tenancy.support import deny_identity_changes
    deny_identity_changes(user)
    user.set_password(password)
    user.password_changed_at = timezone.now()
    user.must_change_password = must_change
    user.save(update_fields=["password", "password_changed_at", "must_change_password"])
    PasswordHistory.objects.create(user=user, hash=user.password)
    for old in PasswordHistory.objects.filter(user=user)[HISTORY:]:
        old.delete()


def is_expired(user) -> bool:
    if user.must_change_password:
        return True
    days = settings_for(user.company).password_expiry_days
    if not days or not user.password_changed_at:
        return False
    return user.password_changed_at + timedelta(days=days) < timezone.now()


def _hash(token):
    return hashlib.sha256(token.encode()).hexdigest()


def make_token(user, purpose=PasswordResetToken.RESET):
    from apps.tenancy.support import deny_identity_changes
    deny_identity_changes(user)
    raw = secrets.token_urlsafe(32)
    PasswordResetToken.objects.create(user=user, token_hash=_hash(raw), purpose=purpose,
                                      expires_at=timezone.now() + timedelta(hours=TOKEN_HOURS))
    return raw


def use_token(raw):
    t = PasswordResetToken.objects.filter(token_hash=_hash(raw or ""), used_at__isnull=True,
                                          expires_at__gt=timezone.now()).select_related("user").first()
    return t


def send_link(user, purpose, request=None):
    """Envoie le lien (24 h) par le compte e-mail système s'il existe, sinon EMAIL_BACKEND."""
    raw = make_token(user, purpose)
    path = reverse("iam:reset_confirm", args=[raw])
    url = request.build_absolute_uri(path) if request is not None else path
    company = settings_for(user.company)
    from apps.ui.i18n import norm
    name = user.first_name or user.last_name
    # The message follows the language of the person who receives it.
    if norm(user.language) == "en" and purpose == PasswordResetToken.ACTIVATION:
        subject = f"Activate your {company.short_name or company.name} account"
        body = (f"Hello {name},\n\nAn account has been created for you on the ERP "
                f"(username: {user.username}).\nSet your password (link valid for 24 hours):\n{url}\n")
    elif norm(user.language) == "en":
        subject = "Reset your password"
        body = (f"Hello {name},\n\nA password reset was requested for your account.\n"
                f"Choose a new password (link valid for 24 hours):\n{url}\n\n"
                "If you did not request this, ignore this message.\n")
    elif purpose == PasswordResetToken.ACTIVATION:
        subject = f"Activation de votre compte {company.short_name or company.name}"
        body = (f"Bonjour {user.first_name or user.last_name},\n\nUn compte a été créé pour vous sur l'ERP "
                f"(identifiant : {user.username}).\nDéfinissez votre mot de passe (lien valable 24 h) :\n{url}\n")
    else:
        subject = "Réinitialisation de votre mot de passe"
        body = (f"Bonjour {user.first_name or user.last_name},\n\nUne réinitialisation de votre mot de passe a été "
                f"demandée.\nChoisissez un nouveau mot de passe (lien valable 24 h) :\n{url}\n\n"
                "Si vous n'êtes pas à l'origine de cette demande, ignorez ce message.\n")
    from apps.messagerie.services.sending import send_system_mail
    if not send_system_mail(user.company, [user.work_email], subject, body):
        send_mail(subject, body, None, [user.work_email], fail_silently=True)
    return url
