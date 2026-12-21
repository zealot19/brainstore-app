"""Mercantis — écrans de référentiels et de stock : partenaires, commerciaux, banques et caisses, catalogue,
magasins, inventaire, mouvements, natures et opérations diverses."""
from datetime import date
from decimal import Decimal

from django.contrib.auth.decorators import login_required
from apps.tenancy import db as transaction
from django.db.models import Count, F, Q, Sum
from django.shortcuts import render
from django.urls import path, reverse
from django.utils import timezone
from django.utils.http import urlencode

from apps.business import documents as DOC
from apps.business import forms as FM
from apps.business import models as M
from apps.business import payments as PAY
from apps.business import stock as STK
from apps.business.services import D, assign_code, biz_emit, money, settings_for
from apps.core.errors import BusinessError, msg
from apps.treasury.models import Treasury
from apps.ui.crud import Action, Col, CrudScreen, Transition, done, fail, is_fetch, uid

Q0 = Decimal(0)


def qfmt(v):
    return STK._q(v) if v is not None else ""


class BizScreen(CrudScreen):
    """Écran Mercantis : privilèges BUSINESS.<fonction>.*, chaque écriture tracée."""
    module = "BUSINESS"
    code_field = None
    numbering_key = None
    upper_fields = ()

    def perform_save(self, request, form, is_new):
        obj = form.save(commit=False)
        for f in self.upper_fields:
            setattr(obj, f, (getattr(obj, f) or "").upper().strip())
        if is_new:
            obj.company = request.company
        if self.numbering_key and self.code_field:
            typed = form.cleaned_data.get(self.code_field) or ""
            if is_new or typed != getattr(self.model.objects.get(pk=obj.pk), self.code_field):
                qs = self.code_qs(request).exclude(pk=obj.pk)
                assign_code(request.company, self.numbering_key, obj, self.code_field, typed,
                            exists=lambda c: qs.filter(**{self.code_field: c}).exists())
        elif self.code_field:
            val = getattr(obj, self.code_field)
            if self.code_qs(request).filter(**{self.code_field: val}).exclude(pk=obj.pk).exists():
                raise BusinessError("CODE_EXISTS", field=self.code_field)
        self.before_save(request, obj, form, is_new)
        obj.save()
        form.save_m2m()
        self.after_save(request, obj, form, is_new)
        biz_emit(self.function, "create" if is_new else "edit", obj=obj,
                 label=f"{'Création' if is_new else 'Modification'} · {self.label(obj)}")
        return obj

    def code_qs(self, request):
        return self.model.objects.filter(company=request.company)

    def before_save(self, request, obj, form, is_new):
        pass

    def after_save(self, request, obj, form, is_new):
        pass

    def perform_delete(self, request, obj):
        biz_emit(self.function, "delete", obj=obj, label=f"Suppression · {self.label(obj)}")
        obj.soft_delete()


# ─── Partenaires ────────────────────────────────────────────────────────────
def _usage(o):
    if not o.credit_limit:
        return "—"
    return f"{min(999, round(max(0, o._bal) / o.credit_limit * 100))} %"


class PartnerScreen(BizScreen):
    model, form_class = M.Partner, FM.PartnerForm
    code_field, upper_fields = "code", ("name",)
    search_fields = ["code", "name", "phone", "niu"]
    status_field = "status"
    status_styles = {"ACTIVE": "solid", "TRASHED": "mute"}
    filter_field = "person_type"
    steps = FM.PARTNER_STEPS
    role = "CUSTOMER"

    def form_kwargs(self, request, obj):
        return {"request": request, "role": self.role}

    def code_qs(self, request):
        return M.Partner.objects.filter(company=request.company, role=self.role)

    def get_queryset(self, request):
        qs = M.Partner.objects.filter(company=request.company, role=self.role).select_related("branch", "sales_rep")
        if getattr(request, "_biz_listing", False):
            qs = qs.filter(status="TRASHED" if request.GET.get("corbeille") else "ACTIVE")
        u = request.user
        if not u.has_priv(f"BUSINESS.{self.function}.all_partners"):
            qs = qs.filter(Q(managers__isnull=True) | Q(managers=u)).distinct()
        return qs.order_by("name")

    def list_selects(self, request):
        return [{"name": "corbeille", "label": "Corbeille", "value": request.GET.get("corbeille", ""), "blank": "Fiches actives",
                 "options": [("1", "Corbeille")]}]

    def list_context(self, request):
        request._biz_listing = True
        ctx = super().list_context(request)
        request._biz_listing = False
        for r in ctx["rows"]:
            r["obj"]._bal = DOC.partner_balance(r["obj"])
            r["cells"] = [dict(c, v=c["col"].get(r["obj"])) for c in r["cells"]]
        ctx["totals"] = {self.balance_label: sum(r["obj"]._bal for r in ctx["rows"])}
        return ctx

    def label(self, o):
        return f"{o.code} · {o.name}"

    def before_save(self, request, obj, form, is_new):
        if obj.counter_customer:
            raise BusinessError("COUNTER_PROTECTED")
        obj.role = self.role

    def initial(self, request, source=None):
        if source is not None:
            d = super().initial(request, source)
            d["code"] = ""
            return d
        st = settings_for(request.company)
        return {"credit_limit": st.default_credit_limit, "payment_days": st.default_payment_days, "registered": True,
                "branch": getattr(request, "branch", None) and request.branch.pk}

    def can_delete(self, o):
        if o.counter_customer:
            return False, msg("COUNTER_PROTECTED")
        if o.documents.exists() or o.settlements.exists() or o.operations.exists():
            return False, "Tiers mouvementé : mettez-le à la corbeille"
        return True, ""

    def transitions_for(self, request, obj):
        return [] if obj.counter_customer else super().transitions_for(request, obj)


