from django import forms

from apps.audit.models import FUNCTIONS, AuditTrigger
from apps.plateforme.models import InstalledModule
from apps.ui.forms import UiForm


class TriggerForm(UiForm):
    module_code = forms.ChoiceField(label="Module")
    functions = forms.MultipleChoiceField(label="Fonctions tracées", choices=[(c, c) for c, _l in FUNCTIONS])
    ui = {"module_code": {"span": 3}, "action": {"span": 3, "help": "ex. salaires, payments, colis"},
          "functions": {"span": 6}, "label": {"span": 4}, "status": {"span": 2, "kind": "seg"},
          "replication": {"span": 6, "kind": "seg"},
          "message_template": {"span": 6, "help": "Variables : {utilisateur} {fonction} {action} {id} {date}"}}

    class Meta:
        model = AuditTrigger
        fields = ["module_code", "action", "functions", "label", "status", "replication", "message_template"]
        widgets = {"message_template": forms.Textarea(attrs={"rows": 2})}
        labels = {"message_template": "Modèle du message"}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["module_code"].choices = [(m.code, m.display_name) for m in InstalledModule.objects.filter(
            company=self.company).exclude(status=InstalledModule.UNINSTALLED)]
        self.fields["functions"].error_messages["required"] = "Cochez au moins une fonction"

    def clean_action(self):
        return (self.cleaned_data["action"] or "").strip().lower()
