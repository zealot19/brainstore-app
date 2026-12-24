"""Formulaires G-Accounting : paramétrage, exercices, plan comptable, journaux, modèles, transactions."""
from django import forms

from apps.accounting import models as M
from apps.accounting import services as S
from apps.core.models import Branch
from apps.ui.forms import NonNegative, UiForm

D = lambda: forms.DateInput(attrs={"type": "date"})  # noqa: E731
TA = lambda n=2: forms.Textarea(attrs={"rows": n})  # noqa: E731


class AccForm(UiForm):
    """Listes déroulantes restreintes à la société (agences, journaux, utilisateurs actifs)."""

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        c = self.company
        for name, f in self.fields.items():
            if isinstance(f, forms.ModelChoiceField) and c is not None:
                model = f.queryset.model
                if model is Branch:
                    f.queryset = Branch.objects.filter(company=c)
                    f.empty_label = "Toutes les agences"
                elif model.__name__ == "User":
                    f.queryset = model.objects.filter(company=c, status="ACTIVE").order_by("username")
                    f.label_from_instance = lambda u: u.username
                elif hasattr(model, "company"):
                    f.queryset = model.objects.filter(company=c)


# ─── Paramétrage ────────────────────────────────────────────────────────────
SETTINGS_SECTIONS = [
    ("Exercice courant", "L'exercice courant détermine la période par défaut des saisies et des états.",
     ["current_year", "currency"]),
    ("Numérotation", "%n = numéro séquentiel complété à la taille, %Y = année sur 4 chiffres, %y %m %d %H %M %S = date "
                     "et heure. Exemple : 00377/2026. Le dernier numéro porte sur l'exercice courant.",
     ["entry_number_format", "entry_number_size", "entry_last_number", "batch_number_format", "batch_number_size"]),
    ("Règles de saisie", "L'équilibre débit = crédit est garanti par la base de données : il ne peut pas être désactivé.",
     ["post_final_only", "require_balance", "allow_out_of_year", "auto_validate_imports",
      "require_attachment"]),
    ("Clôture", "Comptes et journaux utilisés par la clôture de l'exercice et les à-nouveaux.",
     ["account_profit", "account_loss", "account_retained_credit", "account_retained_debit", "opening_journal",
      "closing_journal"]),
    ("Alertes", "", ["cash_alert_threshold"]),
]


class AccSettingsForm(NonNegative, forms.ModelForm):
    entry_last_number = forms.IntegerField(label="Dernier n° opération", min_value=0, required=False)

    class Meta:
        model = M.AccountingSettings
        fields = [f for _t, _d, fs in SETTINGS_SECTIONS for f in fs if f != "entry_last_number"]

    def __init__(self, *a, company=None, **kw):
        super().__init__(*a, **kw)
        self.company = company
        self.fields["current_year"].queryset = M.FiscalYear.objects.filter(company=company, status=M.FiscalYear.OPEN)
        self.fields["current_year"].required = True
        for k in ("opening_journal", "closing_journal"):
            self.fields[k].queryset = M.Journal.objects.filter(company=company)
            self.fields[k].required = True
        self.fields["opening_journal"].queryset = M.Journal.objects.filter(company=company, kind=M.Journal.OPENING)
        self.fields["closing_journal"].queryset = M.Journal.objects.filter(company=company, kind=M.Journal.CLOSING)
        self.fields["require_balance"].disabled = True
        y = self.instance.current_year
        if y and not self.is_bound:
            self.initial["entry_last_number"] = S.last_entry_number(company, y)
        for name, f in self.fields.items():
            f.error_messages["required"] = "Ce champ est requis"
            if isinstance(f.widget, forms.CheckboxInput):
                f.widget.attrs["class"] = "sw"
                continue
            cls = "in" + (" num" if isinstance(f, (forms.IntegerField, forms.DecimalField)) else "")
            f.widget.attrs.update({"class": cls, "aria-label": f.label})

    def sections(self):
        return [{"title": t, "foot": d, "rows": [self[f] for f in fs]} for t, d, fs in SETTINGS_SECTIONS]

    def clean(self):
        d = super().clean()
        if d.get("entry_number_format") and "%n" not in d["entry_number_format"]:
            self.add_error("entry_number_format", "Le format doit contenir %n")
        for k in ("account_profit", "account_loss", "account_retained_credit", "account_retained_debit"):
            n = (d.get(k) or "").strip()
            if n and not M.Account.objects.filter(company=self.company, number=n).exists():
                self.add_error(k, "Compte inexistant au plan comptable")
        return d


# ─── Exercices ──────────────────────────────────────────────────────────────
class FiscalYearForm(AccForm):
    ui = {"year": {"span": 2}, "start_date": {"span": 2}, "end_date": {"span": 2}, "tax_regime": {"span": 6, "kind": "seg"}}

    class Meta:
        model = M.FiscalYear
        fields = ["year", "start_date", "end_date", "tax_regime"]
        widgets = {"start_date": D(), "end_date": D()}