def _trash(o, n, rq):
    if o.counter_customer:
        raise BusinessError("COUNTER_PROTECTED")
    o.status = "TRASHED"
    o.save(update_fields=["status", "updated_at"])
    biz_emit("clients" if o.role == "CUSTOMER" else "fournisseurs", "delete", obj=o, label=f"Mis à la corbeille · {o.name}")


def _restore(o, n, rq):
    o.status = "ACTIVE"
    o.save(update_fields=["status", "updated_at"])
    biz_emit("clients" if o.role == "CUSTOMER" else "fournisseurs", "restore", obj=o, label=f"Restauré · {o.name}")


PARTNER_WF = [Transition("trash", "Mettre à la corbeille", "trash", ["ACTIVE"], _trash, priv=".delete",
                         confirm="Le tiers disparaît des listes et des saisies ; ses documents et son solde sont conservés."),
              Transition("restore", "Restaurer", "undo", ["TRASHED"], _restore, priv=".restore")]


class CustomerScreen(PartnerScreen):
    id, menu, title, base, function = "biz-clients", "biz-part", "Clients", "commerce/partenaires/clients", "clients"
    role, numbering_key, new_label, balance_label = "CUSTOMER", "client", "Nouveau client", "Créances"
    transitions = PARTNER_WF
    columns = [Col("code", "Code", "code", sort="code"), Col("name", "Désignation", sort="name"),
               Col("branch", "Agence", value=lambda o: o.branch.code if o.branch_id else "—"), Col("phone", "Téléphone"),
               Col("bal", "Créance", "money", value=lambda o: getattr(o, "_bal", None)),
               Col("credit_limit", "Seuil", "money"), Col("use", "Utilisation", value=lambda o: _usage(o) if hasattr(o, "_bal") else "")]
    row_actions = [Action("rel", "Relevé du client", "doc", "link",
                          lambda s, o: reverse("business:report", args=["partenaires"]) + "?" + urlencode({"type": "client", "tiers": o.pk, "go": 1}),
                          priv="BUSINESS.statistiques.partenaires"),
                   Action("inv", "Nouvelle facture", "plus", "sheet", lambda s, o: reverse("biz-vente-facture-new") + f"?partner={o.pk}",
                          priv="BUSINESS.ventes.create", visible=lambda o, u: o.status == "ACTIVE"),
                   Action("pay", "Encaisser", "cash", "sheet", lambda s, o: reverse("biz-regl-vente-new") + f"?partner={o.pk}",
                          priv="BUSINESS.reglements.create", visible=lambda o, u: o.status == "ACTIVE" and not o.counter_customer)]


class SupplierScreen(PartnerScreen):
    id, menu, title, base, function = "biz-fournisseurs", "biz-part", "Fournisseurs", "commerce/partenaires/fournisseurs", "fournisseurs"
    role, numbering_key, new_label, balance_label = "SUPPLIER", "fsseur", "Nouveau fournisseur", "Dettes"
    transitions = PARTNER_WF
    columns = [Col("code", "Code", "code", sort="code"), Col("name", "Désignation", sort="name"),
               Col("branch", "Agence", value=lambda o: o.branch.code if o.branch_id else "—"), Col("phone", "Téléphone"),
               Col("bal", "Dette", "money", value=lambda o: getattr(o, "_bal", None)),
               Col("payment_days", "Délai", value=lambda o: f"{o.payment_days} j" if o.payment_days else "—")]
    row_actions = [Action("rel", "Relevé du fournisseur", "doc", "link",
                          lambda s, o: reverse("business:report", args=["partenaires"]) + "?" + urlencode({"type": "fsseur", "tiers": o.pk, "go": 1}),
                          priv="BUSINESS.statistiques.partenaires"),
                   Action("pay", "Payer", "cash", "sheet", lambda s, o: reverse("biz-regl-achat-new") + f"?partner={o.pk}",
                          priv="BUSINESS.reglements.create", visible=lambda o, u: o.status == "ACTIVE")]


class SalesRepScreen(BizScreen):
    id, menu, title, base, function = "biz-commerciaux", "biz-part", "Commerciaux", "commerce/partenaires/commerciaux", "commerciaux"
    model, form_class = M.SalesRep, FM.SalesRepForm
    code_field, numbering_key, upper_fields = "code", "commercial", ("last_name",)
    search_fields = ["code", "last_name", "first_name", "phone"]
    status_field = None
    new_label = "Nouveau commercial"
    columns = [Col("code", "Code", "code", sort="code"), Col("name", "Nom et prénom", value=lambda o: str(o)),
               Col("branch", "Agence", value=lambda o: o.branch.code if o.branch_id else "—"), Col("phone", "Téléphone"),
               Col("n", "Clients", "num", value=lambda o: o.n), Col("ca", "CA de l'année (HT)", "money", value=lambda o: o.ca or 0)]

    def get_queryset(self, request):
        y = timezone.localdate().year
        return M.SalesRep.objects.filter(company=request.company).select_related("branch").annotate(
            n=Count("customers", distinct=True),
            ca=Sum("customers__documents__net_ht", filter=Q(customers__documents__kind="INVOICE",
                                                            customers__documents__date__year=y) &
                   ~Q(customers__documents__status="CANCELLED"))).order_by("last_name")

    def label(self, o):
        return str(o)

    def can_delete(self, o):
        return (False, "Commercial rattaché à des clients") if o.customers.exists() else (True, "")


