"""G-Business — écrans des documents commerciaux (achats, ventes, abonnements) et des règlements.

Un écran par type et par sens, tous servis par le même éditeur plein écran (lignes d'articles, remises
et taxes, totaux en direct) et la même fiche (aperçu imprimable, chaîne documentaire, règlements)."""
import json
from datetime import date
from decimal import Decimal

from django.contrib.auth.decorators import login_required
from apps.tenancy import db as transaction
from django.db.models import Count, OuterRef, Q, Subquery, Value, IntegerField
from django.db.models.functions import Coalesce
from django.http import Http404, JsonResponse
from django.shortcuts import render
from django.urls import path, reverse
from django.utils import timezone

from apps.business import documents as DOC
from apps.business import models as M
from apps.business import payments as PAY
from apps.business import stock as STK
from apps.business import subscriptions as SUB
from apps.business.screens import BizScreen, qfmt
from apps.business.services import D, biz_emit, money, settings_for, unit_price
from apps.core.errors import BusinessError, msg
from apps.core.models import Attachment, Branch
from apps.treasury.models import Treasury
from apps.ui.crud import Action, Col, Transition, done, fail, is_fetch, uid

SLUG = {"REQUEST": "demande", "QUOTE": "devis", "ORDER": "commande", "DELIVERY": "livraison", "RETURN": "retour",
        "INVOICE": "facture", "CREDIT_NOTE": "avoir"}
TITLES = {"REQUEST": "Demandes de prix", "QUOTE": "Devis", "ORDER": "Commandes", "DELIVERY": "Livraisons", "RETURN": "Retours",
          "INVOICE": "Factures", "CREDIT_NOTE": "Avoirs"}
SUBTITLES = {
    ("PURCHASE", "REQUEST"): "Demander des prix aux fournisseurs.", ("SALE", "REQUEST"): "Les demandes de prix reçues des clients.",
    ("PURCHASE", "QUOTE"): "Les offres des fournisseurs, à comparer et valider.", ("SALE", "QUOTE"): "Les proformas envoyées aux clients.",
    ("PURCHASE", "ORDER"): "Les bons de commande passés aux fournisseurs.",
    ("SALE", "ORDER"): "Les commandes des clients, qui réservent le stock.",
    ("PURCHASE", "DELIVERY"): "Les réceptions de marchandises, qui entrent en stock.",
    ("SALE", "DELIVERY"): "Les livraisons aux clients, qui sortent du stock.",
    ("PURCHASE", "RETURN"): "Les marchandises renvoyées aux fournisseurs.", ("SALE", "RETURN"): "Les marchandises rendues par les clients.",
    ("PURCHASE", "INVOICE"): "Les factures des fournisseurs : nos dettes.", ("SALE", "INVOICE"): "Les factures clients : nos créances.",
    ("PURCHASE", "CREDIT_NOTE"): "Les avoirs reçus des fournisseurs.", ("SALE", "CREDIT_NOTE"): "Les avoirs accordés aux clients."}


def screen_id(direction, kind):
    if kind == "CONTRACT":
        return "biz-abo-contrats"
    if kind == "TEMP_INVOICE":
        return "biz-abo-temporaires"
    return f"biz-{'vente' if direction == 'SALE' else 'achat'}-{SLUG[kind]}"


def doc_url(doc, name="detail"):
    return reverse(f"{screen_id(doc.direction, doc.kind)}-{name}", args=[doc.pk])


def _run(fn):
    return lambda o, note, rq: fn(rq.company, rq.user, o, note)


WF = {
    "REQUEST": [Transition("treat", "Marquer traitée", "check", ["OPEN"], _run(DOC.treat), priv=".validate", primary=True),
                Transition("cancel", "Annuler", "x", ["OPEN"], _run(DOC.cancel), priv=".cancel", ask="Motif", bulk=False),
                Transition("reopen", "Invalider", "undo", ["PROCESSED", "CANCELLED"], _run(DOC.reopen), priv=".validate")],
    "QUOTE": [Transition("validate", "Valider", "check", ["DRAFT"], _run(DOC.validate_quote), priv=".validate", primary=True),
              Transition("invalidate", "Invalider", "undo", ["VALIDATED"], _run(DOC.invalidate_quote), priv=".validate"),
              Transition("cancel", "Annuler", "x", ["DRAFT", "VALIDATED"], _run(DOC.cancel), priv=".cancel", ask="Motif", bulk=False)],
    "ORDER": [Transition("cancel", "Annuler", "x", ["NOT_DELIVERED"], _run(DOC.cancel), priv=".cancel", ask="Motif", bulk=False)],
    "DELIVERY": [Transition("deliver", "Valider la livraison", "check", ["NOT_DELIVERED"], _run(DOC.deliver), priv=".validate",
                            primary=True, confirm="Le stock est mis à jour (entrée pour un achat, sortie pour une vente)."),
                 Transition("undeliver", "Invalider", "undo", ["DELIVERED"], _run(DOC.undeliver), priv=".validate", ask="Motif",
                            bulk=False),
                 Transition("cancel", "Annuler", "x", ["NOT_DELIVERED"], _run(DOC.cancel), priv=".cancel", ask="Motif", bulk=False)],
    "RETURN": [Transition("return", "Valider le retour", "check", ["NOT_RETURNED"], _run(DOC.do_return), priv=".validate",
                          primary=True, confirm="Le stock est corrigé (sortie pour un retour fournisseur, entrée pour un retour client)."),
               Transition("cancel", "Annuler", "x", ["NOT_RETURNED"], _run(DOC.cancel), priv=".cancel", ask="Motif", bulk=False)],
    "INVOICE": [Transition("cancel", "Annuler la facture", "x", ["UNPAID"], _run(DOC.cancel), priv=".cancel",
                           ask="Motif (un avoir est préférable pour une facture transmise)", bulk=False)],
    "CREDIT_NOTE": [Transition("cancel", "Annuler", "x", ["UNPAID"], _run(DOC.cancel), priv=".cancel", ask="Motif", bulk=False)],
    "CONTRACT": [Transition("suspend", "Suspendre", "pause", ["ACTIVE"],
                            lambda o, n, rq: SUB.contract_event(rq.company, rq.user, o, "SUSPENDED", "SUSPENDED", n), priv=".suspend",
                            ask="Motif de la suspension (date = aujourd'hui)", bulk=False),
                 Transition("resume", "Reprendre", "play", ["SUSPENDED"],
                            lambda o, n, rq: SUB.contract_event(rq.company, rq.user, o, "RESUMED", "ACTIVE", n), priv=".suspend",
                            ask="Motif de la reprise", bulk=False),
                 Transition("terminate", "Terminer le contrat", "x", ["ACTIVE", "SUSPENDED"],
                            lambda o, n, rq: SUB.contract_event(rq.company, rq.user, o, "TERMINATED", "TERMINATED", n),
                            priv=".terminate", ask="Motif de l'arrêt", bulk=False)],
    "TEMP_INVOICE": [Transition("finalize", "Rendre définitive", "check", ["TO_VALIDATE"], _run(SUB.finalize), priv=".finalize",
                                primary=True, confirm="Un numéro de facture est attribué ; la facture rejoint Ventes › Factures.")],
}


