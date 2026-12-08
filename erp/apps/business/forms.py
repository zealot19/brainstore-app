"""Formulaires G-Business : partenaires, trésorerie, catalogue, stock, opérations diverses, paramétrage."""
from decimal import Decimal

from django import forms

from apps.business import models as M
from apps.business.services import settings_for
from apps.core.models import Branch
from apps.treasury.models import Treasury
from apps.ui.forms import NonNegative, UiForm

D = lambda: forms.DateInput(attrs={"type": "date"})  # noqa: E731
TA = lambda n=2: forms.Textarea(attrs={"rows": n})  # noqa: E731


class BizForm(UiForm):
    """Listes restreintes à la société et aux éléments actifs."""
    scoped = {}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        c = self.company
        for name, f in self.fields.items():
            if isinstance(f, forms.ModelChoiceField) and c is not None:
                model = f.queryset.model
                if model is Branch:
                    f.queryset = Branch.objects.filter(company=c)
                elif model.__name__ == "User":
                    f.queryset = model.objects.filter(company=c, status="ACTIVE").order_by("username")
                    f.label_from_instance = lambda u: u.username
                elif hasattr(model, "company"):
                    f.queryset = model.objects.filter(company=c, **self.scoped.get(name, {}))


# ─── Partenaires ────────────────────────────────────────────────────────────
PARTNER_STEPS = [("Identité", ["branch", "code", "name", "person_type", "credit_limit", "account_code", "phone", "email", "po_box",
                               "niu", "rccm", "registered", "address", "sales_rep"]),
                 ("Paiement", ["payment_mode", "payment_days", "currency", "bank_name", "bank_account"]),
                 ("Livraison", ["delivery_mode", "delivery_days", "delivery_name", "delivery_address", "delivery_phone", "managers"])]


class PartnerForm(BizForm):
    scoped = {"sales_rep": {"active": True}}
    ui = {"branch": {"span": 2}, "code": {"span": 2, "upper": True, "help": "Auto si vide (selon le Paramétrage)."},
          "name": {"span": 2, "upper": True}, "person_type": {"span": 2, "kind": "seg"},
          "credit_limit": {"span": 2, "unit": "XAF", "help": "0 = aucun plafond."}, "account_code": {"span": 2, "placeholder": "4111…"},
          "phone": {"span": 2}, "email": {"span": 2}, "po_box": {"span": 2}, "niu": {"span": 2}, "rccm": {"span": 2},
          "registered": {"span": 2, "help": "Détermine le taux de précompte."}, "address": {"span": 6}, "sales_rep": {"span": 6},
          "payment_mode": {"span": 2}, "payment_days": {"span": 2, "unit": "j"}, "currency": {"span": 2}, "bank_name": {"span": 3},
          "bank_account": {"span": 3}, "delivery_mode": {"span": 2}, "delivery_days": {"span": 2, "unit": "j"},
          "delivery_name": {"span": 2}, "delivery_address": {"span": 3}, "delivery_phone": {"span": 3}, "managers": {"span": 6}}

    class Meta:
        model = M.Partner
        fields = [f for _t, fs in PARTNER_STEPS for f in fs]
        widgets = {"address": TA()}

    def __init__(self, *a, role="CUSTOMER", **kw):
        super().__init__(*a, **kw)
        self.role = role
        self.fields["code"].required = False
        if role != "CUSTOMER":
            for f in ("sales_rep", "credit_limit"):
                self.fields.pop(f, None)
        elif self.request and not self.request.user.has_priv("BUSINESS.clients.credit_limit") and self.instance.pk:
            self.fields["credit_limit"].disabled = True

    def clean(self):
        d = super().clean()
        if d.get("person_type") == "LEGAL" and d.get("registered") and not d.get("niu"):
            self.add_error("niu", "N° contribuable requis pour une personne morale inscrite")
        return d


class SalesRepForm(BizForm):
    ui = {"branch": {"span": 2}, "code": {"span": 2, "upper": True, "help": "Auto si vide."}, "last_name": {"span": 2, "upper": True},
          "first_name": {"span": 2}, "phone": {"span": 2}, "email": {"span": 2}, "address": {"span": 6}, "user": {"span": 6}}

    class Meta:
        model = M.SalesRep
        fields = ["branch", "code", "last_name", "first_name", "phone", "email", "address", "user"]
        widgets = {"address": TA()}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["code"].required = False