# ─── Trésorerie (partagée avec Transvia et Talencia) ───────────────────────────
class TreasuryScreen(BizScreen):
    model = Treasury
    code_field, upper_fields = "code", ()
    search_fields = ["code", "label", "account_number", "iban"]

    def get_queryset(self, request):
        return Treasury.objects.filter(company=request.company, kind__in=self.kinds).select_related("branch").order_by("code")

    def code_qs(self, request):
        return Treasury.objects.filter(company=request.company)

    def label(self, o):
        return o.code

    def list_context(self, request):
        ctx = super().list_context(request)
        for r in ctx["rows"]:
            r["obj"]._bal = PAY.balance(r["obj"])
            r["cells"] = [dict(c, v=c["col"].get(r["obj"])) for c in r["cells"]]
        ctx["totals"] = {"Solde": sum(r["obj"]._bal for r in ctx["rows"])}
        return ctx

    def can_delete(self, o):
        from apps.treasury.models import Operation, Payment
        if Operation.objects.filter(Q(treasury=o) | Q(counter_treasury=o)).exists() or Payment.objects.filter(treasury=o).exists():
            return False, "Trésorerie mouvementée : désactivez-la"
        return True, ""


class BankScreen(TreasuryScreen):
    id, menu, title, base, function = "biz-banques", "biz-tres", "Banques", "commerce/tresorerie/banques", "banques"
    form_class, kinds, numbering_key, new_label = FM.BankForm, ("BANK", "MOBILE_MONEY"), "banque", "Nouvelle banque"
    filter_field, filter_values = "kind", [("BANK", "Banques"), ("MOBILE_MONEY", "Mobile Money")]
    status_field = None
    columns = [Col("code", "Code", "code", sort="code"), Col("label", "Désignation", sort="label"),
               Col("branch", "Agence", value=lambda o: o.branch.code if o.branch_id else "—"), Col("kind", "Type", "chip"),
               Col("bal", "Solde", "money", value=lambda o: getattr(o, "_bal", None)), Col("currency", "Devise")]
    row_actions = [Action("rel", "Relevé", "doc", "link",
                          lambda s, o: reverse("business:report", args=["tresorerie"]) + f"?tresor={o.pk}&go=1",
                          priv="BUSINESS.banques.statement")]

    def initial(self, request, source=None):
        return super().initial(request, source) if source else {"kind": "BANK", "use_deposit": True, "use_sale": True,
                                                               "use_purchase": True, "use_misc": True, "currency": "XAF"}


def _desk(closed):
    def run(o, n, rq):
        PAY.set_desk(rq.company, rq.user, o, closed)
    return run


class CashDeskScreen(TreasuryScreen):
    id, menu, title, base, function = "biz-caisses", "biz-tres", "Caisses", "commerce/tresorerie/caisses", "caisses"
    form_class, kinds, numbering_key, new_label = FM.CashDeskForm, ("CASH",), "caisse", "Nouvelle caisse"
    status_field = "closed"
    status_styles = {False: "solid", True: "mute"}
    filter_field, filter_values = "closed", [("False", "Ouvertes"), ("True", "Fermées")]
    columns = [Col("code", "Code", "code", sort="code"), Col("label", "Désignation", sort="label"),
               Col("branch", "Agence", value=lambda o: o.branch.code if o.branch_id else "—"),
               Col("count", "Billetage", "money", value=lambda o: (o.biz_counts.first().counted_total if o.biz_counts.exists() else None)),
               Col("bal", "Solde", "money", value=lambda o: getattr(o, "_bal", None)),
               Col("closed", "Statut", "status", value=lambda o: "Fermée" if o.closed else "Ouverte")]
    transitions = [Transition("close", "Fermer la caisse", "lock", [False], _desk(True), priv=".open_close",
                              confirm="La caisse n'accepte plus ni vente ni règlement."),
                   Transition("open", "Ouvrir la caisse", "unlock", [True], _desk(False), priv=".open_close")]
    row_actions = [Action("count", "Billetage", "cash", "sheet", lambda s, o: reverse("biz-caisses-count", args=[o.pk]), priv=".count"),
                   Action("rel", "Relevé", "doc", "link",
                          lambda s, o: reverse("business:report", args=["tresorerie"]) + f"?tresor={o.pk}&go=1",
                          priv="BUSINESS.caisses.statement")]

    def status_label(self, obj):
        return "Fermée" if obj.closed else "Ouverte"

    def before_save(self, request, obj, form, is_new):
        obj.kind = "CASH"

    def initial(self, request, source=None):
        return super().initial(request, source) if source else {"use_deposit": True, "use_sale": True, "use_purchase": True,
                                                               "use_misc": True, "currency": "XAF"}

    def extra_urls(self):
        return [path(f"{self.base}/<uuid:pk>/billetage/", login_required(self.count_view), name=f"{self.id}-count")]

    def count_view(self, request, pk):
        self.need(request, ".count")
        t = self.get_object(request, pk)
        if request.method == "POST":
            counts = {k: int("".join(ch for ch in request.POST.get(k, "") if ch.isdigit()) or 0) for k, _l, _v in M.CashCount.DENOMINATIONS}
            try:
                c = PAY.cash_count(request.company, request.user, t, counts, request.POST.get("comment", ""),
                                   regularise=request.POST.get("regularise") == "on")
            except BusinessError as e:
                return fail(request, e.message, self.url("list"))
            return done(request, self.url("list", flash=t.pk), f"Billetage enregistré · compté {money(c.counted_total)} XAF · "
                                                                f"écart {money(c.gap)} XAF", "cash")
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        last = t.biz_counts.first()
        return render(request, "business/cash_count.html", {"t": t, "book": PAY.balance(t), "denoms": M.CashCount.DENOMINATIONS,
                                                            "last": last.counts if last else {}})