def _marks(o):
    out = []
    if o.locked:
        out.append("Verrouillée")
    if getattr(o, "pj", 0):
        out.append(f"{o.pj} PJ")
    if o.archived:
        out.append("Archivé")
    return " · ".join(out)


class DocumentScreen(BizScreen):
    model = M.Document
    form_class = None
    status_field = "status"
    status_styles = M.STATUS_STYLES
    search_fields = ["number", "external_number", "partner__name", "partner__code", "comment", "lines__label",
                     "lines__article__ref"]
    detail_template = "business/doc_detail.html"
    direction, kind = "SALE", "INVOICE"
    contract_scope = None   # None = tous ; True = factures de contrats uniquement

    @property
    def partner_label(self):
        return "Client" if self.direction == "SALE" else "Fournisseur"

    # Goods movements: the warehouse keeper receives, delivers and takes back goods with
    # their stock right, without the buyer's or seller's commercial rights.
    GOODS_KINDS = ("DELIVERY", "RETURN")
    GOODS_PRIVS = (".read", ".create", ".validate", ".print")

    def stock_right(self, kind):
        entering = (self.direction == "PURCHASE") == (kind == "DELIVERY")
        return "BUSINESS.inventaire." + ("entry" if entering else "exit")

    def has(self, request, priv):
        if priv.startswith(".convert:"):
            target = priv.split(":", 1)[1]
            return super().has(request, ".convert") or (
                target in self.GOODS_KINDS and request.user.has_priv(self.stock_right(target)))
        if super().has(request, priv):
            return True
        return self.kind in self.GOODS_KINDS and priv in self.GOODS_PRIVS and request.user.has_priv(self.stock_right(self.kind))

    def filter_spec(self):
        return "status", M.STATUSES[self.kind]

    def get_queryset(self, request):
        pj = Attachment.objects.filter(object_type="business.document", object_id=OuterRef("pk")).order_by().values(
            "object_id").annotate(n=Count("id")).values("n")[:1]
        qs = M.Document.objects.filter(company=request.company, direction=self.direction, kind=self.kind).select_related(
            "partner", "branch", "source").annotate(pj=Coalesce(Subquery(pj, output_field=IntegerField()), Value(0)))
        if self.contract_scope:
            qs = qs.filter(contract__isnull=False)
        if getattr(request, "_biz_listing", False):
            qs = qs.filter(archived=bool(request.GET.get("archives")))
            if request.GET.get("agence"):
                qs = qs.filter(branch__code=request.GET["agence"])
        u = request.user
        fn = "clients" if self.direction == "SALE" else "fournisseurs"
        if not u.has_priv(f"BUSINESS.{fn}.all_partners"):
            qs = qs.filter(Q(partner__managers__isnull=True) | Q(partner__managers=u)).distinct()
        return qs.order_by("-date", "-created_at")

    def list_selects(self, request):
        return [{"name": "agence", "label": "Agence", "value": request.GET.get("agence", ""), "blank": "Toutes les agences",
                 "options": [(b.code, f"{b.code} · {b.name}") for b in Branch.objects.filter(company=request.company)]},
                {"name": "archives", "label": "Archives", "value": request.GET.get("archives", ""), "blank": "Documents courants",
                 "options": [("1", "Archives")]}]

    def list_context(self, request):
        request._biz_listing = True
        ctx = super().list_context(request)
        request._biz_listing = False
        if self.kind != "REQUEST":
            ctx["totals"] = {"Montant TTC": sum(r["obj"].total_ttc for r in ctx["rows"])}
            if self.kind == "INVOICE":
                ctx["totals"]["Reste dû"] = sum(r["obj"].rest for r in ctx["rows"])
        return ctx

    def label(self, o):
        return f"{M.KIND_LABEL[o.kind]} {o.number}"

    def status_label(self, obj):
        return obj.status_label()

    def can_delete(self, o):
        r = DOC.deletable_reason(o)
        return (False, r) if r else (True, "")

    def perform_delete(self, request, obj):
        biz_emit(self.function, "delete", obj=obj, label=f"Suppression · {self.label(obj)}")
        obj.soft_delete()

    def extra_actions(self, request, o):
        acts = [Action("print", "Imprimer", "doc", "link", lambda s, x: reverse(f"{self.id}-print", args=[x.pk]), priv=".print")]
        for nxt in DOC.NEXT.get(self.kind, []):
            acts.append(Action(f"to-{nxt}", DOC.CONVERT_LABEL[nxt], "right", "post",
                               lambda s, x, n=nxt: reverse(f"{self.id}-convert", args=[x.pk, n]), priv=f".convert:{nxt}",
                               visible=lambda x, u: x.status != "CANCELLED"))
        if self.kind in ("INVOICE", "CREDIT_NOTE"):
            acts.append(Action("pay", "Enregistrer un règlement" if self.kind == "INVOICE" else "Rembourser / compenser", "cash", "sheet",
                               lambda s, x: reverse(f"biz-regl-{'vente' if x.direction == 'SALE' else 'achat'}-new") + f"?doc={x.pk}",
                               priv="BUSINESS.reglements.create", visible=lambda x, u: x.status != "CANCELLED" and x.rest > 0))
        if self.kind == "INVOICE":
            acts.append(Action("lock", "Verrouiller", "lock", "post", lambda s, x: reverse(f"{self.id}-lock", args=[x.pk]), priv=".lock",
                               visible=lambda x, u: not x.locked and x.status != "CANCELLED",
                               confirm="Verrouiller la facture ?",
                               text="Elle ne pourra plus être modifiée, annulée ni supprimée ; toute correction passera par un avoir."))
            acts.append(Action("unlock", "Déverrouiller", "unlock", "post", lambda s, x: reverse(f"{self.id}-lock", args=[x.pk]),
                               priv=".unlock", visible=lambda x, u: x.locked, confirm="Déverrouiller la facture ?",
                               text="Droit spécifique, tracé.", ask="Motif du déverrouillage"))
        if self.kind == "CONTRACT":
            acts.append(Action("invoices", "Factures du contrat", "list", "link",
                               lambda s, x: reverse("biz-abo-definitives-list") + f"?q={x.number}"))
        return acts

    @property
    def row_actions(self):
        return self.extra_actions(None, None)

    # ── éditeur
    def extra_urls(self):
        return [path(f"{self.base}/<uuid:pk>/imprimer/", login_required(self.print_view), name=f"{self.id}-print"),
                path(f"{self.base}/<uuid:pk>/transformer/<str:to>/", login_required(self.convert_view), name=f"{self.id}-convert"),
                path(f"{self.base}/<uuid:pk>/verrou/", login_required(self.lock_view), name=f"{self.id}-lock")]

    def catalog(self, request):
        """Articles (et emballages) pour l'éditeur : prix, bornes, gamme, promotion, stock disponible."""
        c = request.company
        smap = STK.stock_map(c)
        out = {}
        arts = M.Article.objects.filter(company=c, active=True).select_related("promotion").prefetch_related("price_ranges")
        if self.kind == "CONTRACT":
            arts = arts.filter(recurring=True)
        for a in arts:
            on, res = smap.get(a.pk, (D(0), D(0)))
            p = a.promotion
            out[a.ref] = {"n": a.name, "p": float(a.sale_price if self.direction == "SALE" else a.purchase_price),
                          "mn": float(a.min_price) if a.min_price else 0, "mx": float(a.max_price) if a.max_price else 0,
                          "st": float(on - res) if a.stocked else None,
                          "r": [[float(r.min_qty), float(r.max_qty), r.kind, float(r.rate), float(r.price or 0)] for r in a.price_ranges.all()],
                          "pr": [float(p.rate), p.start_date.isoformat(), p.end_date.isoformat()] if p else None}
        if self.kind != "CONTRACT":
            for pk in M.Packaging.objects.filter(company=c, active=True):
                out[pk.ref] = {"n": pk.name, "p": float(pk.deposit_price), "mn": 0, "mx": 0, "st": float(STK.on_hand(c, pk)),
                               "r": [], "pr": None, "pkg": 1}
        return out

    def editor_ctx(self, request, doc, h, rows, errors=None, line_errors=None, source=None, conflict=""):
        c = request.company
        partners = M.Partner.objects.filter(company=c, role="CUSTOMER" if self.direction == "SALE" else "SUPPLIER", status="ACTIVE")
        if not (self.direction == "SALE" and self.kind == "INVOICE"):
            partners = partners.filter(counter_customer=False)
        cur = h.get("partner")
        bal = DOC.partner_balance(cur) if cur else 0
        lines = [dict(r, i=i, err=(line_errors or {}).get(i, ""), total=money(round(D(r.get("qty")) * D(r.get("unit_price"))
                                                                                     * (1 - D(r.get("rate")) / 100))))
                 for i, r in enumerate(rows)]
        if not lines:
            lines = [{"i": 0, "ref": "", "label": "", "qty": 1, "unit_price": "", "rate": "", "source_line": "", "err": ""}]
        st = settings_for(c)
        return {"screen": self, "doc": doc, "h": h, "lines": lines, "partners": partners.order_by("name"),
                "branches": Branch.objects.filter(company=c), "catalog": self.catalog(request),
                "partner_info": {str(p.pk): {"prec": float(D(0) if p.counter_customer else (st.precompte_registered if p.registered
                                                                                                         else st.precompte_unregistered)),
                                                        "days": p.payment_days, "mode": p.payment_mode} for p in partners},
                "treasuries": Treasury.objects.filter(company=c, active=True, **({"use_sale": True} if self.direction == "SALE"
                                                                                else {"use_purchase": True})).order_by("kind", "code"),
                "warehouses": M.Warehouse.objects.filter(company=c, active=True), "errors": errors or [], "source": source,
                "bal": bal, "is_new": doc is None, "no_price": self.kind in DOC.NO_PRICE, "kind": self.kind,
                "action": self.url("edit", doc) if doc else self.url("new"), "pay_modes": M.PAY_MODES, "conflict": conflict,
                "can_advance": request.user.has_priv("BUSINESS.reglements.create"),
                "can_force_limit": request.user.has_priv("BUSINESS.ventes.over_limit"),
                "can_force_price": request.user.has_priv("BUSINESS.articles.under_min"), "today": timezone.localdate()}

    def _read(self, request):
        P, c = request.POST, request.company
        num = lambda k, default=0: D(P.get(k) or default)  # noqa: E731
        h = {"branch": Branch.objects.filter(company=c, pk=uid(P.get("branch"))).first(),
             "partner": M.Partner.objects.filter(company=c, pk=uid(P.get("partner"))).first(),
             "date": _date(P.get("date")), "external_number": P.get("external_number", "").strip(),
             "discount_type": P.get("discount_type") or "PERCENT", "discount": num("discount"), "rebate_rate": num("rebate_rate"),
             "cash_discount_rate": num("cash_discount_rate"), "vat_rate": num("vat_rate"), "precompte_rate": num("precompte_rate"),
             "excise_rate": num("excise_rate"), "abatement_rate": num("abatement_rate", 10),
             "transport_fee": int(num("transport_fee")), "payment_mode": P.get("payment_mode") or "CASH",
             "payment_days": int(num("payment_days")), "advance": int(num("advance")),
             "advance_treasury": Treasury.objects.filter(company=c, pk=uid(P.get("advance_treasury"))).first(),
             "delivery_mode": P.get("delivery_mode", ""), "delivery_name": P.get("delivery_name", ""),
             "delivery_address": P.get("delivery_address", ""), "delivery_phone": P.get("delivery_phone", ""),
             "packaging_mode": P.get("packaging_mode") or "NONE",
             "deposit_days": int(num("deposit_days")) or None,
             "warehouse": M.Warehouse.objects.filter(company=c, pk=uid(P.get("warehouse"))).first(),
             "comment": P.get("comment", ""), "validity_days": int(num("validity_days")) or None,
             "reason": P.get("reason", "") if self.kind == "CREDIT_NOTE" else ""}
        if self.kind == "CONTRACT":
            h.update(period_start=_date(P.get("period_start")), period_end=_date(P.get("period_end")),
                     reference_date=_date(P.get("reference_date")) or _date(P.get("period_start")),
                     contract_type=P.get("contract_type") or "PREPAID", periodicity=P.get("periodicity") or "MONTH",
                     period_count=int(num("period_count")) or None, invoice_offset_days=int(num("invoice_offset_days")))
        rows = [{"ref": r.strip(), "label": l.strip(), "qty": D(q or 0), "unit_price": D(p or 0), "rate": D(t or 0), "source_line": s}
                for r, l, q, p, t, s in zip(P.getlist("ref"), P.getlist("lbl"), P.getlist("qty"), P.getlist("pu"), P.getlist("rate"),
                                            P.getlist("src"))]
        return h, [r for r in rows if r["ref"] or r["label"]]

    def _save(self, request, doc):
        try:
            h, rows = self._read(request)
        except BusinessError as e:
            return fail(request, e.message, self.url("list"), status=422)
        source = M.Document.objects.filter(company=request.company, pk=uid(request.POST.get("source"))).first()
        force_limit, force_price = request.POST.get("force_limit") == "on", request.POST.get("force_price") == "on"
        try:
            saved = DOC.save_document(request.company, request.user, doc, self.direction, self.kind, h, rows, source=source if doc is None else None,
                                      force_limit=force_limit, force_price=force_price)
        except DOC.DocInvalid as e:
            return render(request, "business/doc_editor.html", self.editor_ctx(request, doc, h, rows, e.errors or [e.message],
                                                                               e.line_errors, source), status=422)
        except BusinessError as e:
            return render(request, "business/doc_editor.html", self.editor_ctx(request, doc, h, rows, [e.message], None, source,
                                                                               conflict=e.code), status=422)
        return done(request, self.url("list", flash=saved.pk), f"{'Créé' if doc is None else 'Enregistré'} · {self.label(saved)}")

    def new_view(self, request):
        self.need(request, ".create")
        if not self.can_create:
            raise Http404
        if request.method == "POST":
            return self._save(request, None)
        if not is_fetch(request):
            return self.sheet_or_list(request, request.get_full_path())
        c, G = request.company, request.GET
        partner = M.Partner.objects.filter(company=c, pk=uid(G.get("partner"))).first()
        source = M.Document.objects.filter(company=c, pk=uid(G.get("source"))).first()
        if source is not None and source.kind == self.kind and source.direction == self.direction:  # « Dupliquer »
            source, G = None, dict(G.items(), dup=str(source.pk))
        if source is not None:
            try:
                h, rows = DOC.conversion_preset(c, source, self.kind)
            except BusinessError as e:
                return fail(request, e.message)
        else:
            h = DOC.defaults(c, self.direction, self.kind, partner)
            h["partner"] = partner
            h["branch"] = getattr(request, "branch", None) or Branch.objects.filter(company=c).first()
            rows = []
            dup = M.Document.objects.filter(company=c, pk=uid(G.get("dup"))).first()
            if dup is not None:
                for f in DOC.HEADER_FIELDS:
                    h[f] = getattr(dup, f)
                h["date"] = timezone.localdate()
                rows = [{"ref": l.item.ref if l.item else "", "label": l.label, "qty": l.qty, "unit_price": l.unit_price,
                         "rate": l.line_discount_rate} for l in dup.lines.select_related("article", "packaging")]
        return render(request, "business/doc_editor.html", self.editor_ctx(request, None, h, rows, source=source))

    def row_editable(self, obj):
        return not DOC.editable_reason(obj)

    def edit_view(self, request, pk):
        self.need(request, ".edit")
        doc = self.get_object(request, pk)
        reason = DOC.editable_reason(doc)
        if reason:
            if request.method == "POST":
                return fail(request, reason, self.url("list"))
            if not is_fetch(request):
                return self.sheet_or_list(request, request.get_full_path())
            ctx = self.detail_context(request, doc)
            ctx["notice"] = reason
            return render(request, self.detail_template, ctx)
        if request.method == "POST":
            return self._save(request, doc)
        if not is_fetch(request):
            return self.sheet_or_list(request, request.get_full_path())
        h = {f: getattr(doc, f) for f in DOC.HEADER_FIELDS}
        rows = [{"ref": l.item.ref if l.item else "", "label": l.label, "qty": l.qty, "unit_price": l.unit_price,
                 "rate": l.line_discount_rate, "source_line": str(l.source_line_id or "")} for l in doc.lines.select_related("article", "packaging")]
        return render(request, "business/doc_editor.html", self.editor_ctx(request, doc, h, rows, source=doc.source))

    def initial(self, request, source=None):
        return {}

    def detail_context(self, request, obj):
        from apps.audit.services import history_for
        from apps.business.traceability import document_links
        st = obj.status
        payments = []
        if obj.kind in ("INVOICE", "CREDIT_NOTE"):
            for a in obj.allocations.select_related("settlement").exclude(settlement__status="CANCELLED"):
                payments.append({"s": a.settlement, "amount": a.amount})
            for s in M.Settlement.objects.filter(credit_note=obj).exclude(status="CANCELLED"):
                payments.append({"s": s, "amount": s.amount})
        menu = [x for x in self.row_menu(request, obj) if not (isinstance(x, dict) and x.get("label") == "Détail")]
        ok, reason = self.can_delete(obj)
        return {"screen": self, "obj": obj, "d": obj, "lines": obj.lines.select_related("article", "packaging"),
                "history": history_for(obj), "status": st, "status_label": obj.status_label(),
                "status_style": M.STATUS_STYLES.get(st, "out"),
                "transitions": [self.transition_item(t, obj) | {"primary": t.primary} for t in self.transitions_for(request, obj)],
                "menu": menu, "can_delete": ok and self.has(request, ".delete"), "delete_reason": reason,
                "can_edit": not DOC.editable_reason(obj) and self.has(request, ".edit"),
                "attachments": Attachment.objects.filter(object_type="business.document", object_id=obj.pk),
                "trace_links": document_links(request, obj), "chain": DOC.chain(obj), "payments": payments, "events": obj.events.all() if obj.kind == "CONTRACT" else [],
                "convert": [(n, DOC.CONVERT_LABEL[n], reverse(f"{self.id}-convert", args=[obj.pk, n])) for n in DOC.NEXT.get(obj.kind, [])
                            if obj.status != "CANCELLED" and self.has(request, f".convert:{n}")],
                "can_attach": self.has(request, ".attach"), "company": request.company}

    def convert_view(self, request, pk, to):
        if request.method != "POST":
            raise Http404
        self.need(request, f".convert:{to}")
        doc = self.get_object(request, pk)
        if to not in DOC.NEXT.get(doc.kind, []):
            raise Http404
        try:
            DOC.conversion_check(doc, to)
        except BusinessError as e:
            return fail(request, e.message, self.url("list"))
        target = reverse(f"{screen_id(doc.direction, to)}-new") + f"?source={doc.pk}"
        return JsonResponse({"sheet": target})

    def lock_view(self, request, pk):
        if request.method != "POST":
            raise Http404
        doc = self.get_object(request, pk)
        if doc.locked:
            self.need(request, ".unlock")
            DOC.unlock(request.company, request.user, doc, request.POST.get("note", ""))
            return done(request, self.url("list", flash=doc.pk), f"{doc.number} déverrouillée", "unlock")
        self.need(request, ".lock")
        DOC.lock(request.company, request.user, doc)
        return done(request, self.url("list", flash=doc.pk), f"{doc.number} verrouillée", "lock")

    def print_view(self, request, pk):
        self.need(request, ".read")
        doc = self.get_object(request, pk)
        biz_emit(self.function, "print", obj=doc, label=f"Impression · {self.label(doc)}")
        return render(request, "business/doc_print.html", {"d": doc, "lines": doc.lines.select_related("article", "packaging"),
                                                            "company": request.company, "today": timezone.localdate()})


