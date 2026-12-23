"""Sécurité › Sauvegardes."""
from pathlib import Path

from django.contrib.auth.decorators import login_required
from django.http import FileResponse, Http404
from django.shortcuts import render
from django.urls import path, reverse

from apps.core.errors import BusinessError, msg
from apps.core.module_names import module_label
from apps.plateforme.forms import BackupForm
from apps.plateforme.models import Backup, InstalledModule
from apps.plateforme.services import backups, jobs
from apps.ui.crud import Action, Col, CrudScreen, done, fail, is_fetch

ORIGIN = dict(Backup.ORIGINS)




class BackupScreen(CrudScreen):
    id, menu, title, base, function = "sec-sauvegardes", "secu", "Sauvegardes", "securite/sauvegardes", "sauvegardes"
    model, form_class = Backup, BackupForm
    new_label, new_title = "Nouvelle sauvegarde", "Nouvelle sauvegarde"
    can_edit, can_duplicate = False, False
    status_styles = {"DONE": "solid", "RUNNING": "dash", "FAILED": "out", "RESTORED": "mute"}
    filter_values = [("DONE", "Terminée"), ("RUNNING", "En cours"), ("FAILED", "Échouée")]
    search_fields = ["module_code", "module_version", "file_name", "error"]
    columns = [Col("started_at", "Date", "datetime", sort="started_at"),
               Col("module_code", "Module", value=lambda o: o.module_name, sort="module_code"),
               Col("kind", "Type", "chip"), Col("module_version", "Version", "code"),
               Col("size", "Taille", "num", value=lambda o: (f"{o.size_mb:.1f} Mo".replace(".", ",") if o.size_bytes else "—"),
                   sort="size_bytes"),
               Col("origin", "Origine"),
               Col("status", "Statut", "status", value=lambda o: "Restaurée" if o.status_ui == "RESTORED" else o.get_status_display())]
    toolbar = [Action("jobs", "Tâches en arrière-plan", "hdd", "link", lambda s, o: reverse("plateforme:jobs"), priv=".read"),
               Action("imp", "Importer", "up", "sheet", lambda s, o: reverse("sec-sauvegardes-import"), priv=".import")]
    row_actions = [
        Action("dl", "Télécharger", "down", "download", lambda s, o: reverse("sec-sauvegardes-download", args=[o.pk]),
               priv=".download", disabled=lambda o: "" if o.status == Backup.DONE else "non terminée"),
        Action("restore", "Restaurer", "undo", "post", lambda s, o: reverse("sec-sauvegardes-restore", args=[o.pk]),
               priv=".restore", confirm="Restaurer ?",
               text="Les données actuelles seront remplacées par celles de cette sauvegarde. Une sauvegarde de sécurité est "
                    "créée avant. Le module sera indisponible pendant l'opération. Saisissez le nom du module pour confirmer.",
               ask="Nom du module", ok="Restaurer", disabled=lambda o: "" if o.status == Backup.DONE else "non terminée"),
    ]

    def get_queryset(self, request):
        names = {m.code: m.display_name for m in InstalledModule.objects.filter(company=request.company)}
        qs = Backup.objects.filter(company=request.company).order_by("-started_at")
        self._names = names
        return qs

    def list_context(self, request):
        ctx = super().list_context(request)
        ctx["list_notice"] = self.pending_notice(request)
        for r in ctx["rows"]:
            o = r["obj"]
            for c in r["cells"]:
                if c["col"].key == "module_code":
                    c["v"] = self._names.get(o.module_code, o.module_code)
                if c["col"].key == "status":
                    c["style"] = self.status_styles.get(o.status_ui, "out")
        return ctx

    def pending_notice(self, request):
        """Requested backups only appear here once a worker starts them: say they are waiting (QA DEF-20)."""
        from datetime import timedelta
        from django.utils import timezone
        from apps.plateforme.models import BackgroundJob
        waiting = BackgroundJob.objects.filter(company=request.company, task_kind="BACKUP",
                                               status__in=[BackgroundJob.QUEUED, BackgroundJob.RUNNING])
        n = waiting.count()
        if not n:
            return ""
        text = f"{n} sauvegarde(s) demandée(s) en attente d'exécution : suivez-les dans Tâches en arrière-plan."
        stale = waiting.filter(status=BackgroundJob.QUEUED, attempts=0,
                               created_at__lte=timezone.now() - timedelta(minutes=5)).exists()
        if stale:
            text += (" Aucune n'a démarré depuis plus de 5 minutes : le service de tâches n'est probablement pas"
                     " lancé. Prévenez l'exploitant.")
        return text

    def label(self, o):
        return f"{self._names.get(o.module_code, o.module_code) if hasattr(self, '_names') else o.module_code} · " \
               f"{o.get_kind_display()}"

    def status_label(self, o):
        return "Restaurée" if o.status_ui == "RESTORED" else o.get_status_display()

    def can_delete(self, o):
        return backups.deletable(o)

    def perform_delete(self, request, o):
        backups.delete_backup(o)

    def initial(self, request, source=None):
        return {"kind": Backup.DATA, "module_code": "ADMIN"}

    def perform_save(self, request, form, is_new):
        return jobs.enqueue_backup(request.company, form.cleaned_data["module_code"], form.cleaned_data["kind"],
                                   user=request.user)

    def saved_toast(self, o, is_new):
        return "Sauvegarde en attente · consulter les tâches en arrière-plan"

    def detail_view(self, request, pk):
        self.get_queryset(request)
        return super().detail_view(request, pk)

    def detail_extra(self, request, o):
        from django.template.loader import render_to_string
        return render_to_string("plateforme/_backup_extra.html", {"b": o})

    def extra_urls(self):
        return [path(f"{self.base}/importer/", login_required(self.import_view), name=f"{self.id}-import"),
                path(f"{self.base}/<uuid:pk>/telecharger/", login_required(self.download_view), name=f"{self.id}-download"),
                path(f"{self.base}/<uuid:pk>/restaurer/", login_required(self.restore_view), name=f"{self.id}-restore")]

    def import_view(self, request):
        self.need(request, ".import")
        err = ""
        if request.method == "POST":
            f = request.FILES.get("file")
            if not f:
                err = "Choisissez un fichier"
            else:
                try:
                    b = backups.import_backup(request.company, f, request.user)
                except BusinessError as e:
                    err = e.message
                else:
                    return done(request, self.url("list", flash=b.pk), "Sauvegarde importée", "up")
        elif not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        return render(request, "plateforme/backup_import.html", {"err": err}, status=422 if err else 200)

    def download_view(self, request, pk):
        self.need(request, ".download")
        b = self.get_object(request, pk)
        if b.status != Backup.DONE or not b.file_path:
            return fail(request, msg("BACKUP_NOT_DONE"), self.url("list"))
        path = backups.artifact_path(b)
        if not path.is_file():
            return fail(request, msg("BACKUP_NOT_DONE"), self.url("list"))
        from apps.audit.services import emit
        emit("ADMIN", "sauvegardes", "download", obj=b, label=f"Sauvegarde téléchargée · {b.file_name}")
        return FileResponse(path.open("rb"), as_attachment=True, filename=b.file_name)

    def restore_view(self, request, pk):
        if request.method != "POST":
            raise Http404
        self.need(request, ".restore")
        b = self.get_object(request, pk)
        try:
            n = backups.restore(b, request.POST.get("note", ""), request.user)
        except BusinessError as e:
            return fail(request, e.message, self.url("list"))
        from apps.plateforme.services.dashboard import invalidate
        invalidate(request.company)
        return done(request, self.url("list", flash=b.pk), f"Restauration terminée · {n} élément(s)", "undo")


Backup.module_name = property(lambda o: module_label(o.module_code))
SCREENS = [BackupScreen()]