# ─── Catalogue ──────────────────────────────────────────────────────────────
class FamilyScreen(BizScreen):
    id, menu, title, base, function = "biz-familles", "biz-art", "Familles", "commerce/articles/familles", "familles"
    model, form_class, code_field, upper_fields = M.Family, FM.FamilyForm, "code", ("code",)
    search_fields, status_field, new_label = ["code", "name"], None, "Nouvelle famille"
    columns = [Col("code", "Code", "code", sort="code"), Col("name", "Désignation", sort="name"),
               Col("n", "Articles", "num", value=lambda o: o.n)]

    def get_queryset(self, request):
        return M.Family.objects.filter(company=request.company).annotate(n=Count("articles", filter=Q(articles__is_deleted=False))).order_by("code")

    def label(self, o):
        return o.code

    def can_delete(self, o):
        return (False, "Famille utilisée") if o.articles.exists() else (True, "")


class UnitScreen(BizScreen):
    i18n_ctx = "unit"
    id, menu, title, base, function = "biz-unites", "biz-art", "Unités", "commerce/articles/unites", "unites"
    model, form_class, code_field = M.Unit, FM.UnitForm, "code"
    search_fields, status_field, new_label = ["code", "name"], None, "Nouvelle unité"
    columns = [Col("code", "Code", "code", sort="code"), Col("name", "Désignation", sort="name")]

    def label(self, o):
        return o.code

    def can_delete(self, o):
        used = M.Article.objects.filter(unit=o).exists() or M.Packaging.objects.filter(unit=o).exists()
        return (False, "Unité utilisée") if used else (True, "")


PROMO_STATE = {"ACTIVE": "En cours", "UPCOMING": "À venir", "ENDED": "Terminée"}


class PromotionScreen(BizScreen):
    id, menu, title, base, function = "biz-promotions", "biz-art", "Promotions et soldes", "commerce/articles/promotions", "promotions"
    model, form_class, code_field, upper_fields = M.Promotion, FM.PromotionForm, "code", ("code",)
    search_fields, new_label = ["code"], "Nouvelle promotion"
    status_field = None
    filter_field = "kind"
    columns = [Col("kind", "Type", "chip"), Col("code", "Code", "code", sort="code"), Col("rate", "Remise", value=lambda o: f"{o.rate:g} %"),
               Col("p", "Période", value=lambda o: f"{o.start_date:%d/%m/%Y} → {o.end_date:%d/%m/%Y}"),
               Col("n", "Articles", "num", value=lambda o: o.articles.count()),
               Col("st", "État", value=lambda o: PROMO_STATE[o.state()])]

    def label(self, o):
        return o.code

    def can_delete(self, o):
        return (False, "Promotion appliquée : terminez-la") if M.DocumentLine.objects.filter(promotion=o).exists() else (True, "")


def _stock_cell(o, i):
    if o.kind == "SERVICE":
        return ""
    v = getattr(o, "_stk", (Q0, Q0))[i]
    return qfmt(v) if (v or i == 0) else ""


def _state(o):
    if o.kind == "SERVICE":
        return "Service"
    on = getattr(o, "_stk", (Q0, Q0))[0]
    return "Rupture" if on <= 0 else "Alerte" if on <= o.alert_qty else "En stock"


