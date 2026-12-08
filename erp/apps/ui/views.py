"""Services transverses de l'interface : palette ⌘K, notifications, pièces jointes."""
import mimetypes

from django.apps import apps as django_apps
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.http import FileResponse, Http404, JsonResponse
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_POST

from apps.core.models import Attachment, Notification
from apps.ui.crud import done, fail
from apps.ui.registry import ENTRIES, MENU_LABEL

MAX_UPLOAD = 10 * 1024 * 1024


@login_required
def palette(request):
    user = request.user
    items = [{"g": "Écrans", "t": e.title, "sub": MENU_LABEL[e.menu], "url": e.url}
             for e in ENTRIES if e.allowed(user)]
    if user.has_priv("ADMIN.utilisateurs.create"):
        items.append({"g": "Actions", "t": "Nouvel utilisateur", "url": reverse("sec-utilisateurs-list"),
                      "sheet": reverse("sec-utilisateurs-new")})
    if user.has_priv("ADMIN.sauvegardes.create"):
        items.append({"g": "Actions", "t": "Nouvelle sauvegarde", "url": reverse("sec-sauvegardes-list"),
                      "sheet": reverse("sec-sauvegardes-new")})
    if user.has_priv("ADMIN.utilisateurs.read"):
        from apps.iam.models import User
        for u in User.objects.filter(company=request.company)[:300]:
            items.append({"g": "Utilisateurs", "t": u.full_name or u.username, "sub": u.username,
                          "url": reverse("sec-utilisateurs-list"), "sheet": reverse("sec-utilisateurs-detail", args=[u.pk])})
    if user.has_priv("ADMIN.profils.edit_privileges"):
        from apps.iam.models import Profile
        for p in Profile.objects.filter(company=request.company):
            items.append({"g": "Profils", "t": p.name, "sub": "Privilèges", "url": reverse("sec-profils-list"),
                          "sheet": reverse("sec-profils-privileges", args=[p.pk])})
    from apps.espace.services import visible_contacts
    for c in visible_contacts(user)[:300]:
        items.append({"g": "Contacts", "t": str(c), "sub": c.company_name or c.best_email,
                      "url": reverse("perso-contacts-list"), "sheet": reverse("perso-contacts-detail", args=[c.pk])})
    from apps.ui import i18n
    t = i18n.catalog(getattr(request, "ui_lang", i18n.SOURCE))
    if t is not None:  # titres dans la langue de l'interface ; le français reste cherchable (« k »)
        for x in items:
            x["k"] = f"{x['t']} {x.get('sub', '')}"
            x["g"], x["t"] = t(x["g"]), t(x["t"])
            if x.get("sub"):
                x["sub"] = t(x["sub"])
    return JsonResponse({"items": items})


@login_required
def notifications(request):
    qs = Notification.objects.filter(user=request.user)[:30]
    items = list(qs)
    Notification.objects.filter(user=request.user, read_at__isnull=True).update(read_at=timezone.now())
    return render(request, "ui/notifications.html", {"items": items})


def _target(request, object_type, object_id, *, upload=False):
    """Apply the parent screen's permissions and record visibility to attachments."""
    try:
        model = django_apps.get_model(object_type)
    except (LookupError, ValueError):
        raise Http404
    from config.urls import SCREENS
    screens = [screen for screen in SCREENS if screen.model is model]
    if not screens:
        raise Http404
    permitted = False
    for screen in screens:
        if not screen.has(request, ".read"):
            continue
        if upload:
            privilege = (".attach" if object_type in {"accounting.entry", "business.document"}
                         else ".create" if object_type == "business.settlement" else ".edit")
            if not screen.has(request, privilege):
                continue
        permitted = True
        try:
            obj = screen.get_object(request, object_id)
        except Http404:
            continue
        if upload and object_type == "espace.contact":
            screen._guard(request, obj)
        return obj
    if permitted:
        raise Http404
    raise PermissionDenied


@login_required
@require_POST
def attach(request, object_type, object_id):
    obj = _target(request, object_type, object_id, upload=True)
    f = request.FILES.get("file")
    if not f:
        return fail(request, "Choisissez un fichier")
    if f.size > MAX_UPLOAD:
        return fail(request, "Fichier trop volumineux (10 Mo maximum)")
    from apps.plateforme.models import InstalledModule
    adm = InstalledModule.objects.filter(company=request.company, code="ADMIN").first()
    if adm and adm.quota_max_mb and adm.storage_used_bytes + f.size > adm.quota_max_mb * 1048576:
        from apps.core.errors import msg
        return fail(request, msg("QUOTA_EXCEEDED"), status=507)
    a = Attachment(company=request.company, object_type=object_type, object_id=obj.pk, file_name=f.name[:200],
                   size=f.size, mime=f.content_type or mimetypes.guess_type(f.name)[0] or "", uploaded_by=request.user)
    a.file.save(f.name, f, save=True)
    from apps.audit.services import emit
    emit("ADMIN", "pieces", "create", obj=obj, label=f"Pièce jointe ajoutée · {f.name}")
    ref = request.META.get("HTTP_REFERER") or "/"
    return done(request, ref, f"Document joint · {f.name}", "clip")


@login_required
def attachment(request, pk):
    a = get_object_or_404(Attachment, pk=pk, company=request.company)
    _target(request, a.object_type, a.object_id)
    return FileResponse(a.file.open("rb"), as_attachment=True, filename=a.file_name)


def denied(request, exception=None):
    return render(request, "ui/403.html", {"message": str(exception or "")}, status=403)


def not_found(request, exception=None):
    return render(request, "ui/404.html", status=404)


# ─── Langues ────────────────────────────────────────────────────────────────
def set_language(request):
    """Sélecteur de la barre du haut : change la langue de l'interface, enregistrée dans le profil."""
    from django.shortcuts import redirect
    from django.utils.http import url_has_allowed_host_and_scheme
    from apps.ui import i18n
    if request.method != "POST":
        raise Http404
    lang = i18n.norm(request.POST.get("lang"))
    request.session["ui_lang"] = lang
    u = request.user
    if u.is_authenticated:
        from apps.ui.i18n_middleware import LOCALES
        u.language = LOCALES[lang]
        u.save(update_fields=["language"])
    else:
        request.session["ui_lang_login"] = lang
    nxt = request.POST.get("next") or request.META.get("HTTP_REFERER") or "/"
    if not url_has_allowed_host_and_scheme(nxt, {request.get_host()}):
        nxt = "/"
    return redirect(nxt)


def i18n_js(request, lang):
    """Catalogue de traduction pour les textes produits par JavaScript (toasts, dialogues, éditeurs)."""
    import json
    from django.http import HttpResponse
    from apps.ui import i18n
    t = i18n.catalog(i18n.norm(lang))
    payload = json.dumps(t.js() if t else {"lang": i18n.SOURCE, "exact": {}, "patterns": []}, ensure_ascii=False)
    resp = HttpResponse(f"window.BS_I18N={payload};", content_type="application/javascript; charset=utf-8")
    resp["Cache-Control"] = "public, max-age=86400"
    return resp
