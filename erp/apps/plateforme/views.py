"""Tableau de bord, maintenance et modules."""
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.http import Http404
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_POST

from apps.core.errors import BusinessError
from apps.iam.decorators import require_priv
from apps.plateforme.forms import ModuleConfigForm
from apps.plateforme.models import InstalledModule, ModuleUpdateJob
from apps.plateforme.services import dashboard as dash
from apps.plateforme.services import maintenance, modules as modsvc
from apps.ui.crud import done, fail, is_fetch


@login_required
def dashboard(request):
    from apps.iam.services.privileges import has_any
    if not has_any(request.user, "ADMIN."):
        from apps.ui.registry import home_for
        from django.shortcuts import redirect
        return redirect(home_for(request.user).url)
    has = request.user.has_priv
    can = {"users": has("ADMIN.utilisateurs.read"), "profiles": has("ADMIN.profils.read"),
           "modules": has("ADMIN.modules.read"), "backups": has("ADMIN.sauvegardes.read"),
           "history": has("ADMIN.historique.read"), "maintenance": has_any(request.user, "ADMIN.maintenance.")}
    can["any"] = any(can.values())
    metrics = dash.metrics(request.company) if can["any"] else {}
    return render(request, "plateforme/dashboard.html", {"m": metrics, "can": can, "today": timezone.localdate()})


@require_POST
@login_required
def maintenance_run(request, kind):
    priv = {"cache": "clear_cache", "logs": "clear_logs", "brouillons": "clear_drafts"}.get(kind)
    if not priv:
        raise Http404
    if not request.user.has_priv(f"ADMIN.maintenance.{priv}"):
        raise PermissionDenied
    fn = {"cache": maintenance.clear_cache, "logs": maintenance.clear_logs, "brouillons": maintenance.clear_drafts}[kind]
    freed, n = fn(request.company, request.user)
    dash.invalidate(request.company)
    txt = f"{n} brouillon(s) supprimé(s)" if kind == "brouillons" else f"{freed / 1048576:.1f} Mo libérés".replace(".", ",")
    return done(request, reverse("plateforme:dashboard"), txt, "trash")


def _mod(request, code):
    return get_object_or_404(InstalledModule, company=request.company, code=code)


@require_priv("ADMIN.modules.read")
def modules(request):
    from django.conf import settings
    from urllib.parse import urlencode
    from apps.plateforme.services.bundled import catalogue
    cards = catalogue(request.company)
    installed = {mod.code: mod for mod in InstalledModule.objects.filter(company=request.company)}
    agency = getattr(settings, "AGENCY_MODE", False)
    for card in cards:
        card['installed'] = installed.get(card['code'])
        if agency and card['code'] != 'ADMIN':
            instance = settings.AGENCY_INSTANCE
            card['activation_url'] = instance['company_url'].rstrip('/') + '/configuration/licences/?' + urlencode({
                'agency': instance['branch_id'], 'module': card['code']})
    return render(request, "plateforme/modules.html", {"cards": cards, "agency_node": agency})


@require_priv("ADMIN.modules.configure")
def module_config(request, code):
    mod = _mod(request, code)
    form = ModuleConfigForm(request.POST or None, instance=mod)
    if request.method == "POST" and form.is_valid():
        try:
            d = form.cleaned_data
            mod.refresh_from_db()
            modsvc.configure(mod, d["backup_data_every"], d["backup_files_every"], d["quota_max_mb"], d["quota_alert_mb"],
                             request.user)
        except BusinessError as e:
            form.add_error(e.field, e.message)
        else:
            return done(request, reverse("plateforme:modules"), "Configuration enregistrée", "sliders")
    if not is_fetch(request) and request.method == "GET":
        from django.shortcuts import redirect
        return redirect(reverse("plateforme:modules") + f"?open={request.path}")
    return render(request, "plateforme/module_config.html", {"form": form, "mod": mod},
                  status=422 if request.method == "POST" else 200)


@require_POST
@require_priv("ADMIN.modules.licence")
def module_licence(request, code):
    from apps.plateforme.services.bundled import activate_company_module
    try:
        info = activate_company_module(request.company, code, request.POST.get("note", ""), request.user)
    except BusinessError as e:
        return fail(request, e.message)
    until = info["expires_on"].strftime("%d/%m/%Y") if info["expires_on"] else "permanente"
    return done(request, reverse("plateforme:modules"), f"Licence renouvelée · {until}", "key")


@require_POST
@require_priv("ADMIN.modules.uninstall")
def module_uninstall(request, code):
    mod = _mod(request, code)
    try:
        modsvc.uninstall(mod, request.POST.get("note", ""), request.user)
    except BusinessError as e:
        return fail(request, e.message)
    return done(request, reverse("plateforme:modules"), f"{mod.display_name} désinstallé", "trash")


@require_priv("ADMIN.modules.read")
def module_catalog(request, code):
    from apps.iam.models import FunctionCatalog
    mod = _mod(request, code)
    fns = FunctionCatalog.objects.filter(module_code=code).prefetch_related("privileges")
    return render(request, "plateforme/module_catalog.html", {"mod": mod, "fns": fns})


@require_priv("ADMIN.modules.install")
def module_install(request):
    from django.conf import settings
    if getattr(settings, 'AGENCY_MODE', False) or getattr(settings, 'SAAS_ENABLED', False):
        raise Http404
    # Retain standalone publisher update compatibility for older deployments.
    job, err = None, ""
    if request.method == "POST":
        f = request.FILES.get("package")
        if not f:
            err = "Choisissez le paquet du module (.zip)"
        else:
            try:
                job, mod = modsvc.install_package(request.company, f, request.user)
            except BusinessError as e:
                err = e.message
                job = ModuleUpdateJob.objects.filter(company=request.company).first()
        from apps.plateforme.services.dashboard import invalidate
        invalidate(request.company)
    if not is_fetch(request) and request.method == "GET":
        from django.shortcuts import redirect
        return redirect(reverse("plateforme:modules") + f"?open={request.path}")
    return render(request, "plateforme/module_install.html", {"job": job, "err": err, "steps": ModuleUpdateJob.STEPS})


@require_priv("ADMIN.sauvegardes.read")
def background_jobs(request):
    from apps.plateforme.models import BackgroundJob
    return render(request, "plateforme/background_jobs.html", {
        "jobs": BackgroundJob.objects.filter(company=request.company).order_by('-created_at')[:100],
        "can_retry": request.user.has_priv("ADMIN.sauvegardes.create"),
    })


@require_POST
@require_priv("ADMIN.sauvegardes.read", "ADMIN.sauvegardes.create")
def retry_background_job(request, pk):
    from django.http import HttpResponse
    from django.shortcuts import redirect
    from apps.plateforme.models import BackgroundJob
    from apps.plateforme.services.jobs import retry_failed
    job = get_object_or_404(BackgroundJob, pk=pk, company=request.company, task_kind='BACKUP')
    if not retry_failed(job):
        return HttpResponse("Seule une tâche échouée sans doublon actif peut être relancée.", status=409)
    return redirect('plateforme:jobs')
