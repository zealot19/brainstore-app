"""Sécurité › Import / Export."""
from django.contrib.auth.decorators import login_required
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, render
from django.urls import path, reverse

from apps.core.errors import BusinessError
from apps.dataio import services as io
from apps.dataio import targets
from apps.dataio.forms import RoutineForm
from apps.dataio.models import ImportJob, ImportRoutine
from apps.plateforme.models import InstalledModule
from apps.ui.crud import Action, Col, CrudScreen, done, fail, is_fetch


class RoutineScreen(CrudScreen):
    id, menu, title, base, function = "sec-import-export", "secu", "Import / Export", "securite/import-export", "routines"
    model, form_class = ImportRoutine, RoutineForm
    status_field = None
    filter_field = "module_code"
    filter_values = [("ADMIN", "Administration"), ("HRPAYROLL", "G-HR"), ("BOOKING", "G-Booking"),
                     ("BUSINESS", "G-Business"), ("ACCOUNTING", "G-Accounting")]
    search_fields = ["label", "main_table", "headers"]
    steps = [("Routine", ["module_code", "label", "main_table", "parent_tables", "child_tables"]),
             ("Correspondance", ["headers", "fields_map", "defaults"])]
    columns = [Col("module_code", "Module", sort="module_code"), Col("label", "Libellé", sort="label"),
               Col("main_table", "Table principale", sort="main_table", value=lambda o: targets.table_label(o.main_table)),
               Col("n_cols", "Colonnes", "num", value=lambda o: len(o.header_list)),
               Col("last_run_at", "Dernière exécution", "date", sort="last_run_at")]
    row_actions = [
        Action("imp", "Importer un fichier", "up", "sheet", lambda s, o: reverse("sec-import-export-import", args=[o.pk]),
               priv=".import"),
        Action("exp", "Exporter", "down", "download", lambda s, o: reverse("sec-import-export-export", args=[o.pk]),
               priv=".export_data", disabled=lambda o: "" if targets.get(o.main_table) else "table non installée"),
        Action("tpl", "Télécharger le modèle CSV", "doc", "download",
               lambda s, o: reverse("sec-import-export-template", args=[o.pk])),
    ]

    def get_queryset(self, request):
        self._names = dict(InstalledModule.objects.filter(company=request.company).values_list("code", "name"))
        return ImportRoutine.objects.filter(company=request.company).order_by("module_code", "label")

    def list_context(self, request):
        ctx = super().list_context(request)
        for r in ctx["rows"]:
            for c in r["cells"]:
                if c["col"].key == "module_code":
                    c["v"] = self._names.get(r["obj"].module_code, r["obj"].module_code)
        return ctx

    def label(self, o):
        return o.label

    def perform_save(self, request, form, is_new):
        r = form.save(commit=False)
        if is_new:
            r.company = request.company
        lines = [(c.strip(), f.strip(), t.strip()) for c, f, t in form.lines if c.strip() or f.strip()]
        return io.save_routine(r, lines, is_new)

    def form_context(self, request, form, obj):
        ctx = super().form_context(request, form, obj)
        ctx["lines"] = form.lines
        return ctx

    form_template = "dataio/form.html"

    def detail_extra(self, request, o):
        from django.template.loader import render_to_string
        return render_to_string("dataio/_routine_extra.html", {"r": o, "fields": o.fields.all(),
                                                               "jobs": o.jobs.all()[:5], "target": targets.get(o.main_table)})

    def extra_urls(self):
        v = login_required
        return [path(f"{self.base}/<uuid:pk>/importer/", v(self.import_view), name=f"{self.id}-import"),
                path(f"{self.base}/import/<uuid:job>/", v(self.job_view), name=f"{self.id}-job"),
                path(f"{self.base}/import/<uuid:job>/rapport.csv", v(self.report_view), name=f"{self.id}-report"),
                path(f"{self.base}/<uuid:pk>/export.csv", v(self.export_view), name=f"{self.id}-export"),
                path(f"{self.base}/<uuid:pk>/modele.csv", v(self.template_view), name=f"{self.id}-template")]

    def _job(self, request, job):
        return get_object_or_404(ImportJob, pk=job, routine__company=request.company)

    def import_view(self, request, pk):
        self.need(request, ".import")
        r = self.get_object(request, pk)
        if request.method == "POST":
            f = request.FILES.get("file")
            if not f:
                return render(request, "dataio/import.html", {"r": r, "step": 1, "err": "Choisissez un fichier"}, status=422)
            job = io.upload(r, f, request.user)
            return render(request, "dataio/import.html", {"r": r, "step": 2, "job": job, "target": targets.get(r.main_table),
                                                          "modes": ImportJob.MODES})
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        return render(request, "dataio/import.html", {"r": r, "step": 1, "heads": r.header_list})

    def job_view(self, request, job):
        self.need(request, ".import")
        j = self._job(request, job)
        if request.method == "POST":
            if request.POST.get("cancel"):
                io.cancel(j)
                return done(request, self.url("list"), "Import annulé", "x")
            try:
                io.run(j, request.POST.get("mode", ImportJob.VALID_ONLY), request.user, getattr(request, "branch", None))
            except BusinessError as e:
                return render(request, "dataio/import.html", {"r": j.routine, "step": 2, "job": j, "err": e.message,
                                                              "target": targets.get(j.routine.main_table),
                                                              "modes": ImportJob.MODES}, status=422)
        return render(request, "dataio/import.html", {"r": j.routine, "step": 3, "job": j})

    def report_view(self, request, job):
        self.need(request, ".import")
        j = self._job(request, job)
        resp = HttpResponse("﻿" + j.report, content_type="text/csv; charset=utf-8")
        resp["Content-Disposition"] = f'attachment; filename="rapport-import-{j.created_at:%Y%m%d-%H%M}.csv"'
        return resp

    def export_view(self, request, pk):
        self.need(request, ".export_data")
        r = self.get_object(request, pk)
        try:
            data, n = io.export(r, request.user)
        except BusinessError as e:
            return fail(request, e.message, self.url("list"))
        resp = HttpResponse("﻿" + data, content_type="text/csv; charset=utf-8")
        resp["Content-Disposition"] = f'attachment; filename="{r.main_table}.csv"'
        return resp

    def template_view(self, request, pk):
        self.need(request, ".read")
        r = self.get_object(request, pk)
        resp = HttpResponse("﻿" + io.template_csv(r), content_type="text/csv; charset=utf-8")
        resp["Content-Disposition"] = f'attachment; filename="modele-{r.main_table}.csv"'
        return resp


SCREENS = [RoutineScreen()]