def _date(v):
    try:
        return date.fromisoformat(v) if v else None
    except ValueError:
        return None


def _doc_columns(direction, kind):
    who = "Client" if direction == "SALE" else "Fournisseur"
    cols = [Col("number", "N°", "code", sort="number")]
    if kind not in ("REQUEST",):
        cols.append(Col("source", "Origine", value=lambda o: o.source.number if o.source_id else "—"))
    cols += [Col("partner", who, value=lambda o: o.partner.name), Col("date", "Date", "date", sort="date")]
    if kind == "INVOICE":
        cols.append(Col("due", "Échéance", "date", value=lambda o: o.due_date))
    cols.append(Col("branch", "Agence", value=lambda o: o.branch.code))
    if kind == "REQUEST":
        cols.append(Col("n", "Articles", "num", value=lambda o: o.lines.count()))
    else:
        cols.append(Col("total_ttc", "Montant TTC", "money", sort="total_ttc"))
    if kind == "INVOICE":
        cols.append(Col("rest", "Reste", "money", value=lambda o: o.rest if o.status != "CANCELLED" else 0))
    cols += [Col("marks", "Marques", value=_marks), Col("status", "Statut", "status", value=lambda o: o.status_label())]
    return cols


def _make(direction, kind):
    sens = "vente" if direction == "SALE" else "achat"
    attrs = {"id": screen_id(direction, kind), "menu": f"biz-{sens}", "title": TITLES[kind],
             "subtitle": SUBTITLES[(direction, kind)], "base": f"commerce/{sens}s/{SLUG[kind]}",
             "function": "ventes" if direction == "SALE" else "achats", "direction": direction, "kind": kind,
             "transitions": WF[kind], "columns": _doc_columns(direction, kind),
             "new_label": {"REQUEST": "Nouvelle demande", "QUOTE": "Nouveau devis", "ORDER": "Nouvelle commande",
                           "DELIVERY": "Nouvelle livraison", "RETURN": "Nouveau retour", "INVOICE": "Nouvelle facture",
                           "CREDIT_NOTE": "Nouvel avoir"}[kind]}
    return type(f"{sens.title()}{kind.title().replace('_', '')}Screen", (DocumentScreen,), attrs)


