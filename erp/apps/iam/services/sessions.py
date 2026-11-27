"""Sessions applicatives : ouverture, fermeture, limite, verrouillage d'écran."""
import re

from django.utils import timezone

from apps.iam.models import UserSession


def describe_user_agent(ua: str) -> str:
    ua = ua or ""
    browser = next((b for k, b in [("Edg/", "Edge"), ("OPR/", "Opera"), ("Firefox/", "Firefox"),
                                   ("Chrome/", "Chrome"), ("Safari/", "Safari")] if k in ua), "Navigateur")
    m = re.search(r"(Edg|Firefox|Chrome|Version)/(\d+)", ua)
    ver = f" {m.group(2)}" if m else ""
    os_ = next((o for k, o in [("Windows NT 10", "Windows"), ("Windows", "Windows"), ("Mac OS X", "macOS"),
                               ("Android", "Android"), ("iPhone", "iOS"), ("iPad", "iPadOS"), ("Linux", "Linux")]
                if k in ua), "")
    return f"{browser}{ver}" + (f" · {os_}" if os_ else "")


def client_ip(request):
    fwd = request.META.get("HTTP_X_FORWARDED_FOR", "")
    return (fwd.split(",")[0].strip() if fwd else request.META.get("REMOTE_ADDR")) or None


def active_sessions(user):
    return UserSession.objects.filter(user=user, ended_at__isnull=True)


def start_session(request, user, branch):
    from apps.core.services.company import settings_for
    if not request.session.session_key:
        request.session.save()
    s = UserSession.objects.create(
        user=user, session_key_hash=UserSession.hash_key(request.session.session_key),
        ip=client_ip(request), user_agent=(request.META.get("HTTP_USER_AGENT", "") or "")[:255], branch=branch)
    request.session["app_session_id"] = str(s.pk)
    # Limite de sessions simultanées : on ferme la plus ancienne
    limit = settings_for(user.company).max_concurrent_sessions or 3
    live = list(active_sessions(user).order_by("created_at"))
    for old in live[:max(0, len(live) - limit)]:
        end_session(old, "MAX_SESSIONS")
    return s


def end_session(s: UserSession, reason):
    if s.ended_at:
        return
    s.ended_at = timezone.now()
    s.end_reason = reason
    s.save(update_fields=["ended_at", "end_reason", "updated_at"])
    # La session Django est vidée à la requête suivante par SessionSecurityMiddleware
    # (on ne conserve que l'empreinte de la clé, jamais la clé elle-même).


def end_user_sessions(user, reason, keep=None):
    n = 0
    for s in active_sessions(user):
        if keep is not None and s.pk == keep.pk:
            continue
        end_session(s, reason)
        n += 1
    return n


def current(request):
    sid = request.session.get("app_session_id")
    if not sid:
        return None
    return UserSession.objects.filter(pk=sid).first()


def lock(request):
    s = current(request)
    if s and not s.locked_at:
        s.locked_at = timezone.now()
        s.save(update_fields=["locked_at", "updated_at"])
        from apps.audit.services import emit
        emit("ADMIN", "session", "lock", label="Écran verrouillé", security=True)
    return s


def unlock(request, password):
    """Déverrouille l'écran ; un mauvais mot de passe compte comme un échec de connexion."""
    from apps.iam.services.auth import register_failure
    user = request.user
    s = current(request)
    if not user.check_password(password or ""):
        register_failure(user, request, "unlock_failed")
        return False
    if s:
        s.locked_at = None
        s.last_seen_at = timezone.now()
        s.save(update_fields=["locked_at", "last_seen_at", "updated_at"])
    if user.failed_logins:
        user.failed_logins = 0
        user.save(update_fields=["failed_logins"])
    from apps.audit.services import emit
    emit("ADMIN", "session", "unlock", label="Écran déverrouillé", security=True)
    return True
