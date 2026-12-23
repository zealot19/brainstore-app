from django import forms

from apps.iam.models import User
from apps.messagerie.models import MailAccount, MailServer
from apps.ui.forms import UiForm


class ServerForm(UiForm):
    out_secure = forms.TypedChoiceField(label="Connexion sécurisée", choices=[("1", "Activée"), ("0", "Désactivée")],
                                        coerce=lambda v: v == "1")
    ui = {"name": {"span": 6}, "in_protocol": {"span": 2, "kind": "seg"}, "in_host": {"span": 2}, "in_port": {"span": 2},
          "in_certificate": {"span": 6}, "out_kind": {"span": 2}, "out_host": {"span": 2, "show_if": "out_kind=SMTP"},
          "out_port": {"span": 2, "show_if": "out_kind=SMTP"}, "out_secure": {"span": 6, "kind": "seg"}}

    class Meta:
        model = MailServer
        fields = ["name", "in_protocol", "in_host", "in_port", "in_certificate", "out_kind", "out_host", "out_port",
                  "out_secure"]
        help_texts = {"in_port": "IMAP 993 / 143 · POP 995 / 110", "out_port": "465 (SSL) · 587 (STARTTLS) · 25"}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        if not self.is_bound:
            self.initial["out_secure"] = "1" if (self.instance.out_secure if not self.instance._state.adding else True) else "0"

    def clean(self):
        d = super().clean()
        if d.get("out_kind") == "SMTP":
            for f in ("out_host", "out_port"):
                if not d.get(f):
                    self.add_error(f, "Ce champ est requis")
        return d


class AccountForm(UiForm):
    password = forms.CharField(label="Mot de passe", required=False, widget=forms.PasswordInput,
                               help_text="Chiffré ; laissé vide = inchangé.")
    ui = {"user": {"span": 3, "empty": "Aucun (compte système)"}, "server": {"span": 3}, "email": {"span": 6},
          "login": {"span": 3}, "password": {"span": 3}, "is_system": {"span": 6}}

    class Meta:
        model = MailAccount
        fields = ["user", "server", "email", "login", "is_system"]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["user"].queryset = User.objects.filter(company=self.company)
        self.fields["user"].label_from_instance = lambda u: f"{u.full_name} · {u.username}"
        self.fields["server"].queryset = MailServer.objects.filter(company=self.company)
        self.fields["server"].empty_label = None
        self.fields["login"].help_text = "Par défaut : l'e-mail."
        self.order_fields(["user", "server", "email", "login", "password", "is_system"])
