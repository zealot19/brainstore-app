from decimal import Decimal

from django import forms

from apps.core.models import Branch, CompanySettings, Currency
from apps.ui.forms import NonNegative, UiForm


class CurrencyForm(UiForm):
    rate = forms.DecimalField(label="Taux de change", max_digits=18, decimal_places=6, required=False,
                              help_text="Valeur d'une unité en devise locale.")
    valid_from = forms.DateField(label="Date d'effet du taux", required=False,
                                 widget=forms.DateInput(attrs={"type": "date"}),
                                 help_text="Vide = aujourd'hui. Les taux précédents restent dans l'historique.")
    ui = {"name": {"span": 4}, "code": {"span": 2, "upper": True}, "rate": {"span": 3, "unit": "XAF", "req": True, "show_if": "is_local="},
          "valid_from": {"span": 3, "show_if": "is_local="}, "is_local": {"span": 3}}

    class Meta:
        model = Currency
        fields = ["name", "code", "rate", "valid_from", "is_local"]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["rate"].required = False
        if not self.instance._state.adding and not self.is_bound:
            self.initial["rate"] = self.instance.rate
        self.fields["code"].max_length = 3

    def clean_code(self):
        return (self.cleaned_data["code"] or "").upper()

    def clean(self):
        d = super().clean()
        if not d.get("is_local") and (d.get("rate") is None):
            self.add_error("rate", "Ce champ est requis")
        return d


class BranchForm(UiForm):
    ui = {"code": {"span": 2, "upper": True}, "name": {"span": 4}, "country_code": {"span": 3}, "city": {"span": 3},
          "phone": {"span": 3}, "email": {"span": 3}, "address": {"span": 6}}

    class Meta:
        model = Branch
        fields = ["code", "name", "country_code", "city", "phone", "email", "address"]
        widgets = {"address": forms.Textarea(attrs={"rows": 3})}


SETTINGS_SECTIONS = [
    ("Paramétrage de l'entreprise", "Imprimé dans les en-têtes et pieds de page de tous les documents.",
     ["name", "short_name", "legal_name", "business_activity", "share_capital", "rccm", "niu", "local_currency_code",
      "slogan", "legal_form", "cnps_number", "vat_number", "logo"]),
    ("Coordonnées", "", ["phone", "fax", "email", "website", "po_box", "postal_code", "address", "city", "country_code"]),
    ("Sécurité des sessions", "Remplace le compte à rebours « Verrouiller l'écran » codé en dur.",
     ["lock_after_minutes", "password_min_length", "password_expiry_days", "max_failed_logins",
      "max_concurrent_sessions"]),
    ("Régionalisation", "", ["default_language", "timezone", "date_format", "phone_calling_code", "phone_national_digits"]),
    ("Serveur de réplication", "Identifie ce site auprès du serveur central. Les échanges se pilotent dans "
                               "Surveillance › Réplication.",
     ["replication_server_name", "replication_url", "replication_site_code", "replication_token"]),
]


class SettingsForm(NonNegative, forms.ModelForm):
    replication_token = forms.CharField(label="Jeton de synchronisation", required=False, widget=forms.PasswordInput,
                                        help_text="Chiffré ; laissé vide = inchangé.")
    local_currency_code = forms.ChoiceField(label="Devise locale")

    class Meta:
        model = CompanySettings
        fields = [f for _t, _d, fs in SETTINGS_SECTIONS for f in fs if f != "replication_token"]
        labels = {"share_capital": "Capital (XAF)", "rccm": "Registre de commerce", "niu": "Numéro de contribuable (NIU)"}

    def __init__(self, *a, company=None, **kw):
        super().__init__(*a, **kw)
        if self.is_bound:
            data = self.data.copy()
            for name in ("phone_calling_code", "phone_national_digits"):
                if name not in data:
                    data[name] = getattr(self.instance, name)
            self.data = data
        codes = list(Currency.objects.filter(company=company).values_list("code", flat=True)) if company else []
        cur = self.instance.local_currency_code
        if cur and cur not in codes:
            codes.insert(0, cur)
        self.fields["local_currency_code"].choices = [(c, c) for c in codes or ["XAF"]]
        self.fields["logo"].required = False
        for name, f in self.fields.items():
            f.error_messages["required"] = "Ce champ est requis"
            w = f.widget
            cls = "in"
            if name in ("address", "legal_name", "business_activity", "replication_url", "website", "email", "name"):
                cls += " wide"
            if isinstance(f, (forms.IntegerField, forms.DecimalField)):
                cls += " num"
            if name == "logo":
                w.attrs.update({"class": "in", "accept": "image/png,image/jpeg", "style": "width:240px;padding-top:9px;text-align:left"})
                continue
            w.attrs["class"] = cls
            w.attrs["aria-label"] = f.label

    def clean(self):
        from apps.tenancy.phones import clean_form_phones
        data = clean_form_phones(self, super().clean())
        code, digits = data.get("phone_calling_code"), data.get("phone_national_digits")
        if code and digits and len(code) - 1 + digits > 15:
            self.add_error("phone_national_digits", "Le numéro international ne peut pas dépasser 15 chiffres")
        return data

    def sections(self):
        return [{"title": t, "foot": d, "rows": [self[f] for f in fs]} for t, d, fs in SETTINGS_SECTIONS]