# ─── Trésorerie (partagée) ──────────────────────────────────────────────────
class BankForm(BizForm):
    ui = {"branch": {"span": 2}, "code": {"span": 2, "upper": True}, "label": {"span": 2}, "kind": {"span": 2, "kind": "seg"},
          "account_type": {"span": 2, "show_if": "kind=BANK"}, "gl_account": {"span": 2, "placeholder": "521…"},
          "opening_balance": {"span": 2, "unit": "XAF"}, "min_balance": {"span": 2, "unit": "XAF"}, "currency": {"span": 2},
          "use_deposit": {"span": 1}, "use_sale": {"span": 1}, "use_purchase": {"span": 1}, "use_misc": {"span": 3},
          "bank_code": {"span": 1, "show_if": "kind=BANK"}, "agency_code": {"span": 1, "show_if": "kind=BANK"},
          "account_number": {"span": 2, "show_if": "kind=BANK"}, "rib_key": {"span": 1, "show_if": "kind=BANK"},
          "swift": {"span": 1, "show_if": "kind=BANK"}, "iban": {"span": 6, "show_if": "kind=BANK"},
          "merchant_number": {"span": 3, "show_if": "kind=MOBILE_MONEY"}, "phone": {"span": 3}, "email": {"span": 3}}

    class Meta:
        model = Treasury
        fields = ["branch", "code", "label", "kind", "account_type", "gl_account", "opening_balance", "min_balance", "currency",
                  "use_deposit", "use_sale", "use_purchase", "use_misc", "bank_code", "agency_code", "account_number", "rib_key",
                  "swift", "iban", "merchant_number", "phone", "email"]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["kind"].choices = [("BANK", "Banque"), ("MOBILE_MONEY", "Mobile Money")]

    def clean(self):
        d = super().clean()
        b, a, n, k = (d.get("bank_code") or ""), (d.get("agency_code") or ""), (d.get("account_number") or ""), (d.get("rib_key") or "")
        if d.get("kind") == "BANK" and (b or a or n or k):
            if not (b.isdigit() and len(b) == 5 and a.isdigit() and len(a) == 5 and len(n) == 11 and k.isdigit() and len(k) == 2):
                self.add_error("rib_key", "RIB : code banque 5 chiffres, agence 5, compte 11, clé 2")
            elif not rib_ok(b, a, n, k):
                self.add_error("rib_key", "Clé RIB invalide (contrôle modulo 97)")
        return d


def rib_ok(bank, agency, account, key):
    """Clé RIB CEMAC : 97 − ((89 × banque + 15 × agence + 3 × compte) mod 97), lettres converties en chiffres."""
    conv = str.maketrans("ABCDEFGHIJKLMNOPQRSTUVWXYZ", "12345678912345678923456789")
    acc = int(account.upper().translate(conv))
    return int(key) == 97 - ((89 * int(bank) + 15 * int(agency) + 3 * acc) % 97)


class CashDeskForm(BizForm):
    ui = {"branch": {"span": 2}, "code": {"span": 2, "upper": True, "help": "Proposé selon le Paramétrage."}, "label": {"span": 2},
          "gl_account": {"span": 2, "placeholder": "571…"}, "opening_balance": {"span": 2, "unit": "XAF"},
          "min_balance": {"span": 2, "unit": "XAF"}, "currency": {"span": 2}, "use_deposit": {"span": 1}, "use_sale": {"span": 1},
          "use_purchase": {"span": 1}, "use_misc": {"span": 3}, "managers": {"span": 6}}

    class Meta:
        model = Treasury
        fields = ["branch", "code", "label", "gl_account", "opening_balance", "min_balance", "currency", "use_deposit", "use_sale",
                  "use_purchase", "use_misc", "managers"]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["code"].required = False


# ─── Catalogue ──────────────────────────────────────────────────────────────
class FamilyForm(BizForm):
    ui = {"code": {"span": 2, "upper": True}, "name": {"span": 4}}

    class Meta:
        model = M.Family
        fields = ["code", "name"]


class UnitForm(BizForm):
    ui = {"code": {"span": 2}, "name": {"span": 4}}

    class Meta:
        model = M.Unit
        fields = ["code", "name"]


class PromotionForm(BizForm):
    ui = {"kind": {"span": 2, "kind": "seg"}, "code": {"span": 2, "upper": True}, "rate": {"span": 2, "unit": "%"},
          "start_date": {"span": 3}, "end_date": {"span": 3}}

    class Meta:
        model = M.Promotion
        fields = ["kind", "code", "rate", "start_date", "end_date"]
        widgets = {"start_date": D(), "end_date": D()}

    def clean(self):
        d = super().clean()
        if d.get("start_date") and d.get("end_date") and d["end_date"] < d["start_date"]:
            self.add_error("end_date", "La fin précède le début")
        return d


ARTICLE_STEPS = [("Identification", ["kind", "family", "ref", "replacement_ref", "symbol", "name", "unit", "dimensions", "weight",
                                     "manufacturer", "supplier", "warranty_months"]),
                 ("Prix", ["purchase_price", "sale_price", "min_price", "max_price", "promotion", "excise_liable"]),
                 ("Stock et abonnement", ["alert_qty", "expires", "shelf_life_months", "recurring", "period", "period_count", "prorata"]),
                 ("Comptabilité", ["account_stock", "account_variation", "account_sale", "account_purchase"])]