class ArticleScreen(BizScreen):
    i18n_ctx = "unit"
    id, menu, title, base, function = "biz-articles", "biz-art", "Articles", "commerce/articles/catalogue", "articles"
    model, form_class, code_field, numbering_key = M.Article, FM.ArticleForm, "ref", "article"
    search_fields = ["ref", "name", "symbol", "manufacturer"]
    status_field = None
    filter_field = "kind"
    steps = FM.ARTICLE_STEPS
    new_label = "Nouvel article"
    has_calc = True
    columns = [Col("ref", "Réf.", "code", sort="ref"), Col("name", "Désignation", "wrap", sort="name"),
               Col("family", "Famille", value=lambda o: o.family.code if o.family_id else "—"),
               Col("unit", "Unité", value=lambda o: o.unit.code if o.unit_id else "—"),
               Col("stk", "Stock réel", value=lambda o: _stock_cell(o, 0)), Col("res", "Réservé", value=lambda o: _stock_cell(o, 1)),
               Col("alert_qty", "Alerte", value=lambda o: "" if o.kind == "SERVICE" else qfmt(o.alert_qty)),
               Col("sale_price", "Prix de vente", "money", sort="sale_price"),
               Col("val", "Valeur stock", "money", value=lambda o: getattr(o, "_val", 0)),
               Col("st", "État", value=_state)]
    row_actions = [Action("ranges", "Gamme de prix", "list", "sheet", lambda s, o: reverse("biz-articles-ranges", args=[o.pk]),
                          priv=".price_ranges"),
                   Action("sheet", "Aperçu de la fiche", "eye", "link", lambda s, o: reverse("biz-articles-sheet", args=[o.pk])),
                   Action("in", "Entrée en stock", "down", "sheet", lambda s, o: reverse("business:stock_in") + f"?article={o.pk}",
                          priv="BUSINESS.inventaire.entry", visible=lambda o, u: o.kind != "SERVICE")]

    def get_queryset(self, request):
        return M.Article.objects.filter(company=request.company).select_related("family", "unit", "promotion").order_by("ref")

    def code_qs(self, request):
        return M.Article.objects.filter(company=request.company)

    def list_context(self, request):
        ctx = super().list_context(request)
        smap = STK.stock_map(request.company)
        lots = {}
        for l in M.StockLot.objects.filter(company=request.company, article__isnull=False, qty_on_hand__gt=0):
            lots[l.article_id] = lots.get(l.article_id, 0) + l.qty_on_hand * l.unit_cost
        for r in ctx["rows"]:
            o = r["obj"]
            o._stk = smap.get(o.pk, (Q0, Q0))
            o._val = round(lots.get(o.pk, 0))
            r["cells"] = [dict(c, v=c["col"].get(o)) for c in r["cells"]]
        ctx["totals"] = {"Valeur stock": sum(r["obj"]._val for r in ctx["rows"])}
        return ctx

    def label(self, o):
        return o.ref

    def calc(self, request, form, obj):
        d = form.cleaned_data if hasattr(form, "cleaned_data") else {}
        pa, pv = D(d.get("purchase_price") or (obj.purchase_price if obj else 0)), D(d.get("sale_price") or 0)
        rows = [("Marge unitaire", money(pv - pa) + " XAF", "")]
        if pa:
            rows.append(("Taux de marque", f"{(pv - pa) / pv * 100:.1f} %".replace(".", ",") if pv else "—", ""))
            rows.append(("Coefficient", f"{pv / pa:.2f}".replace(".", ","), ""))
        if obj is not None and obj.kind != "SERVICE":
            rows.append(("Stock réel", qfmt(STK.on_hand(request.company, obj)), ""))
        return rows

    def can_delete(self, o):
        if o.is_system:
            return False, "Article système (recettes Transvia)"
        if o.lines.exists() or o.lots.exists():
            return False, "Article utilisé : désactivez-le"
        return True, ""

    def extra_urls(self):
        return [path(f"{self.base}/<uuid:pk>/gamme/", login_required(self.ranges_view), name=f"{self.id}-ranges"),
                path(f"{self.base}/<uuid:pk>/fiche/", login_required(self.sheet_view), name=f"{self.id}-sheet")]

    def ranges_view(self, request, pk):
        self.need(request, ".read")
        a = self.get_object(request, pk)
        err = ""
        if request.method == "POST":
            self.need(request, ".price_ranges")
            P = request.POST
            try:
                rows = [{"min_qty": D(a1), "max_qty": D(b1), "kind": k, "rate": D(r or 0), "price": D(p) if p.strip() else None}
                        for a1, b1, k, r, p in zip(P.getlist("min"), P.getlist("max"), P.getlist("kind"), P.getlist("rate"), P.getlist("price"))
                        if a1.strip() or b1.strip()]
            except BusinessError as e:
                rows, err = [], e.message
            rows.sort(key=lambda r: r["min_qty"])
            for i, r in enumerate(rows):
                if not (r["min_qty"] >= 1 and r["max_qty"] >= r["min_qty"]):
                    err = msg("RANGE_INVALID", n=i + 1)
                    break
                if (r["kind"] not in ("PERCENT", "FIXED_PRICE") or not 0 <= r["rate"] <= 100
                        or (r["price"] is not None and r["price"] < 0)):
                    err = msg("RANGE_INVALID", n=i + 1)
                    break
                if i and r["min_qty"] <= rows[i - 1]["max_qty"]:
                    err = msg("RANGE_OVERLAP")
                    break
                if r["kind"] == "FIXED_PRICE" and r["price"] is None:
                    err = f"Tranche {i + 1} : prix fixe à renseigner"
                    break
            if not err:
                with transaction.atomic():
                    a.price_ranges.all().delete()
                    M.PriceRange.objects.bulk_create([M.PriceRange(article=a, **r) for r in rows])
                biz_emit(self.function, "edit", obj=a, label=f"Gamme de prix {a.ref} : {len(rows)} tranche(s)")
                return done(request, self.url("list", flash=a.pk), "Gamme de prix enregistrée", "list")
            ranges = [M.PriceRange(article=a, **r) for r in rows]
        else:
            if not is_fetch(request):
                return self.sheet_or_list(request, request.path)
            ranges = list(a.price_ranges.all())
        return render(request, "business/price_ranges.html", {"a": a, "ranges": ranges or [M.PriceRange()], "err": err},
                      status=422 if err else 200)

    def sheet_view(self, request, pk):
        self.need(request, ".read")
        a = self.get_object(request, pk)
        return render(request, "business/article_sheet.html", {
            "a": a, "lots": a.lots.filter(qty_on_hand__gt=0).select_related("warehouse"), "ranges": a.price_ranges.all(),
            "stock": STK.on_hand(request.company, a), "reserved": STK.reserved(request.company, a), "today": timezone.localdate(),
            "show_cost": request.user.has_priv("BUSINESS.articles.purchase_prices")})