# ─── Abonnements ────────────────────────────────────────────────────────────
class ContractScreen(DocumentScreen):
    id, menu, title, base, function = "biz-abo-contrats", "biz-abo", "Contrats d'abonnement", "commerce/abonnements/contrats", "abonnements"
    subtitle = "Les services récurrents facturés par période."
    direction, kind, transitions, new_label = "SALE", "CONTRACT", WF["CONTRACT"], "Nouveau contrat"
    columns = [Col("number", "N°", "code", sort="number"), Col("partner", "Client", value=lambda o: o.partner.name),
               Col("date", "Signature", "date", sort="date"), Col("period_start", "Début", "date"), Col("period_end", "Fin", "date"),
               Col("contract_type", "Type", "chip"), Col("periodicity", "Périodicité"),
               Col("total_ttc", "Montant / période", "money"), Col("status", "Statut", "status", value=lambda o: o.status_label())]


class TempInvoiceScreen(DocumentScreen):
    id, menu, title, base, function = "biz-abo-temporaires", "biz-abo", "Factures temporaires", "commerce/abonnements/temporaires", \
        "abonnements"
    subtitle = "Les factures générées par période, à vérifier avant de les rendre définitives."
    direction, kind, transitions = "SALE", "TEMP_INVOICE", WF["TEMP_INVOICE"]
    can_create = can_duplicate = False
    columns = [Col("number", "N°", "code", sort="number"), Col("contract", "Contrat", "code", value=lambda o: o.contract.number if o.contract_id else "—"),
               Col("partner", "Client", value=lambda o: o.partner.name), Col("date", "Date", "date", sort="date"),
               Col("period_start", "Période du", "date"), Col("period_end", "au", "date"), Col("total_ttc", "Montant TTC", "money"),
               Col("status", "Statut", "status", value=lambda o: o.status_label())]
    toolbar = [Action("gen", "Générer", "bolt", "sheet", lambda s, o: reverse("biz-abo-temporaires-generate"), priv=".generate")]

    def extra_urls(self):
        return super().extra_urls() + [path(f"{self.base}/generer/", login_required(self.generate_view), name=f"{self.id}-generate")]

    def generate_view(self, request):
        self.need(request, ".generate")
        c = request.company
        today = timezone.localdate()
        until = date(today.year + (today.month == 12), today.month % 12 + 1, 1)
        if request.method == "POST":
            until = _date(request.POST.get("until")) or until
            ct = M.Document.objects.filter(company=c, kind="CONTRACT", pk=uid(request.POST.get("contract"))).first()
            try:
                with transaction.atomic():
                    made = SUB.generate(c, request.user, until, [ct] if ct else None)
            except BusinessError as e:
                return fail(request, e.message, self.url("list"))
            return done(request, self.url("list"), f"{len(made)} facture(s) temporaire(s) créée(s)" if made else msg("NOTHING_TO_GENERATE"),
                        "bolt" if made else "check")
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        return render(request, "business/generate.html", {"until": until, "contracts": M.Document.objects.filter(
            company=c, kind="CONTRACT").exclude(status="TERMINATED").select_related("partner")})


