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
    return JsonResponse({"items": items})


@login_required
def notifications(request):
    qs = Notification.objects.filter(user=request.user)[:30]
    items = list(qs)
    Notification.objects.filter(user=request.user, read_at__isnull=True).update(read_at=timezone.now())
    return render(request, "ui/notifications.html", {"items": items})


def _target(company, object_type, object_id):
    try:
        model = django_apps.get_model(object_type)
    except (LookupError, ValueError):
        raise Http404
    mgr = getattr(model, "all_objects", model._default_manager)
    qs = mgr.filter(pk=object_id)
    if any(f.name == "company" for f in model._meta.concrete_fields):
        qs = qs.filter(company=company)
    obj = qs.first()
    if obj is None:
        raise Http404
    return obj


@login_required
@require_POST
def attach(request, object_type, object_id):
    obj = _target(request.company, object_type, object_id)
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
    return FileResponse(a.file.open("rb"), as_attachment=True, filename=a.file_name)


def denied(request, exception=None):
    return render(request, "ui/403.html", {"message": str(exception or "")}, status=403)


def not_found(request, exception=None):
    return render(request, "ui/404.html", status=404)
