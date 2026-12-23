"""Sécurité des sessions applicatives.

- session fermée à distance (admin, max sessions, mot de passe changé) -> déconnexion
- verrouillage d'écran (manuel ou après inactivité) -> écran de verrouillage / 423
- mot de passe expiré ou à changer -> page de changement imposée
"""
from datetime import timedelta
from urllib.parse import urlencode

from django.contrib import messages
from django.contrib.auth import logout
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils import timezone

from apps.core.errors import msg

_OPEN_PREFIXES = ("/assistance/entrer/", "/static/", "/media/", "/api/v1/sync/", "/connexion", "/mot-de-passe/oublie",
                  "/mot-de-passe/lien/")
_LOCK_ALLOWED = ("/assistance/terminer/", "/moi/session/deverrouiller/", "/deconnexion/", "/moi/session/etat/")
_PWD_ALLOWED = ("/mot-de-passe/changer/", "/deconnexion/", "/moi/session/")
_SEEN_EVERY = 30  # secondes


def _is_ajax(request):
    return request.headers.get("X-Requested-With") == "fetch" or request.headers.get("Accept", "").startswith("application/json")


class SessionSecurityMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        user = getattr(request, "user", None)
        path = request.path_info
        if user is None or not user.is_authenticated or path.startswith(_OPEN_PREFIXES):
            return self.get_response(request)

        from apps.iam.services import passwords, sessions
        s = sessions.current(request)
        if s is None or s.ended_at is not None or s.user_id != user.pk:
            reason = s.get_end_reason_display() if s is not None and s.end_reason else "Session expirée"
            logout(request)
            if _is_ajax(request):
                return JsonResponse({"code": "SESSION_ENDED", "message": reason, "redirect": reverse("iam:login")}, status=401)
            messages.info(request, f"Votre session a été fermée : {reason.lower()}.")
            return redirect(f"{reverse('iam:login')}?" + urlencode({"next": request.get_full_path()}))
        request.app_session = s

        now = timezone.now()
        lock_minutes = getattr(getattr(user.company, "settings", None), "lock_after_minutes", 30) or 0
        is_poll = path.startswith("/moi/session/etat/") and not request.GET.get("actif")
        # Sécurité côté serveur : une session inactive depuis N minutes est verrouillée
        if lock_minutes and not s.locked_at and s.last_seen_at + timedelta(minutes=lock_minutes) < now:
            s.locked_at = now
            s.save(update_fields=["locked_at", "updated_at"])
        if s.locked_at and not path.startswith(_LOCK_ALLOWED):
            if _is_ajax(request) or request.method != "GET":
                return JsonResponse({"code": "SESSION_LOCKED", "message": msg("SESSION_LOCKED")}, status=423)
            return render(request, "iam/locked.html", {"next": request.get_full_path()}, status=423)
        if not is_poll and (now - s.last_seen_at).total_seconds() > _SEEN_EVERY:
            s.last_seen_at = now
            s.save(update_fields=["last_seen_at", "updated_at"])

        from apps.iam.mfa import requires_mfa, assured
        # The lock screen (unlock, lock state, sign-out) must work before the code step is done,
        # otherwise a session locked at the MFA page can never be unlocked (QA DEF-13).
        if not path.startswith(('/moi/securite/mfa/', '/ui/langue/', '/ui/i18n/') + _LOCK_ALLOWED) and requires_mfa(user) and not assured(request):
            if _is_ajax(request) or request.method != 'GET':
                return JsonResponse({'code':'MFA_REQUIRED','redirect':reverse('iam:mfa')},status=403)
            return redirect('iam:mfa')
        if passwords.is_expired(user) and not path.startswith(_PWD_ALLOWED + ('/moi/securite/mfa/',)) :
            if _is_ajax(request):
                return JsonResponse({"code": "PASSWORD_CHANGE_REQUIRED", "redirect": reverse("iam:password_change")},
                                    status=403)
            return redirect("iam:password_change")
        return self.get_response(request)
