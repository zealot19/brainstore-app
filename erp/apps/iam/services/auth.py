"""Authentification (spécification §12.1) : contrôles de statut, échecs, agence,
sessions, mot de passe expiré, limitation de débit."""
from datetime import timedelta

from django.contrib.auth import login as dj_login
from django.contrib.auth import logout as dj_logout
from django.utils import timezone

from apps.core.errors import BusinessError
from apps.core.models import Branch
from apps.core.services.company import settings_for
from apps.iam.models import LoginAttempt, User
from apps.iam.services import sessions

RATE_LIMIT = 10          # tentatives…
RATE_WINDOW = 15         # …par 15 minutes (IP + identifiant)


def _attempt(username, request, success, reason=""):
    LoginAttempt.objects.create(username=(username or "")[:120], ip=sessions.client_ip(request),
                                success=success, reason=reason)


def rate_limited(username, request) -> bool:
    since = timezone.now() - timedelta(minutes=RATE_WINDOW)
    return LoginAttempt.objects.filter(username__iexact=username or "", ip=sessions.client_ip(request),
                                       success=False, at__gte=since).count() >= RATE_LIMIT


def register_failure(user, request, reason="login_failed"):
    """Incrémente le compteur d'échecs ; verrouille au seuil du Paramétrage."""
    from apps.audit.services import emit
    user.failed_logins = (user.failed_logins or 0) + 1
    fields = ["failed_logins"]
    limit = settings_for(user.company).max_failed_logins or 5
    locked = False
    if user.status == User.ACTIVE and user.failed_logins >= limit:
        user.status = User.LOCKED
        user.lock_reason = f"Verrouillage automatique après {user.failed_logins} échecs de connexion"
        fields += ["status", "lock_reason"]
        locked = True
    user.save(update_fields=fields)
    emit("ADMIN", "utilisateurs", reason, obj=user, label=f"Échec de connexion · {user.username}",
         status="ERROR", user=user, security=True)
    if locked:
        sessions.end_user_sessions(user, "ACCOUNT_DISABLED")
        from apps.core.services.notifications import notify_admins
        notify_admins(user.company, "ACCOUNT_LOCKED", f"Compte verrouillé : {user.username}",
                      user.lock_reason, link=f"/securite/utilisateurs/?filter={User.LOCKED}")
        emit("ADMIN", "utilisateurs", "lock", obj=user, label=f"Compte verrouillé automatiquement · {user.username}",
             user=user, security=True)
    return locked


def login(request, username, password, branch_code=None):
    """Renvoie l'utilisateur connecté ou lève BusinessError (message générique
    pour un identifiant inconnu : pas d'énumération des comptes)."""
    from apps.audit.services import emit
    username = (username or "").strip().lower()
    if rate_limited(username, request):
        _attempt(username, request, False, "rate_limited")
        raise BusinessError("LOGIN_FAILED")
    user = User.objects.filter(username__iexact=username).first() or \
        User.objects.filter(work_email__iexact=username).first()
    if user is None:
        _attempt(username, request, False, "unknown")
        raise BusinessError("LOGIN_FAILED")
    if not user.company.is_active or user.status == User.INACTIVE:
        _attempt(username, request, False, "disabled")
        raise BusinessError("ACCOUNT_DISABLED")
    if user.status == User.LOCKED:
        _attempt(username, request, False, "locked")
        raise BusinessError("ACCOUNT_LOCKED")
    if not user.check_password(password or ""):
        _attempt(username, request, False, "bad_password")
        if register_failure(user, request):
            raise BusinessError("ACCOUNT_LOCKED")
        raise BusinessError("LOGIN_FAILED")

    # Agence de travail : autorisée et ouverte ; par défaut l'agence principale
    branch = user.default_branch
    if branch_code:
        branch = Branch.objects.filter(company=user.company, code=branch_code.upper()).first()
        if branch is None or not user.branches.filter(pk=branch.pk).exists():
            _attempt(username, request, False, "branch")
            raise BusinessError("BRANCH_NOT_ALLOWED", field="branch")
    if branch is not None and branch.status != Branch.ACTIVE:
        _attempt(username, request, False, "branch_closed")
        raise BusinessError("BRANCH_CLOSED", field="branch")

    import time
    request.session.pop("mfa_generation", None)
    request.session.pop("mfa_pending", None)
    dj_login(request, user, backend="apps.iam.backends.UsernameOrEmailBackend")
    request.session["mfa_password_at"] = time.time()
    request.session["branch_id"] = str(branch.pk) if branch else ""
    sessions.start_session(request, user, branch)
    from apps.iam.mfa import requires_mfa
    if requires_mfa(user):
        request.session['mfa_pending_login']=True
        _attempt(username,request,True,'password_verified')
        emit('ADMIN','utilisateurs','password_verified',obj=user,label=f'Mot de passe vérifié · {user.username}',user=user,security=True)
    else:
        user.failed_logins = 0
        user.last_login_at = timezone.now()
        user.save(update_fields=["failed_logins", "last_login_at"])
        _attempt(username, request, True)
        emit("ADMIN", "utilisateurs", "login", obj=user, label=f"Connexion · {user.username}", user=user, security=True)
    return user


def logout(request):
    from apps.audit.services import emit
    s = sessions.current(request)
    if s:
        sessions.end_session(s, "LOGOUT")
    if request.user.is_authenticated:
        emit("ADMIN", "utilisateurs", "logout", obj=request.user, label=f"Déconnexion · {request.user.username}",
             security=True)
    dj_logout(request)


def switch_branch(request, branch_code):
    user = request.user
    b = Branch.objects.filter(company=user.company, code=(branch_code or "").upper()).first()
    if b is None or not user.branches.filter(pk=b.pk).exists():
        raise BusinessError("BRANCH_NOT_ALLOWED")
    if b.status != Branch.ACTIVE:
        raise BusinessError("BRANCH_CLOSED")
    request.session["branch_id"] = str(b.pk)
    s = sessions.current(request)
    if s:
        s.branch = b
        s.save(update_fields=["branch", "updated_at"])
    return b