class PackagingScreen(BizScreen):
    id, menu, title, base, function = "biz-emballages", "biz-art", "Emballages", "commerce/articles/emballages", "emballages"
    model, form_class, code_field, numbering_key = M.Packaging, FM.PackagingForm, "ref", "emballage"
    search_fields, status_field, filter_field = ["ref", "name"], None, "kind"
    new_label = "Nouvel emballage"
    columns = [Col("ref", "Réf.", "code", sort="ref"), Col("name", "Désignation"), Col("kind", "Type", "chip"),
               Col("stk", "Stock réel", value=lambda o: qfmt(STK.on_hand(o.company, o))),
               Col("cons", "Consignés", value=lambda o: qfmt(STK.consigned(o.company, o))),
               Col("deposit_price", "Prix", "money"),
               Col("val", "Valeur", "money", value=lambda o: round(STK.on_hand(o.company, o) * o.deposit_price))]

    def label(self, o):
        return o.ref

    def can_delete(self, o):
        return (False, "Emballage utilisé : désactivez-le") if (o.lines.exists() or o.lots.exists()) else (True, "")


# ─── Stock ──────────────────────────────────────────────────────────────────
class WarehouseScreen(BizScreen):
    id, menu, title, base, function = "biz-magasins", "biz-stock", "Magasins", "commerce/stock/magasins", "magasins"
    model, form_class, code_field, numbering_key = M.Warehouse, FM.WarehouseForm, "code", "magasin"
    search_fields, status_field, new_label = ["code", "name"], None, "Nouveau magasin"
    columns = [Col("code", "Code", "code", sort="code"), Col("name", "Nom"),
               Col("branch", "Agence", value=lambda o: o.branch.code if o.branch_id else "—"),
               Col("keeper", "Responsable", value=lambda o: o.keeper.username if o.keeper_id else "—"),
               Col("val", "Valeur du stock", "money", value=lambda o: STK.valuation(o.company, o))]

    def label(self, o):
        return o.code

    def can_delete(self, o):
        return (False, "Magasin avec historique : désactivez-le") if o.lots.exists() else (True, "")


LOT_STATE = {"AVAILABLE": "Disponible", "EXPIRED": "Périmé", "EMPTY": "Épuisé"}


class LotScreen(BizScreen):
    id, menu, title, base, function = "biz-inventaire", "biz-stock", "Inventaire", "commerce/stock/inventaire", "inventaire"
    model, form_class = M.StockLot, FM.LotForm
    search_fields = ["article__ref", "article__name", "packaging__ref", "packaging__name", "location"]
    status_field = None
    can_create = can_duplicate = False
    columns = [Col("wh", "Magasin", "code", value=lambda o: o.warehouse.code), Col("location", "Emplacement"),
               Col("ref", "Réf.", "code", value=lambda o: o.item.ref), Col("name", "Article", value=lambda o: o.item.name),
               Col("deposit_date", "Dépôt", "date", sort="deposit_date"), Col("expiry_date", "Péremption", "date", sort="expiry_date"),
               Col("qty", "Qté", value=lambda o: qfmt(o.qty_on_hand)), Col("unit_cost", "Prix", "money"),
               Col("val", "Valeur", "money", value=lambda o: round(o.qty_on_hand * o.unit_cost)),
               Col("st", "État", value=lambda o: LOT_STATE[o.state])]
    toolbar = [Action("in", "Ajouter", "down", "sheet", lambda s, o: reverse("business:stock_in"), priv=".entry"),
               Action("out", "Retirer", "up", "sheet", lambda s, o: reverse("business:stock_out"), priv=".exit"),
               Action("tr", "Transformation", "refresh", "sheet", lambda s, o: reverse("business:stock_transform"), priv=".transform"),
               Action("count", "Inventaire physique", "list", "sheet", lambda s, o: reverse("business:stock_count"), priv=".count")]
    row_actions = [Action("out", "Retirer de ce lot", "up", "sheet", lambda s, o: reverse("business:stock_out") + f"?lot={o.pk}",
                          priv=".exit", visible=lambda o, u: o.qty_on_hand > 0)]

    def get_queryset(self, request):
        qs = M.StockLot.objects.filter(company=request.company).select_related("warehouse", "article", "packaging")
        if getattr(request, "_biz_listing", False):
            st = request.GET.get("etat", "")
            today = timezone.localdate()
            if st == "expired":
                qs = qs.filter(qty_on_hand__gt=0, expiry_date__lt=today)
            elif st == "empty":
                qs = qs.filter(qty_on_hand__lte=0)
            elif st != "all":
                qs = qs.filter(qty_on_hand__gt=0)
            if request.GET.get("magasin"):
                qs = qs.filter(warehouse__code=request.GET["magasin"])
        return qs.order_by("warehouse__code", "location", "deposit_date")

    def filter_spec(self):
        return None, []

    def list_selects(self, request):
        return [{"name": "etat", "label": "État", "value": request.GET.get("etat", ""), "blank": "Lots en stock",
                 "options": [("expired", "Articles périmés"), ("empty", "Lots épuisés"), ("all", "Tous les lots")]},
                {"name": "magasin", "label": "Magasin", "value": request.GET.get("magasin", ""), "blank": "Tous les magasins",
                 "options": [(w.code, f"{w.code} · {w.name}") for w in M.Warehouse.objects.filter(company=request.company)]}]

    def list_context(self, request):
        request._biz_listing = True
        ctx = super().list_context(request)
        request._biz_listing = False
        ctx["totals"] = {"Valeur": sum(round(r["obj"].qty_on_hand * r["obj"].unit_cost) for r in ctx["rows"])}
        return ctx

    def label(self, o):
        return f"{o.item.ref} · {o.warehouse.code}/{o.location}"

    def can_delete(self, o):
        return False, "Un lot ne se supprime pas : retirez la quantité"

    def perform_save(self, request, form, is_new):
        obj = form.save()
        biz_emit(self.function, "edit", obj=obj, label=f"Lot modifié · {self.label(obj)}")
        return obj