class FinalInvoiceScreen(DocumentScreen):
    id, menu, title, base, function = "biz-abo-definitives", "biz-abo", "Factures définitives", "commerce/abonnements/definitives", "ventes"
    subtitle = "Les factures d'abonnement émises."
    direction, kind, transitions, contract_scope = "SALE", "INVOICE", WF["INVOICE"], True
    can_create = can_duplicate = False
    columns = [Col("number", "N°", "code", sort="number"), Col("contract", "Contrat", "code", value=lambda o: o.contract.number),
               Col("partner", "Client", value=lambda o: o.partner.name), Col("date", "Date", "date", sort="date"),
               Col("period_start", "Période du", "date"), Col("period_end", "au", "date"), Col("total_ttc", "Montant TTC", "money"),
               Col("rest", "Reste", "money", value=lambda o: o.rest), Col("status", "Statut", "status", value=lambda o: o.status_label())]


# ─── Règlements ─────────────────────────────────────────────────────────────
def _alloc_text(o):
    names = [a.document.number for a in o.allocations.all()]
    if o.kind == "OFFSET":
        return f"Avoir {o.credit_note.number} → " + ", ".join(names)
    if o.kind == "REFUND":
        return f"Remboursement {', '.join(names)}"
    return ", ".join(names) or "Dépôt sur compte"


