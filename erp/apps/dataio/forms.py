from django import forms

from apps.dataio.models import ImportRoutine
from apps.plateforme.models import InstalledModule
from apps.ui.forms import UiForm


class RoutineForm(UiForm):
    module_code = forms.ChoiceField(label="Module")
    fields_map = forms.CharField(label="Correspondance colonne → champ", required=False)
    ui = {"module_code": {"span": 3}, "label": {"span": 3}, "main_table": {"span": 2}, "parent_tables": {"span": 2},
          "child_tables": {"span": 2}, "headers": {"span": 6}, "fields_map": {"span": 6, "kind": "mapping"},
          "defaults": {"span": 6}}

    class Meta:
        model = ImportRoutine
        fields = ["module_code", "label", "main_table", "parent_tables", "child_tables", "headers", "defaults"]
        widgets = {"headers": forms.Textarea(attrs={"rows": 3}), "defaults": forms.Textarea(attrs={"rows": 2})}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["module_code"].choices = [(m.code, m.display_name) for m in InstalledModule.objects.filter(
            company=self.company).exclude(status=InstalledModule.UNINSTALLED)]
        self.order_fields(["module_code", "label", "main_table", "parent_tables", "child_tables", "headers",
                           "fields_map", "defaults"])
        if self.is_bound:
            self.lines = list(zip(self.data.getlist("map_col"), self.data.getlist("map_field"),
                                  self.data.getlist("map_tr") or [""] * len(self.data.getlist("map_col"))))
        elif not self.instance._state.adding:
            self.lines = [(f.source_column, f.target_field, f.transform) for f in self.instance.fields.all()]
        else:
            self.lines = []
