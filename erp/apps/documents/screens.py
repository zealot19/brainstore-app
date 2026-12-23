"""Configuration › Modèles de documents (+ Éditer le fichier, Aperçu)."""
import json

from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.urls import path, reverse

from apps.core.errors import BusinessError
from apps.core.module_names import MODULE_LABELS, module_label
from apps.documents import services as tpl_svc
from apps.documents.forms import TemplateForm
from apps.documents.models import DocumentTemplate
from apps.plateforme.models import InstalledModule
from apps.ui.crud import Action, Col, CrudScreen, done, is_fetch


class TemplateScreen(CrudScreen):
    id, menu, title, base, function = "conf-modeles", "conf", "Modèles de documents", "configuration/modeles", "modeles"
    model, form_class = DocumentTemplate, TemplateForm
    status_field = None
    filter_field = "module_code"
    filter_values = list(MODULE_LABELS.items())
    search_fields = ["label", "doc_type", "module_code", "source"]
    steps = [("Document", ["branch", "module_code", "doc_type", "label", "copied_from"]),
             ("Mise en page", ["header_template", "footer_template", "params", "width_px", "height_px"]),
             ("Accès", ["users", "is_active"])]
    columns = [Col("doc_type", "Type", "code", sort="doc_type"), Col("module_code", "Module", sort="module_code", value=lambda o: module_label(o.module_code)),
               Col("label", "Libellé", "wrap", sort="label"),
               Col("dim", "Dimensions (px)", value=lambda o: f"{o.width_px} × {o.height_px}"),
               Col("branch", "Agence", value=lambda o: o.branch.name if o.branch else "Toutes")]
    row_actions = [
        Action("edit_file", "Éditer le fichier", "code", "sheet", lambda s, o: reverse("conf-modeles-source", args=[o.pk]),
               priv=".edit_file"),
        Action("preview", "Aperçu", "eye", "sheet", lambda s, o: reverse("conf-modeles-preview", args=[o.pk])),
    ]

    def get_queryset(self, request):
        self._names = dict(InstalledModule.objects.filter(company=request.company).values_list("code", "name"))
        return DocumentTemplate.objects.filter(company=request.company).select_related("branch") \
            .order_by("module_code", "doc_type", "label")

    def list_context(self, request):
        ctx = super().list_context(request)
        for r in ctx["rows"]:
            for c in r["cells"]:
                if c["col"].key == "module_code":
                    c["v"] = self._names.get(r["obj"].module_code, r["obj"].module_code)
        return ctx

    def label(self, o):
        return o.label

    def can_delete(self, o):
        return tpl_svc.deletable(o)

    def initial(self, request, source=None):
        if source is not None:
            d = self.duplicate_initial(request, source)
            d["copied_from"] = source.pk
            d["label"] = f"{source.label} (copie)"
            return d
        h = DocumentTemplate.objects.filter(company=request.company, doc_type="ENTETE").first()
        f = DocumentTemplate.objects.filter(company=request.company, doc_type="PIED").first()
        return {"width_px": 750, "height_px": 1060, "module_code": "ADMIN", "header_template": getattr(h, "pk", None),
                "footer_template": getattr(f, "pk", None), "params": "orientation=portrait;marges=10"}

    def perform_save(self, request, form, is_new):
        t = form.save(commit=False)
        if is_new:
            t.company = request.company
        tpl_svc.save_template(t, is_new, request.user)
        form.save_m2m()
        return t

    def form_context(self, request, form, obj):
        ctx = super().form_context(request, form, obj)
        ctx["type_map"] = json.dumps(form.type_map)
        return ctx

    form_template = "documents/form.html"

    def extra_urls(self):
        return [path(f"{self.base}/<uuid:pk>/fichier/", login_required(self.source_view), name=f"{self.id}-source"),
                path(f"{self.base}/<uuid:pk>/apercu/", login_required(self.preview_view), name=f"{self.id}-preview"),
                path(f"{self.base}/<uuid:pk>/rendu/", login_required(self.render_view), name=f"{self.id}-render")]

    def source_view(self, request, pk):
        self.need(request, ".edit_file")
        t = self.get_object(request, pk)
        if request.method == "POST":
            if request.POST.get("restore_version"):
                try:
                    tpl_svc.restore_version(t, int(request.POST["restore_version"]), request.user)
                except (BusinessError, ValueError) as e:
                    return JsonResponse({"error": getattr(e, "message", str(e))}, status=400)
                return done(request, self.url("list", flash=t.pk), "Version restaurée", "undo")
            try:
                tpl_svc.save_source(t, request.POST.get("source", ""), request.user,
                                    activate=request.POST.get("activate") == "1")
            except BusinessError as e:
                return JsonResponse({"error": e.message}, status=400)
            return done(request, self.url("list", flash=t.pk), f"Modèle enregistré · version {t.current_version}", "code")
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        from apps.documents.layouts import layout_for_type,dimensions,Layout
        from apps.documents.layout_context import property_groups
        spec=layout_for_type(t.doc_type)
        paper=dimensions(t,spec or Layout('legacy',t.label,t.module_code))
        return render(request, "documents/editor.html", {"t": t, "vars": tpl_svc.VARIABLES,
            "property_groups":property_groups(spec.key) if spec else [], "layout_spec":spec,
            "preview_width":paper[0],"preview_height":paper[1] or 297,
            "versions": t.versions.select_related("user")[:10]})

    def render_view(self, request, pk):
        """Rendu d'aperçu (POST source -> HTML) pour l'éditeur en direct."""
        self.need(request, ".read")
        t = self.get_object(request, pk)
        src = request.POST.get("source") if request.method == "POST" else None
        return HttpResponse(self.document_preview(request,t,src),content_type='text/html; charset=utf-8')

    def preview_view(self, request, pk):
        self.need(request, ".read")
        t = self.get_object(request, pk)
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        from apps.documents.layouts import preview_fragment
        html=self.document_preview(request,t)
        return render(request, "documents/preview.html", {"t": t, "html":preview_fragment(html,t.label)})

    def document_preview(self,request,t,source=None):
        from apps.documents.layouts import layout_for_type,render_layout,page_html,Layout
        spec=layout_for_type(t.doc_type)
        if spec:return render_layout(request,spec.key,{},'',template=t,source=source,sample=True)
        body=tpl_svc.preview(t,request.user,getattr(request,'branch',None),source=source)
        return page_html(body,t,Layout('legacy',t.label,t.module_code))


SCREENS = [TemplateScreen()]