class SettlementScreen(BizScreen):
    model = M.Settlement
    function = "reglements"
    status_field = "status"
    status_styles = {"PORTFOLIO": "out", "REMITTED": "dash", "CASHED": "solid", "CANCELLED": "mute"}
    search_fields = ["number", "partner__name", "partner__code", "allocations__document__number"]
    can_edit = can_duplicate = False
    detail_template = "business/settlement_detail.html"
    direction = "SALE"
    transitions = [Transition("remit", "Remettre à l'encaissement", "right", ["PORTFOLIO"], _run(PAY.remit), priv=".remit"),
                   Transition("cash", "Encaisser", "check", ["PORTFOLIO", "REMITTED"], _run(PAY.cash), priv=".remit", primary=True),
                   Transition("cancel", "Invalider", "undo", ["PORTFOLIO", "REMITTED", "CASHED"], _run(PAY.cancel_settlement),
                              priv=".cancel", ask="Motif", bulk=False)]

    @property
    def row_actions(self):
        return [Action("receipt", "Imprimer le reçu", "doc", "link", lambda s, o: reverse(f"{self.id}-print", args=[o.pk]), priv=".print"),
                Action("alloc", "Affecter le dépôt", "list", "sheet", lambda s, o: reverse(f"{self.id}-allocate", args=[o.pk]),
                       priv=".create", visible=lambda o, u: o.status != "CANCELLED" and o.kind in ("INVOICES", "ACCOUNT_DEPOSIT")
                       and o.amount + o.withholding > sum(a.amount for a in o.allocations.all()))]

    def get_queryset(self, request):
        return M.Settlement.objects.filter(company=request.company, direction=self.direction).select_related(
            "partner", "treasury", "credit_note", "branch").prefetch_related("allocations__document").order_by("-date", "-created_at")

    def label(self, o):
        return o.number

    def can_delete(self, o):
        return False, "Un règlement ne se supprime pas : invalidez-le"

    def list_context(self, request):
        ctx = super().list_context(request)
        ctx["totals"] = {"Montant": sum(r["obj"].amount for r in ctx["rows"] if r["obj"].status != "CANCELLED")}
        return ctx

    def extra_urls(self):
        return [path(f"{self.base}/<uuid:pk>/recu/", login_required(self.print_view), name=f"{self.id}-print"),
                path(f"{self.base}/<uuid:pk>/affecter/", login_required(self.allocate_view), name=f"{self.id}-allocate")]

    def print_view(self, request, pk):
        self.need(request, ".print")
        s = self.get_object(request, pk)
        return render(request, "business/receipt.html", {"s": s, "company": request.company, "today": timezone.localdate()})

    def detail_context(self, request, obj):
        from apps.audit.services import history_for
        menu = [x for x in self.row_menu(request, obj) if not (isinstance(x, dict) and x.get("label") == "Détail")]
        return {"screen": self, "obj": obj, "s": obj, "allocs": obj.allocations.select_related("document"),
                "history": history_for(obj), "status": obj.status, "status_label": obj.get_status_display(),
                "status_style": self.status_styles.get(obj.status, "out"), "menu": menu,
                "transitions": [self.transition_item(t, obj) | {"primary": t.primary} for t in self.transitions_for(request, obj)],
                "attachments": Attachment.objects.filter(object_type="business.settlement", object_id=obj.pk),
                "can_attach": True, "company": request.company}

    def _editor(self, request, data, allocs, errors=None, credit_note=None):
        c = request.company
        role = "CUSTOMER" if self.direction == "SALE" else "SUPPLIER"
        partners = M.Partner.objects.filter(company=c, role=role, status="ACTIVE", counter_customer=False).order_by("name")
        p = data.get("partner")
        docs = PAY.open_documents(p, self.direction, include=[d.pk for d, _ in allocs]) if p else []
        amap = {str(d.pk): a for d, a in allocs}
        rows = [{"d": d, "alloc": amap.get(str(d.pk), ""), "late": d.due_date < timezone.localdate()} for d in docs]
        cns = []
        if p is not None:
            cns = [d for d in M.Document.objects.filter(partner=p, direction=self.direction, kind="CREDIT_NOTE").exclude(status="CANCELLED")
                   if d.rest > 0]
        use = {"use_sale": True} if self.direction == "SALE" else {"use_purchase": True}
        return render(request, "business/settlement_editor.html", {
            "screen": self, "data": data, "rows": rows, "partners": partners, "errors": errors or [],
            "bal": DOC.partner_balance(p) if p else 0, "pay_modes": M.PAY_MODES, "credit_note": credit_note, "credit_notes": cns,
            "treasuries": Treasury.objects.filter(company=c, active=True, **use).order_by("kind", "code"),
            "branches": Branch.objects.filter(company=c), "action": self.url("new")}, status=422 if errors else 200)

    def new_view(self, request):
        self.need(request, ".create")
        c = request.company
        if request.method == "POST":
            P = request.POST
            data = {"partner": M.Partner.objects.filter(company=c, pk=uid(P.get("partner"))).first(),
                    "request_key": P.get("_request_key", ""),
                    "kind": P.get("kind") or "INVOICES", "mode": P.get("mode") or "CASH", "date": _date(P.get("date")) or timezone.localdate(),
                    "treasury": Treasury.objects.filter(company=c, pk=uid(P.get("treasury"))).first(),
                    "amount": _int(P.get("amount")), "bank_fee": _int(P.get("bank_fee")), "withholding": _int(P.get("withholding")),
                    "number": P.get("number", ""), "due_date": _date(P.get("due_date")),
                    "branch": Branch.objects.filter(company=c, pk=uid(P.get("branch"))).first(),
                    "credit_note": M.Document.objects.filter(company=c, kind="CREDIT_NOTE", pk=uid(P.get("credit_note"))).first()}
            allocs = []
            for dpk, a in zip(P.getlist("doc"), P.getlist("alloc")):
                v = _int(a)
                if v:
                    d = M.Document.objects.filter(company=c, pk=uid(dpk)).first()
                    if d:
                        allocs.append((d, v))
            if data["credit_note"] is not None:
                data["kind"] = "OFFSET" if P.get("cn_action") == "offset" else "REFUND"
                if data["kind"] == "REFUND":
                    allocs = [(data["credit_note"], data["amount"])]
                else:
                    data["mode"], data["amount"] = "OFFSET", sum(a for _d, a in allocs)
            if data["kind"] == "ACCOUNT_DEPOSIT":
                allocs = []
            try:
                s = PAY.create_settlement(c, request.user, self.direction, data, allocs)
            except BusinessError as e:
                return self._editor(request, data, allocs, [e.message], data["credit_note"])
            return done(request, self.url("list", flash=s.pk), f"Règlement enregistré · {s.number} · {money(s.amount)} XAF", "cash")
        if not is_fetch(request):
            return self.sheet_or_list(request, request.get_full_path())
        G = request.GET
        doc = M.Document.objects.filter(company=c, direction=self.direction, pk=uid(G.get("doc"))).first()
        partner = doc.partner if doc else M.Partner.objects.filter(company=c, pk=uid(G.get("partner"))).first()
        data = {"partner": partner, "kind": "INVOICES", "mode": partner.payment_mode if partner else "CASH", "date": timezone.localdate(),
                "amount": doc.rest if doc else 0, "branch": getattr(request, "branch", None)}
        allocs, cn = [], None
        if doc is not None and doc.kind == "CREDIT_NOTE":
            cn = doc
        elif partner is not None and data["amount"]:
            docs = PAY.open_documents(partner, self.direction)
            allocs = PAY.auto_split(data["amount"], docs, focus=doc)
        return self._editor(request, data, allocs, credit_note=cn)

    def allocate_view(self, request, pk):
        self.need(request, ".create")
        s = self.get_object(request, pk)
        docs = PAY.open_documents(s.partner, s.direction)
        free = s.amount + s.withholding - sum(a.amount for a in s.allocations.all())
        if request.method == "POST":
            allocs = []
            for dpk, a in zip(request.POST.getlist("doc"), request.POST.getlist("alloc")):
                v = _int(a)
                d = next((x for x in docs if str(x.pk) == dpk), None)
                if v and d:
                    allocs.append((d, v))
            try:
                PAY.allocate_deposit(request.company, request.user, s, allocs)
            except BusinessError as e:
                return fail(request, e.message, self.url("list"))
            return done(request, self.url("list", flash=s.pk), "Dépôt affecté", "list")
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        prop = dict((d.pk, a) for d, a in PAY.auto_split(free, docs))
        return render(request, "business/allocate.html", {"s": s, "free": free, "rows": [{"d": d, "alloc": prop.get(d.pk, "")} for d in docs],
                                                          "action": self.url("allocate", s)})