# ─── Plan comptable ─────────────────────────────────────────────────────────
class AccountForm(AccForm):
    series = forms.BooleanField(label="Créer une série de sous-comptes", required=False)
    series_count = forms.IntegerField(label="Nombre à créer", min_value=1, max_value=500, required=False)
    series_start = forms.IntegerField(label="Numéro de début", min_value=0, required=False, initial=1)
    ui = {"number": {"span": 2, "help": "Chiffres uniquement ; le compte parent doit exister.", "placeholder": "ex. 4011"},
          "label": {"span": 4}, "branch": {"span": 3}, "opening_balance": {"span": 3, "unit": "XAF",
                                                                           "help": "Reprise de soldes uniquement (premier exercice)."},
          "series": {"span": 2}, "series_count": {"span": 2, "show_if": "series=on", "req_if": True},
          "series_start": {"span": 2, "show_if": "series=on", "help": "Ex. 4011 + 001 → 4011001, 4011002…"},
          "description": {"span": 6}}

    class Meta:
        model = M.Account
        fields = ["number", "label", "branch", "opening_balance", "description"]
        widgets = {"description": TA()}

    def clean(self):
        d = super().clean()
        if d.get("series") and not d.get("series_count"):
            self.add_error("series_count", "Indiquez le nombre de sous-comptes à créer")
        return d


class MappingForm(AccForm):
    ui = {"account": {"span": 3, "help": "Préfixe ou compte final du plan comptable (le premier sous-compte ouvert est utilisé).",
                      "placeholder": "ex. 7061"}}

    class Meta:
        model = M.ImportSource
        fields = ["account"]

    def clean_account(self):
        acc = (self.cleaned_data.get("account") or "").strip()
        if not S.resolve_account(self.company, acc):
            raise forms.ValidationError("Aucun compte imputable ouvert ne correspond dans le plan comptable")
        return acc


# ─── Journaux et modèles ────────────────────────────────────────────────────
class JournalForm(AccForm):
    last_number = forms.IntegerField(label="Dernier numéro", min_value=0, required=False,
                                     help_text="Exercice courant : prochain n° de pièce = dernier + 1.")
    ui = {"code": {"span": 2, "upper": True}, "label": {"span": 2}, "branch": {"span": 2},
          "posting_mode": {"span": 3, "kind": "seg", "help": "Automatique : alimenté par les imports des autres modules."},
          "allowed_accounts": {"span": 3, "help": "Préfixes séparés par des virgules (ex. 5211). Vide = tous.",
                               "placeholder": "ex. 52,57"},
          "number_format": {"span": 2, "placeholder": "BQ-%n/%y"}, "number_size": {"span": 2}, "last_number": {"span": 2},
          "managers": {"span": 6, "help": "Aucun gestionnaire : journal ouvert à tous les comptables."}}

    class Meta:
        model = M.Journal
        fields = ["code", "label", "branch", "posting_mode", "allowed_accounts", "number_format", "number_size", "managers"]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        if not self.is_bound and not self.instance._state.adding and self.company:
            y = S.current_year(self.company)
            if y:
                self.initial["last_number"] = S.journal_last_number(self.instance, y.year)

    def clean_allowed_accounts(self):
        raw = self.cleaned_data.get("allowed_accounts") or ""
        prefixes = [p.strip() for p in raw.split(",") if p.strip()]
        bad = [p for p in prefixes if not p.isdigit() or not M.Account.objects.filter(company=self.company,
                                                                                       number__startswith=p).exists()]
        if bad:
            raise forms.ValidationError(f"Préfixe sans compte : {', '.join(bad)}")
        return ",".join(prefixes)


class TemplateForm(AccForm):
    ui = {"branch": {"span": 2}, "code": {"span": 2, "upper": True}, "edit_mode": {"span": 2},
          "group": {"span": 2, "placeholder": "Achats, Trésorerie…"}, "label": {"span": 4},
          "default_journal": {"span": 3, "empty": "Au choix de la saisie"},
          "required_documents": {"span": 3, "help": "Renseigné : une pièce jointe est exigée pour valider."},
          "description": {"span": 6}, "managers": {"span": 6, "help": "Aucun gestionnaire : modèle proposé à tous."}}

    class Meta:
        model = M.EntryTemplate
        fields = ["branch", "code", "edit_mode", "group", "label", "default_journal", "required_documents", "description",
                  "managers"]
        widgets = {"required_documents": TA(2), "description": TA(2)}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["default_journal"].queryset = M.Journal.objects.filter(company=self.company, kind=M.Journal.GENERAL)


class EntryHeaderForm(AccForm):
    """En-tête d'une écriture : utilisé par la fiche Détail (l'éditeur a son propre gabarit)."""

    class Meta:
        model = M.Entry
        fields = ["date", "journal", "branch", "template", "label", "detail"]
        widgets = {"date": D(), "detail": TA()}


class BatchForm(AccForm):
    ui = {"label": {"span": 6}, "description": {"span": 6}}

    class Meta:
        model = M.ImportBatch
        fields = ["label", "description"]
        widgets = {"description": TA(3)}
