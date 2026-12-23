from django import forms

from apps.core.models import Branch
from apps.documents.models import DocumentTemplate
from apps.documents.services import doc_types_for
from apps.iam.models import User
from apps.plateforme import manifests
from apps.plateforme.models import InstalledModule
from apps.ui.forms import UiForm


class TemplateForm(UiForm):
    module_code = forms.ChoiceField(label="Module")
    doc_type = forms.ChoiceField(label="Type de document")
    ui = {"branch": {"span": 3, "empty": "Toutes les agences"}, "module_code": {"span": 3}, "doc_type": {"span": 3},
          "label": {"span": 3}, "copied_from": {"span": 6, "empty": "Aucun modèle (vierge)"},
          "header_template": {"span": 3, "empty": "Aucun"}, "footer_template": {"span": 3, "empty": "Aucun"},
          "params": {"span": 6, "help": "orientation, marges, police, copies…"},
          "width_px": {"span": 3, "unit": "px"}, "height_px": {"span": 3, "unit": "px"}, "users": {"span": 6}}

    class Meta:
        model = DocumentTemplate
        fields = ["branch", "module_code", "doc_type", "label", "copied_from", "header_template", "footer_template",
                  "params", "width_px", "height_px", "users", "is_active"]
        widgets = {"params": forms.Textarea(attrs={"rows": 2})}
        labels = {"params": "Paramètres (clé=valeur;…)", "width_px": "Largeur", "height_px": "Longueur", "is_active": "Actif"}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        c = self.company
        mods = InstalledModule.objects.filter(company=c).exclude(status=InstalledModule.UNINSTALLED)
        self.fields["module_code"].choices = [(m.code, m.display_name) for m in mods]
        cur = self.data.get("module_code") or self.initial.get("module_code") or self.instance.module_code or "ADMIN"
        self.fields["doc_type"].choices = [(t, t) for t in doc_types_for(cur)]
        # Tous les types, regroupés : le JS restreint selon le module choisi
        self.type_map = {m.code: doc_types_for(m.code) for m in mods}
        tpls = DocumentTemplate.objects.filter(company=c)
        self.fields["branch"].queryset = Branch.objects.filter(company=c)
        self.fields["copied_from"].queryset = tpls
        self.fields["header_template"].queryset = tpls.filter(doc_type="ENTETE")
        self.fields["footer_template"].queryset = tpls.filter(doc_type="PIED")
        self.fields["users"].queryset = User.objects.filter(company=c)
        self.fields["users"].label_from_instance = lambda u: f"{u.full_name} · {u.username}"
        self.fields["users"].required = False
        if not self.instance._state.adding:
            self.fields["copied_from"].disabled = True

    def clean(self):
        d = super().clean()
        if d.get("module_code") and d.get("doc_type") and d["doc_type"] not in doc_types_for(d["module_code"]):
            self.add_error("doc_type", "Type inconnu pour ce module")
        return d