def _int(v):
    s = "".join(ch for ch in str(v or "") if ch.isdigit())
    return int(s) if s else 0


class SaleSettlementScreen(SettlementScreen):
    id, menu, title, base = "biz-regl-vente", "biz-regl", "Règlements clients", "commerce/reglements/clients"
    subtitle, direction, new_label = "Les encaissements des clients et leur affectation aux factures.", "SALE", "Nouvel encaissement"
    columns = [Col("mode", "Mode", "chip"), Col("number", "Pièce", "code", sort="number"), Col("partner", "Client", value=lambda o: o.partner.name),
               Col("treasury", "Trésorerie", value=lambda o: o.treasury.code if o.treasury_id else "—"), Col("date", "Date", "date", sort="date"),
               Col("docs", "Factures", "wrap", value=_alloc_text), Col("amount", "Montant", "money", sort="amount"),
               Col("status", "Statut", "status")]


class PurchaseSettlementScreen(SettlementScreen):
    id, menu, title, base = "biz-regl-achat", "biz-regl", "Règlements fournisseurs", "commerce/reglements/fournisseurs"
    subtitle, direction, new_label = "Les paiements aux fournisseurs et leur affectation aux factures.", "PURCHASE", "Nouveau paiement"
    columns = SaleSettlementScreen.columns[:2] + [Col("partner", "Fournisseur", value=lambda o: o.partner.name)] + \
        SaleSettlementScreen.columns[3:]


DOC_SCREENS = [_make(d, k)() for d in ("PURCHASE", "SALE") for k in ("REQUEST", "QUOTE", "ORDER", "DELIVERY", "RETURN", "INVOICE",
                                                                     "CREDIT_NOTE")]
SCREENS = DOC_SCREENS + [ContractScreen(), TempInvoiceScreen(), FinalInvoiceScreen(), SaleSettlementScreen(),
                         PurchaseSettlementScreen()]