class MoveScreen(BizScreen):
    model, form_class = M.StockMove, FM.MoveForm
    search_fields = ["reference", "lot__article__ref", "lot__article__name", "lot__packaging__ref", "reason"]
    status_field = None
    can_create = can_edit = can_duplicate = False
    function = "inventaire"
    origins = None

    def get_queryset(self, request):
        qs = M.StockMove.objects.filter(company=request.company).select_related("lot__article", "lot__packaging", "lot__warehouse",
                                                                               "document")
        if self.origins:
            qs = qs.filter(origin__in=self.origins)
        return qs.order_by("-date", "-created_at")

    def label(self, o):
        return o.reference or o.get_origin_display()

    def can_delete(self, o):
        return False, "Un mouvement ne se supprime pas"


class DocMovesScreen(MoveScreen):
    id, menu, title, base = "biz-mouvements", "biz-stock", "Livraisons et retours", "commerce/stock/mouvements"
    origins = ["DELIVERY", "RETURN", "POS", "DIRECT_INVOICE", "DEPOSIT", "REVERSAL"]
    filter_field = "direction"
    columns = [Col("date", "Date", "date", sort="date"), Col("doc", "Document", "code", value=lambda o: o.reference),
               Col("origin", "Origine", "chip"), Col("ref", "Réf.", "code", value=lambda o: o.lot.item.ref),
               Col("name", "Article", value=lambda o: o.lot.item.name),
               Col("in", "Entrée", value=lambda o: qfmt(o.qty) if o.direction == "IN" else ""),
               Col("out", "Sortie", value=lambda o: qfmt(o.qty) if o.direction == "OUT" else ""),
               Col("price", "Prix", "money", value=lambda o: o.unit_price if o.unit_price is not None else o.unit_cost),
               Col("t", "Total", "money", value=lambda o: round(o.qty * (o.unit_price if o.unit_price is not None else o.unit_cost)))]


class HistoryScreen(MoveScreen):
    id, menu, title, base = "biz-historique", "biz-stock", "Historique", "commerce/stock/historique"
    filter_field = "origin"
    columns = [Col("date", "Date", "date", sort="date"), Col("ref", "Réf.", "code", value=lambda o: o.lot.item.ref),
               Col("name", "Article", value=lambda o: o.lot.item.name), Col("wh", "Magasin", value=lambda o: o.lot.warehouse.code),
               Col("origin", "Origine", "chip"), Col("stock_before", "Initial", value=lambda o: qfmt(o.stock_before)),
               Col("in", "Entrée", value=lambda o: qfmt(o.qty) if o.direction == "IN" else ""),
               Col("out", "Sortie", value=lambda o: qfmt(o.qty) if o.direction == "OUT" else ""),
               Col("stock_after", "Final", value=lambda o: qfmt(o.stock_after)), Col("margin", "Marge", "money")]

    def list_context(self, request):
        ctx = super().list_context(request)
        ctx["totals"] = {"Marge": sum(r["obj"].margin for r in ctx["rows"])}
        return ctx


# ─── Opérations diverses ────────────────────────────────────────────────────
class NatureScreen(BizScreen):
    id, menu, title, base, function = "biz-od-config", "biz-od", "Configuration des opérations", "commerce/od/configuration", \
        "operations_diverses"
    model, form_class = M.OperationNature, FM.NatureForm
    search_fields, status_field, filter_field = ["group", "label", "account_code"], None, "kind"
    upper_fields = ("group",)
    new_label = "Nouvelle nature"
    columns = [Col("kind", "Type", "chip"), Col("group", "Groupe", "code", sort="group"), Col("label", "Libellé", sort="label"),
               Col("account_code", "Compte", "code"), Col("default_amount", "Montant par défaut", "money")]

    def need(self, request, priv):
        return super().need(request, ".read" if priv == ".read" else ".config")

    def has(self, request, priv):
        return super().has(request, ".read" if priv == ".read" else ".config")

    def label(self, o):
        return o.label

    def can_delete(self, o):
        return (False, "Nature utilisée") if M.Operation.objects.filter(nature=o).exists() else (True, "")