class ArticleForm(BizForm):
    scoped = {"supplier": {"role": "SUPPLIER", "status": "ACTIVE"}}
    ui = {"kind": {"span": 2}, "family": {"span": 2}, "ref": {"span": 2, "upper": True, "help": "Auto si vide."},
          "replacement_ref": {"span": 2}, "symbol": {"span": 2}, "name": {"span": 2}, "unit": {"span": 2},
          "dimensions": {"span": 2}, "weight": {"span": 2}, "manufacturer": {"span": 2}, "supplier": {"span": 2, "empty": "Aucun"},
          "warranty_months": {"span": 2, "unit": "mois"}, "purchase_price": {"span": 3, "unit": "XAF"},
          "sale_price": {"span": 3, "unit": "XAF"}, "min_price": {"span": 2, "unit": "XAF"}, "max_price": {"span": 2, "unit": "XAF"},
          "promotion": {"span": 2, "empty": "Aucune"}, "excise_liable": {"span": 6}, "alert_qty": {"span": 2}, "expires": {"span": 2},
          "shelf_life_months": {"span": 2, "unit": "mois", "show_if": "expires=on"}, "recurring": {"span": 2},
          "period": {"span": 2, "show_if": "recurring=on"}, "period_count": {"span": 1, "show_if": "recurring=on"},
          "prorata": {"span": 1, "show_if": "recurring=on"}, "account_stock": {"span": 3}, "account_variation": {"span": 3},
          "account_sale": {"span": 3, "placeholder": "70…"}, "account_purchase": {"span": 3, "placeholder": "60…"}}

    class Meta:
        model = M.Article
        fields = [f for _t, fs in ARTICLE_STEPS for f in fs]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["ref"].required = False
        if self.request and not self.request.user.has_priv("BUSINESS.articles.purchase_prices"):
            self.fields.pop("purchase_price", None)

    def clean(self):
        d = super().clean()
        sp, mn, mx = d.get("sale_price"), d.get("min_price"), d.get("max_price")
        if sp is not None and mn is not None and mn > sp:
            self.add_error("min_price", "Le prix minimal dépasse le prix de vente")
        if sp is not None and mx is not None and mx < sp:
            self.add_error("max_price", "Le prix maximal est inférieur au prix de vente")
        return d


class PackagingForm(BizForm):
    ui = {"kind": {"span": 3, "kind": "seg"}, "family": {"span": 3}, "ref": {"span": 2, "upper": True, "help": "Auto si vide."},
          "name": {"span": 4}, "unit": {"span": 2}, "deposit_price": {"span": 2, "unit": "XAF"}, "alert_qty": {"span": 2},
          "manufacturer": {"span": 3}, "account_stock": {"span": 3}}

    class Meta:
        model = M.Packaging
        fields = ["kind", "family", "ref", "name", "unit", "deposit_price", "alert_qty", "manufacturer", "account_stock"]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["ref"].required = False


class WarehouseForm(BizForm):
    ui = {"branch": {"span": 2}, "code": {"span": 2, "upper": True, "help": "Auto si vide."}, "name": {"span": 2},
          "keeper": {"span": 3}, "address": {"span": 3}, "managers": {"span": 6}}

    class Meta:
        model = M.Warehouse
        fields = ["branch", "code", "name", "keeper", "address", "managers"]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["code"].required = False


class LotForm(BizForm):
    ui = {"location": {"span": 3, "upper": True}, "expiry_date": {"span": 3}}

    class Meta:
        model = M.StockLot
        fields = ["location", "expiry_date"]
        widgets = {"expiry_date": D()}


class MoveForm(NonNegative, forms.ModelForm):
    """Fiche (lecture seule) d'un mouvement de stock."""
    def __init__(self, *a, request=None, **kw):
        super().__init__(*a, **kw)

    class Meta:
        model = M.StockMove
        fields = ["date", "direction", "qty", "unit_cost", "unit_price", "margin", "origin", "reference", "stock_before",
                  "stock_after", "reason"]


# ─── Opérations diverses ────────────────────────────────────────────────────
class NatureForm(BizForm):
    ui = {"kind": {"span": 2, "kind": "seg"}, "group": {"span": 2, "upper": True}, "label": {"span": 2},
          "account_code": {"span": 3}, "default_amount": {"span": 3, "unit": "XAF"}}

    class Meta:
        model = M.OperationNature
        fields = ["kind", "group", "label", "account_code", "default_amount"]


