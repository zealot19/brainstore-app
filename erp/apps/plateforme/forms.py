from django import forms

from apps.plateforme.models import BACKUP_FREQ, Backup, InstalledModule
from apps.ui.forms import NonNegative, UiForm


class BackupForm(UiForm):
    module_code = forms.ChoiceField(label="Module")
    ui = {"module_code": {"span": 3}, "kind": {"span": 3, "kind": "seg"}}

    class Meta:
        model = Backup
        fields = ["module_code", "kind"]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["module_code"].choices = [(m.code, m.display_name) for m in InstalledModule.objects.filter(
            company=self.company).exclude(status=InstalledModule.UNINSTALLED)]


class ModuleConfigForm(NonNegative, forms.ModelForm):
    class Meta:
        model = InstalledModule
        fields = ["backup_data_every", "backup_files_every", "quota_max_mb", "quota_alert_mb"]

    def __init__(self, *a, **kw):
        kw.pop("request", None)
        super().__init__(*a, **kw)
        for f in self.fields.values():
            f.error_messages["required"] = "Ce champ est requis"
        self.ui = {"backup_data_every": {"span": 6}, "backup_files_every": {"span": 6},
                   "quota_max_mb": {"span": 3, "unit": "Mo"}, "quota_alert_mb": {"span": 3, "unit": "Mo"}}

    def clean(self):
        d = super().clean()
        q, a = d.get("quota_max_mb"), d.get("quota_alert_mb")
        if q and a and a >= q:
            from apps.core.errors import msg
            self.add_error("quota_alert_mb", msg("QUOTA_ALERT_ORDER"))
        return d