def _op_validate(o, n, rq):
    PAY.validate_operation(rq.company, rq.user, o)


def _op_invalidate(o, n, rq):
    PAY.invalidate_operation(rq.company, rq.user, o, n)


class OperationScreen(BizScreen):
    model = M.Operation
    function = "operations_diverses"
    search_fields = ["number", "label", "partner__name", "treasury__code"]
    status_styles = {"DRAFT": "out", "VALIDATED": "solid", "INVALIDATED": "mute"}
    transitions = [Transition("validate", "Valider", "check", ["DRAFT"], _op_validate, priv=".validate", primary=True,
                              confirm="Le mouvement de trésorerie (et du compte de tiers) est enregistré."),
                   Transition("invalidate", "Invalider", "undo", ["VALIDATED"], _op_invalidate, priv=".invalidate",
                              ask="Motif de l'invalidation", bulk=False)]
    op_kind = "EXPENSE"

    def get_queryset(self, request):
        return M.Operation.objects.filter(company=request.company, kind=self.op_kind).select_related(
            "treasury", "counter_treasury", "partner", "branch", "nature").order_by("-date", "-created_at")

    def label(self, o):
        return o.number

    def initial(self, request, source=None):
        if source is not None:
            d = super().initial(request, source)
            d["number"] = ""
            return d
        return {"date": timezone.localdate(), "branch": getattr(request, "branch", None) and request.branch.pk,
                "side": "DECREASE" if self.op_kind in ("CUSTOMER", "SUPPLIER") else ""}

    def before_save(self, request, obj, form, is_new):
        obj.kind = self.op_kind
        if obj.status != "DRAFT":
            raise BusinessError("STATUS_INCOMPATIBLE")
        key = M.OP_NUMBER_KEY[self.op_kind]
        typed = form.cleaned_data.get("number") or ""
        if is_new or (typed and typed != M.Operation.objects.get(pk=obj.pk).number):
            qs = M.Operation.objects.filter(company=request.company, kind=self.op_kind).exclude(pk=obj.pk)
            assign_code(request.company, key, obj, "number", typed, exists=lambda c: qs.filter(number=c).exists(), when=obj.date)
        if self.op_kind == "TRANSFER" and obj.counter_treasury_id == obj.treasury_id:
            raise BusinessError("TREASURY_SAME", field="counter_treasury")

    def can_delete(self, o):
        return (True, "") if o.status == "DRAFT" else (False, "Opération validée : invalidez-la")

    def list_context(self, request):
        ctx = super().list_context(request)
        ctx["totals"] = {"Montant": sum(r["obj"].amount for r in ctx["rows"])}
        return ctx


def _op_screen(kind, sid, title, base, cols):
    return type(f"Op{kind.title()}Screen", (OperationScreen,), {
        "id": sid, "menu": "biz-od", "title": title, "base": f"commerce/od/{base}", "op_kind": kind,
        "form_class": FM.operation_form(kind), "columns": cols, "new_label": "Nouvelle opération"})


_PIECE = [Col("number", "Pièce", "code", sort="number"), Col("date", "Date", "date", sort="date")]
_END = [Col("label", "Libellé", "wrap"), Col("branch", "Agence", value=lambda o: o.branch.code if o.branch_id else "—"),
        Col("amount", "Montant", "money", sort="amount"), Col("status", "Statut", "status")]
_T = lambda attr, lab: Col(attr, lab, value=lambda o: getattr(o, attr).code if getattr(o, attr + "_id") else "—")  # noqa: E731
OP_SCREENS = [
    _op_screen("EXPENSE", "biz-od-depenses", "Dépenses", "depenses", _PIECE + [_T("treasury", "Trésorerie"),
                                                                              Col("nature", "Nature", value=lambda o: o.nature or "—")] + _END),
    _op_screen("INCOME", "biz-od-recettes", "Recettes", "recettes", _PIECE + [_T("treasury", "Trésorerie"),
                                                                             Col("nature", "Nature", value=lambda o: o.nature or "—")] + _END),
    _op_screen("TRANSFER", "biz-od-transferts", "Transferts", "transferts",
               _PIECE + [_T("treasury", "Trésorerie (−)"), _T("counter_treasury", "Trésorerie (+)")] + _END),
    _op_screen("CUSTOMER", "biz-od-clients", "Opérations clients", "clients",
               _PIECE + [Col("partner", "Client", value=lambda o: o.partner or "—"), _T("counter_treasury", "Contrepartie"),
                         Col("side", "Sens", "chip")] + _END),
    _op_screen("SUPPLIER", "biz-od-fournisseurs", "Opérations fournisseurs", "fournisseurs",
               _PIECE + [Col("partner", "Fournisseur", value=lambda o: o.partner or "—"), _T("counter_treasury", "Contrepartie"),
                         Col("side", "Sens", "chip")] + _END),
]

SCREENS = [CustomerScreen(), SupplierScreen(), SalesRepScreen(), BankScreen(), CashDeskScreen(), FamilyScreen(), UnitScreen(),
           PromotionScreen(), ArticleScreen(), PackagingScreen(), WarehouseScreen(), LotScreen(), DocMovesScreen(), HistoryScreen(),
           NatureScreen()] + [S() for S in OP_SCREENS]