def operation_form(kind):
    """Formulaire d'opération diverse selon son type (dépense, recette, transfert, client, fournisseur)."""
    fields = ["branch", "number", "date"]
    ui = {"branch": {"span": 2}, "number": {"span": 2, "help": "Auto si vide."}, "date": {"span": 2}}
    if kind in ("EXPENSE", "INCOME"):
        fields += ["treasury", "nature"]
        ui.update(treasury={"span": 3}, nature={"span": 3})
    elif kind == "TRANSFER":
        fields += ["treasury", "counter_treasury"]
        ui.update(treasury={"span": 3}, counter_treasury={"span": 3})
    else:
        fields += ["partner", "counter_treasury", "side"]
        ui.update(partner={"span": 3}, counter_treasury={"span": 3, "empty": "Aucune (écriture sur le compte)"},
                  side={"span": 6, "kind": "seg"})
    fields += ["label", "amount", "vat_rate", "currency", "detail"]
    ui.update(label={"span": 6}, amount={"span": 2, "unit": "XAF"}, vat_rate={"span": 2}, currency={"span": 2}, detail={"span": 6})

    meta = type("Meta", (), {"model": M.Operation, "fields": fields, "widgets": {"date": D(), "detail": TA()}})

    class F(BizForm):
        Meta = meta

        def __init__(self, *a, **kw):
            super().__init__(*a, **kw)
            c = self.company
            self.fields["number"].required = False
            vat = forms.TypedChoiceField(label="TVA", coerce=Decimal, choices=[(Decimal("0"), "0 %"), (Decimal("19.25"), "19,25 %")],
                                         required=False, empty_value=Decimal(0))
            self.fields["vat_rate"] = vat
            tq = Treasury.objects.filter(company=c, active=True).order_by("kind", "code")
            if "treasury" in self.fields:
                self.fields["treasury"].queryset = tq.filter(use_misc=True) if kind != "TRANSFER" else tq
                self.fields["treasury"].required = True
                if kind == "TRANSFER":
                    self.fields["treasury"].label = "Trésorerie (−)"
            if "counter_treasury" in self.fields:
                self.fields["counter_treasury"].queryset = tq
                self.fields["counter_treasury"].required = kind == "TRANSFER"
                if kind == "TRANSFER":
                    self.fields["counter_treasury"].label = "Trésorerie (+)"
            if "nature" in self.fields:
                self.fields["nature"].queryset = M.OperationNature.objects.filter(company=c, active=True,
                                                                                  kind="EXPENSE" if kind == "EXPENSE" else "INCOME")
                self.fields["nature"].label = "Nature de la dépense" if kind == "EXPENSE" else "Nature de la recette"
            if "partner" in self.fields:
                self.fields["partner"].queryset = M.Partner.objects.filter(
                    company=c, status="ACTIVE", counter_customer=False, role="CUSTOMER" if kind == "CUSTOMER" else "SUPPLIER")
                self.fields["partner"].required = True
                self.fields["partner"].label = "Client" if kind == "CUSTOMER" else "Fournisseur"
                self.fields["side"].choices = ([("INCREASE", "Débit (augmente la créance)"), ("DECREASE", "Crédit (diminue la créance)")]
                                               if kind == "CUSTOMER" else
                                               [("INCREASE", "Crédit (augmente la dette)"), ("DECREASE", "Débit (diminue la dette)")])

    F.ui = ui
    F.__name__ = f"Operation{kind.title()}Form"
    return F


# ─── Paramétrage ────────────────────────────────────────────────────────────
SETTINGS_SECTIONS = [
    ("Fiscalité", "Taux appliqués par défaut aux documents, modifiables par document. À confirmer avec le conseil fiscal.",
     ["vat_rate", "precompte_registered", "precompte_unregistered", "excise_rate", "default_payment_days"]),
    ("Crédit et stock", "", ["default_credit_limit", "allow_over_limit", "allow_negative_stock", "stock_alerts", "default_location"]),
    ("Archivage", "Les documents datés au plus tard de ces dates quittent les listes (filtre « Archives ») et passent en lecture seule.",
     ["archive_request", "archive_quote", "archive_order", "archive_delivery", "archive_return", "archive_invoice",
      "archive_credit_note", "archive_settlement", "archive_operation"]),
]


class BizSettingsForm(NonNegative, forms.ModelForm):
    class Meta:
        model = M.BizSettings
        fields = [f for _t, _d, fs in SETTINGS_SECTIONS for f in fs]
        widgets = {f: D() for f in fields if f.startswith("archive_")}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        for name, f in self.fields.items():
            f.error_messages["required"] = "Ce champ est requis"
            if isinstance(f.widget, forms.CheckboxInput):
                f.widget.attrs["class"] = "sw"
                continue
            cls = "in" + (" num" if isinstance(f, (forms.IntegerField, forms.DecimalField)) else "")
            f.widget.attrs.update({"class": cls, "aria-label": f.label})

    def sections(self):
        return [{"title": t, "foot": d, "rows": [self[f] for f in fs]} for t, d, fs in SETTINGS_SECTIONS]
