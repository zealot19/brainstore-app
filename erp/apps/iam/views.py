"""Connexion, déconnexion, mots de passe, verrouillage d'écran, agence de travail."""
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils import timezone
from apps.tenancy.urls import safe_next
from django.views.decorators.http import require_POST

from apps.core.errors import BusinessError, msg
from apps.core.models import Branch
from apps.iam.models import User
from apps.iam.services import auth, passwords, sessions
from apps.ui.crud import done, fail


def _home(user):
    from apps.tenancy.context import current_scope
    scope = current_scope()
    if scope and scope.mode == "control":
        return reverse("platform-home")
    from apps.ui.registry import home_for
    return home_for(user).url


def login_view(request):
    if request.user.is_authenticated:
        return redirect(_home(request.user))
    ctx = {"username": "", "branch": "", "error": ""}
    nxt = request.GET.get("next") or request.POST.get("next") or ""
    if request.method == "POST":
        ctx["username"] = request.POST.get("username", "")
        ctx["branch"] = request.POST.get("branch", "")
        try:
            user = auth.login(request, ctx["username"], request.POST.get("password", ""), ctx["branch"] or None)
        except BusinessError as e:
            ctx["error"] = e.message
        else:
            from apps.iam.mfa import requires_mfa
            if requires_mfa(user):
                if nxt and safe_next(request, nxt):request.session['mfa_next']=nxt
                return redirect('iam:mfa')
            if passwords.is_expired(user):
                if nxt and safe_next(request, nxt):
                    request.session["password_change_next"] = nxt
                return redirect("iam:password_change")
            if nxt and safe_next(request, nxt):
                return redirect(nxt)
            return redirect(_home(user))
    ctx["next"] = nxt
    ctx["branches"] = Branch.objects.filter(status=Branch.ACTIVE).order_by("code")
    return render(request, "iam/login.html", ctx)


@require_POST
def logout_view(request):
    auth.logout(request)
    if request.headers.get("X-Requested-With") == "fetch":
        return JsonResponse({"redirect": reverse("iam:login")})
    return redirect("iam:login")


@login_required
def password_change(request):
    user = request.user
    forced = passwords.is_expired(user)
    err = {}
    if request.method == "POST":
        try:
            from apps.iam.services.users import change_own_password
            change_own_password(request, request.POST.get("old", ""), request.POST.get("new", ""),
                                request.POST.get("confirm", ""))
        except BusinessError as e:
            err = {"field": e.field, "message": e.message}
            if request.headers.get("X-Requested-With") == "fetch":
                return JsonResponse({"error": e.message}, status=422)
        else:
            target = request.session.pop("password_change_next", "")
            destination = target if forced and target and safe_next(request, target) else (
                _home(user) if forced else reverse("espace:profile"))
            return done(request, destination,
                        "Mot de passe changé · autres sessions fermées", "lock")
    return render(request, "iam/password_change.html", {
        "forced": forced, "err": err, "min": user.company.settings.password_min_length,
        "must": user.must_change_password})


def reset_request(request):
    sent = False
    if request.method == "POST":
        email = request.POST.get("email", "").strip()
        user = User.objects.filter(work_email__iexact=email, status=User.ACTIVE).first()
        if user is not None:  # même réponse dans tous les cas (pas d'énumération)
            passwords.send_link(user, "RESET", request)
        sent = True
    return render(request, "iam/reset_request.html", {"sent": sent})


def reset_confirm(request, token):
    t = passwords.use_token(token)
    if t is None:
        return render(request, "iam/reset_confirm.html", {"invalid": True})
    err = {}
    if request.method == "POST":
        new, confirm = request.POST.get("new", ""), request.POST.get("confirm", "")
        try:
            if new != confirm:
                raise BusinessError("PASSWORD_CONFIRM", field="confirm")
            passwords.validate_policy(t.user, new, field="new")
            passwords.set_password(t.user, new)
            t.used_at = timezone.now()
            t.save(update_fields=["used_at"])
            sessions.end_user_sessions(t.user, "PASSWORD_CHANGED")
            if t.user.status == User.LOCKED:
                t.user.status, t.user.failed_logins = User.ACTIVE, 0
                t.user.save(update_fields=["status", "failed_logins"])
            from apps.audit.services import emit
            emit("ADMIN", "utilisateurs", "password_change", obj=t.user, user=t.user, security=True,
                 label=f"Mot de passe défini par lien · {t.user.username}")
        except BusinessError as e:
            err = {"field": e.field, "message": e.message}
        else:
            messages.success(request, "Mot de passe enregistré. Vous pouvez vous connecter.")
            return redirect("iam:login")
    return render(request, "iam/reset_confirm.html", {"user": t.user, "err": err,
                                                      "min": t.user.company.settings.password_min_length,
                                                      "activation": t.purpose == "ACTIVATION"})


@login_required
@require_POST
def lock(request):
    sessions.lock(request)
    return JsonResponse({"ok": True})


@login_required
@require_POST
def unlock(request):
    if sessions.unlock(request, request.POST.get("password", "")):
        return JsonResponse({"ok": True})
    request.user.refresh_from_db()
    if request.user.status != User.ACTIVE:
        auth.logout(request)
        return JsonResponse({"ok": False, "message": msg("ACCOUNT_LOCKED"), "redirect": reverse("iam:login")}, status=403)
    return JsonResponse({"ok": False, "message": msg("PASSWORD_WRONG")}, status=400)


@login_required
def state(request):
    s = getattr(request, "app_session", None)
    return JsonResponse({"locked": bool(s and s.locked_at)})


@login_required
@require_POST
def switch_branch(request):
    try:
        b = auth.switch_branch(request, request.POST.get("branch", ""))
    except BusinessError as e:
        return fail(request, e.message)
    return done(request, request.META.get("HTTP_REFERER") or "/", f"Agence de travail : {b.name}", "check")
