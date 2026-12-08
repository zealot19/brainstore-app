"""Surveillance › Déclencheurs."""
from apps.audit.forms import TriggerForm
from apps.audit.models import AuditTrigger
from apps.audit.services import emit
from apps.audit.templatetags.audit import screen_label, verbs_label
from apps.core.errors import BusinessError
from apps.plateforme.models import InstalledModule
from apps.ui.crud import Col, CrudScreen, Transition


def _set(status):
    def run(o, note, request):
        o.status = status
        o.save(update_fields=["status"])
        emit("ADMIN", "declencheurs", "edit", obj=o, label=f"Déclencheur {o.label} : {o.get_status_display().lower()}")
    return run


class TriggerScreen(CrudScreen):
    id, menu, title, base, function = "surv-declencheurs", "surv", "Déclencheurs", "surveillance/declencheurs", "declencheurs"
    model, form_class = AuditTrigger, TriggerForm
    status_styles = {"ACTIVE": "solid", "INACTIVE": "mute"}
    search_fields = ["module_code", "action", "label"]
    columns = [Col("module_code", "Module", sort="module_code"),
               Col("action", "Action", sort="action", value=lambda o: screen_label(o.action, o.module_code)),
               Col("functions", "Fonctions", "wrap", value=lambda o: verbs_label(o.functions)),
               Col("label", "Libellé", "wrap", sort="label"), Col("replication", "Réplication", "chip"),
               Col("status", "Statut", "status")]
    transitions = [Transition("off", "Désactiver", "x", ["ACTIVE"], _set("INACTIVE"), ".edit"),
                   Transition("on", "Activer", "check", ["INACTIVE"], _set("ACTIVE"), ".edit")]

    def get_queryset(self, request):
        self._names = dict(InstalledModule.objects.filter(company=request.company).values_list("code", "name"))
        return AuditTrigger.objects.filter(company=request.company).order_by("module_code", "action")

    def list_context(self, request):
        ctx = super().list_context(request)
        for r in ctx["rows"]:
            for c in r["cells"]:
                if c["col"].key == "module_code":
                    c["v"] = self._names.get(r["obj"].module_code, r["obj"].module_code)
        return ctx

    def label(self, o):
        return o.label

    def initial(self, request, source=None):
        if source is not None:
            d = super().initial(request, source)
            d["action"] = ""
            return d
        return {"functions": ["create", "edit", "delete"], "replication": "NONE", "status": "ACTIVE",
                "module_code": "ADMIN", "message_template": "{utilisateur} a exécuté {fonction} sur {action} #{id}"}

    def perform_save(self, request, form, is_new):
        t = form.save(commit=False)
        if is_new:
            t.company = request.company
        if AuditTrigger.objects.filter(company=t.company, module_code=t.module_code, action=t.action).exclude(pk=t.pk).exists():
            raise BusinessError("TRIGGER_EXISTS", field="action")
        t.functions = form.cleaned_data["functions"]
        t.save()
        emit("ADMIN", "declencheurs", "create" if is_new else "edit", obj=t, label=f"Déclencheur {t.label}")
        return t


SCREENS = [TriggerScreen()]
