"""G-Business — Tableau de bord, Paramétrage, Point de vente, actions de stock et Statistiques."""
import csv
from datetime import date
from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from apps.tenancy import db as transaction
from django.forms.models import model_to_dict
from django.http import Http404, HttpResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils import timezone

from apps.business import models as M
from apps.business import reports as R
from apps.business import stock as STK
from apps.business import subscriptions as SUB
from apps.business.forms import BizSettingsForm
from apps.business.services import D, biz_emit, counter_customer, last_number, money, numbering, preview_number, \
    set_last_number, settings_for, unit_price
from apps.core.errors import BusinessError, msg
from apps.core.models import Branch
from apps.iam.decorators import require_priv
from apps.treasury.models import Treasury
from apps.ui.crud import done, fail, is_fetch, uid

MONTHS = ["Jan", "Fév", "Mar", "Avr", "Mai", "Juin", "Juil", "Août", "Sep", "Oct", "Nov", "Déc"]


def _mx(v):
    if abs(v) >= 1e9:
        return f"{v / 1e9:.2f}".replace(".", ","), "Md XAF"
    if abs(v) >= 1e6:
        return f"{v / 1e6:.1f}".replace(".", ","), "M XAF"
    return money(v), "XAF"


# ─── Tableau de bord ────────────────────────────────────────────────────────
@require_priv("BUSINESS.tableau_de_bord.read")
def dashboard(request):
    try:
        year = int(request.GET.get("annee") or timezone.localdate().year)
    except ValueError:
        year = timezone.localdate().year
    d = R.dashboard(request.company, year)
    vmax = max([1] + d["monthly"] + d["monthly_prev"])
    bw = 590 / 12
    bars = []
    for i in range(12):
        w2 = (bw - 10) / 2
        x = 44 + i * bw
        hp, hc = max(d["monthly"][i], 0) / vmax * 165, max(d["monthly_prev"][i], 0) / vmax * 165
        bars.append({"m": MONTHS[i], "cur": d["monthly"][i], "prev": d["monthly_prev"][i], "x": x, "y": 190 - hp, "h": hp,
                     "xp": x + w2, "yp": 190 - hc, "hp": hc, "w": w2, "cx": x + w2})
    amax = max([1] + list(d["ageing_c"].values()) + list(d["ageing_s"].values()))
    d.update(bars=bars, vmax=_mx(vmax)[0] + " " + _mx(vmax)[1].split()[0] if vmax >= 1e6 else money(vmax),
             ca_mx=_mx(d["ca"]), rec_mx=_mx(d["receivables"]), debt_mx=_mx(d["debts"]), cash_mx=_mx(d["banks"] + d["desks"]),
             stock_mx=_mx(d["stock_value"]), growth=round((d["ca"] - d["ca_prev"]) / d["ca_prev"] * 100) if d["ca_prev"] else None,
             ageing=[(k, d["ageing_c"][k], d["ageing_s"][k], round(d["ageing_c"][k] / amax * 100), round(d["ageing_s"][k] / amax * 100))
                     for k in d["ageing_c"]],
             vat_due=d["taxes"]["SALE"]["v"] - d["taxes"]["PURCHASE"]["v"], years=range(year - 3, year + 2))
    return render(request, "business/dashboard.html", d)


# ─── Paramétrage ────────────────────────────────────────────────────────────
NUM_GROUPS = [("Numérotation · référentiels", ["client", "fsseur", "commercial", "banque", "caisse", "article", "emballage", "magasin"]),
              ("Numérotation · documents", ["demande", "devis", "commande", "livraison", "retour", "facture", "avoir", "contrat"]),
              ("Numérotation · trésorerie", ["depense", "recette", "transfert", "regclt", "regfss", "recu", "virement"])]


@require_priv("BUSINESS.parametrage.read")
def settings_view(request):
    c = request.company
    s = settings_for(c)
    can_edit = request.user.has_priv("BUSINESS.parametrage.edit")
    nums = {k: numbering(c, k) for k, *_ in M.NUMBERING_KEYS}
    errors = {}
    if request.method == "POST" and can_edit:
        form = BizSettingsForm(request.POST, instance=s)
        P = request.POST
        updates = []
        for k, n in nums.items():
            fmt, mode = (P.get(f"fmt_{k}") or "").strip(), P.get(f"mode_{k}") or n.mode
            try:
                size = int(P.get(f"size_{k}") or n.size)
                last = int(P.get(f"last_{k}") or 0)
            except ValueError:
                errors[k] = "Nombre invalide"
                continue
            if "%n" not in fmt:
                errors[k] = "Le format doit contenir %n"
            elif not 1 <= size <= 10:
                errors[k] = "Taille entre 1 et 10"
            elif last < last_number(c, k):
                errors[k] = msg("NUMBER_BELOW", n=last_number(c, k))
            updates.append((n, fmt, mode, size, last))
        if form.is_valid() and not errors:
            with transaction.atomic():
                obj = form.save(commit=False)
                obj.version += 1
                obj.save()
                for n, fmt, mode, size, last in updates:
                    if (n.format, n.mode, n.size) != (fmt, mode, size):
                        n.format, n.mode, n.size = fmt, mode, size
                        n.save()
                    if last != last_number(c, n.key):
                        set_last_number(c, n.key, last)
                M.BizSettingsVersion.objects.create(settings=obj, user=request.user,
                                                    data={k: str(v) for k, v in model_to_dict(obj).items()})
                from apps.business.documents import archive_documents
                archive_documents(c)
                biz_emit("parametrage", "edit", obj=obj, label="Paramétrage commercial modifié",
                         diff={k: str(form.cleaned_data.get(k)) for k in form.changed_data})
            messages.success(request, "Paramètres enregistrés", extra_tags="check")
            return redirect("business:settings")
        messages.error(request, "Vérifiez les champs signalés", extra_tags="x")
    else:
        form = BizSettingsForm(instance=s)
    groups = [{"title": t, "rows": [{"key": k, "label": M.NUMBERING_LABEL[k], "n": nums[k], "last": last_number(c, k),
                                     "preview": preview_number(c, k), "err": errors.get(k, "")} for k in keys]} for t, keys in NUM_GROUPS]
    return render(request, "business/settings.html", {"form": form, "can_edit": can_edit, "groups": groups,
                                                      "modes": [("MANUAL", "Manuel"), ("AUTO", "Automatique"), ("SEMI", "Semi-automatique")]})


# ─── Point de vente ─────────────────────────────────────────────────────────
@require_priv("BUSINESS.point_de_vente.sell")
def pos(request):
    c, u = request.company, request.user
    from apps.business.pos_recovery import desks as authorized_desks,draft_for
    desks = authorized_desks(c,u)
    desk = next((t for t in desks if str(t.pk) == (request.GET.get("caisse") or request.session.get("biz_desk"))), desks[0] if desks else None)
    if desk is not None:
        request.session["biz_desk"] = str(desk.pk)
    smap = STK.stock_map(c)
    st = settings_for(c)
    cust = counter_customer(c)
    arts = []
    for a in M.Article.objects.filter(company=c, active=True, recurring=False, sale_price__gt=0).select_related("family", "promotion") \
            .prefetch_related("price_ranges").order_by("family__code", "name"):
        p = unit_price(a, 1, "SALE")
        on, res = smap.get(a.pk, (Decimal(0), Decimal(0)))
        stock = None if not a.stocked else on - res
        arts.append({"a": a, "price": p.unit_price, "rate": p.discount, "stock": stock,
                     "disabled": stock is not None and stock <= 0 and not st.allow_negative_stock,
                     "ranges": [[float(r.min_qty), float(r.max_qty), r.kind, float(r.rate), float(r.price or 0)] for r in a.price_ranges.all()],
                     "promo": float(a.promotion.rate) if a.promotion_id and a.promotion.state() == "ACTIVE" else 0})
    session = M.PosSession.objects.filter(company=c, treasury=desk, date=timezone.localdate()).first() if desk else None
    sales = M.Document.objects.filter(company=c, pos_session=session).select_related("partner").prefetch_related("lines") \
        .order_by("-created_at") if session else []
    families = M.Family.objects.filter(company=c, articles__in=[x["a"] for x in arts]).distinct()
    draft=draft_for(c,u,desk).data if desk else {}
    return render(request, "business/pos.html", {
        "desks": desks, "desk": desk, "arts": arts, "families": families, "session": session, "sales": sales,
        "customers": M.Partner.objects.filter(company=c, role="CUSTOMER", status="ACTIVE").order_by("-counter_customer", "name"),
        "draft": draft, "request_key":draft.get("_request_key",""),
        "counter": cust, "vat": st.vat_rate, "can_credit": u.has_priv("BUSINESS.point_de_vente.credit"),
        "can_close": u.has_priv("BUSINESS.point_de_vente.close_day"), "today": timezone.localdate()})


@require_priv("BUSINESS.point_de_vente.sell")
def pos_sale(request):
    if request.method != "POST":
        raise Http404
    c, P = request.company, request.POST
    desk = Treasury.objects.filter(company=c, kind="CASH", pk=uid(P.get("desk"))).first()
    partner = M.Partner.objects.filter(company=c, role="CUSTOMER", pk=uid(P.get("customer"))).first() or counter_customer(c)
    mode = P.get("mode") if P.get("mode") in ("CASH", "PARTIAL", "CREDIT") else "CASH"
    if mode != "CASH" and not request.user.has_priv("BUSINESS.point_de_vente.credit"):
        raise PermissionDenied
    received = int("".join(ch for ch in P.get("received", "") if ch.isdigit()) or 0)
    try:
        key=P.get('_request_key','')
        if not key:raise BusinessError('PAY_REQUEST_REUSED')
        if len(P.getlist('ref'))!=len(P.getlist('qty')) or len(P.getlist('ref'))>100:raise BusinessError('POS_EMPTY')
        cart = [(r, D(q)) for r, q in zip(P.getlist("ref"), P.getlist("qty")) if r and D(q) > 0]
        doc, change = SUB.pos_sale(c, request.user, desk, partner, cart, mode, received=received, delivery=P.get("delivery") == "on",
                                   transport=int("".join(ch for ch in P.get("transport", "") if ch.isdigit()) or 0),request_key=key)
    except BusinessError as e:
        return fail(request, e.message, reverse("business:pos"))
    text = f"Vente {doc.number} · {money(doc.total_ttc)} XAF" + (f" · monnaie {money(change)} XAF" if change else "")
    messages.success(request, text, extra_tags="check")
    return done(request, reverse("business:pos") + f"?ticket={doc.pk}")


@require_priv("BUSINESS.point_de_vente.close_day")
def pos_close(request):
    if request.method != "POST":
        raise Http404
    desk = Treasury.objects.filter(company=request.company, kind="CASH", pk=uid(request.POST.get("desk"))).first()
    if desk is None:
        return fail(request, msg("PAY_TREASURY"), reverse("business:pos"))
    s = SUB.close_day(request.company, request.user, desk)
    return done(request, reverse("business:pos"), f"Journée close · {s.sales_count} vente(s) · {money(s.sales_total)} XAF · encaissé "
                                                  f"{money(s.cash_total)} · crédit {money(s.credit_total)}. Faites le billetage puis "
                                                  "versez les fonds (Opérations diverses › Transferts).", "lock")


def ticket(request, pk):
    if not (request.user.has_priv("BUSINESS.point_de_vente.sell") or request.user.has_priv("BUSINESS.ventes.read")):
        raise PermissionDenied
    d = M.Document.objects.filter(company=request.company, pk=uid(pk)).first()
    if d is None:
        raise Http404
    return render(request, "business/ticket.html", {"d": d, "lines": d.lines.all(), "company": request.company})


# ─── Stock : entrée, sortie, transformation, inventaire physique ───────────
def _sheet(request, url):
    if not is_fetch(request) and request.method != "POST":
        return redirect(reverse("biz-inventaire-list") + "?open=" + url)
    return None


def _items(c, packaging=True):
    out = [(f"a:{a.pk}", f"{a.ref} · {a.name}") for a in M.Article.objects.filter(company=c, active=True).exclude(kind="SERVICE")]
    if packaging:
        out += [(f"p:{p.pk}", f"Emballage · {p.ref} · {p.name}") for p in M.Packaging.objects.filter(company=c, active=True)]
    return out


class _Posted(dict):
    """Valeurs déjà saisies, vides par défaut (réaffichage d'un formulaire en erreur)."""
    def __missing__(self, key):
        return ""


def operable_warehouses(request):
    """Warehouses this user may move stock in: their branches, and the warehouses they keep or manage."""
    from django.db.models import Q
    from apps.transport.scope import all_branches
    user = request.user
    qs = M.Warehouse.objects.filter(company=request.company, active=True)
    if not all_branches(user):
        qs = qs.filter(Q(branch__in=user.branches.all()) | Q(branch__isnull=True))
    if not user.is_superuser:
        qs = qs.filter(Q(managers__isnull=True, keeper__isnull=True) | Q(managers=user) | Q(keeper=user)).distinct()
    return qs


def _move_ctx(request, mode, **kw):
    c = request.company
    ctx = {"mode": mode, "items": _items(c, packaging=mode != "tr"), "item": "", "lot": None, "cost": "", "err": "", "post": {},
           "warehouses": operable_warehouses(request), "location": settings_for(c).default_location}
    ctx.update(kw)
    ctx["post"] = _Posted(ctx["post"].dict() if hasattr(ctx["post"], "dict") else ctx["post"])
    return ctx


def _item(c, v):
    kind, _, pk = (v or "").partition(":")
    model = M.Article if kind == "a" else M.Packaging if kind == "p" else None
    return model.objects.filter(company=c, pk=uid(pk)).first() if model else None


@require_priv("BUSINESS.inventaire.entry")
def stock_in(request):
    c = request.company
    r = _sheet(request, request.get_full_path())
    if r:
        return r
    err = ""
    if request.method == "POST":
        P = request.POST
        item = _item(c, P.get("item"))
        wh = operable_warehouses(request).filter(pk=uid(P.get("warehouse"))).first()
        try:
            if item is None or wh is None:
                raise BusinessError("REQUIRED")
            exp = date.fromisoformat(P["expiry"]) if P.get("expiry") else None
            STK.manual_entry(c, request.user, item, wh, D(P.get("qty")), D(P.get("cost")), P.get("location", ""), exp, P.get("reason", ""),
                             same_lot=None if P.get("same_lot") == "auto" else P.get("same_lot") == "same")
        except (BusinessError, ValueError) as e:
            err = getattr(e, "message", "Valeur invalide")
        else:
            return done(request, reverse("biz-inventaire-list"), f"Entrée en stock · {D(P.get('qty')):g} × {item.ref}", "down")
    a = M.Article.objects.filter(company=c, pk=uid(request.GET.get("article"))).first()
    return render(request, "business/stock_move.html", _move_ctx(request, "in", item=f"a:{a.pk}" if a else "",
                                                                 cost=a.purchase_price if a else "", err=err, post=request.POST),
                  status=422 if err else 200)


@require_priv("BUSINESS.inventaire.exit")
def stock_out(request):
    c = request.company
    r = _sheet(request, request.get_full_path())
    if r:
        return r
    err = ""
    allowed = operable_warehouses(request)
    lot = M.StockLot.objects.filter(company=c, warehouse__in=allowed,
                                    pk=uid(request.GET.get("lot") or request.POST.get("lot"))).select_related("warehouse").first()
    if request.method == "POST":
        P = request.POST
        item = lot.item if lot else _item(c, P.get("item"))
        wh = operable_warehouses(request).filter(pk=uid(P.get("warehouse"))).first()
        if lot and lot.state == "EXPIRED" and not request.user.has_priv("BUSINESS.inventaire.expired"):
            raise PermissionDenied
        try:
            # Without a chosen warehouse the exit would draw from any warehouse, including other branches'.
            if item is None or (lot is None and wh is None
                                and allowed.count() != M.Warehouse.objects.filter(company=c, active=True).count()):
                raise BusinessError("REQUIRED")
            STK.manual_exit(c, request.user, item, D(P.get("qty")), warehouse=wh, lot=lot, reason=P.get("reason", ""))
        except BusinessError as e:
            err = e.message
        else:
            return done(request, reverse("biz-inventaire-list"), f"Sortie de stock · {D(P.get('qty')):g} × {item.ref}", "up")
    return render(request, "business/stock_move.html", _move_ctx(request, "out", lot=lot, err=err, post=request.POST),
                  status=422 if err else 200)


@require_priv("BUSINESS.inventaire.transform")
def stock_transform(request):
    c = request.company
    r = _sheet(request, request.get_full_path())
    if r:
        return r
    err = ""
    if request.method == "POST":
        P = request.POST
        a, b = _item(c, P.get("from_item")), _item(c, P.get("to_item"))
        wh = operable_warehouses(request).filter(pk=uid(P.get("warehouse"))).first()
        try:
            if not isinstance(a, M.Article) or not isinstance(b, M.Article) or wh is None:
                raise BusinessError("TRANSFORM_SAME")
            t = STK.transform(c, request.user, wh, a, D(P.get("from_qty")), b, D(P.get("to_qty")), P.get("location", ""))
        except BusinessError as e:
            err = e.message
        else:
            return done(request, reverse("biz-inventaire-list"), f"Transformation {t.reference} enregistrée", "refresh")
    return render(request, "business/stock_move.html", _move_ctx(request, "tr", err=err, post=request.POST), status=422 if err else 200)


@require_priv("BUSINESS.inventaire.count")
def stock_count(request):
    c = request.company
    r = _sheet(request, request.get_full_path())
    if r:
        return r
    allowed = operable_warehouses(request)
    wh = allowed.filter(pk=uid(request.GET.get("magasin") or request.POST.get("warehouse"))).first()
    lots = M.StockLot.objects.filter(company=c, qty_on_hand__gt=0, warehouse__in=allowed).select_related("warehouse", "article", "packaging") \
        .order_by("warehouse__code", "location")
    if wh:
        lots = lots.filter(warehouse=wh)
    if request.method == "POST":
        try:
            counted = {k[4:]: D(v) for k, v in request.POST.items() if k.startswith("lot_") and v.strip() != ""}
            number, n = STK.post_count(c, request.user, counted, wh)
        except BusinessError as e:
            return fail(request, e.message, reverse("biz-inventaire-list"), status=422)
        return done(request, reverse("biz-inventaire-list"), f"{n} écart(s) régularisé(s) · {number}" if n else "Aucun écart", "check")
    return render(request, "business/stock_count.html", {"lots": lots, "wh": wh,
                                                         "warehouses": allowed})


# ─── Statistiques ───────────────────────────────────────────────────────────
def _d(v, default):
    try:
        return date.fromisoformat(v) if v else default
    except ValueError:
        return default


FILTERS = {
    "partenaires": [("type", "État", [("client", "Relevé client"), ("fsseur", "Relevé fournisseur"), ("commercial", "Relevé commercial")]),
                    ("tiers", "Tiers", None)],
    "tresorerie": [("tresor", "Banque ou caisse", None)],
    "articles": [("type", "État", [("liste", "Liste des articles"), ("prix", "Fiche de prix"), ("emb", "Liste des emballages")]),
                 ("famille", "Famille", None)],
    "stock": [("type", "État", [("inv", "Inventaire valorisé"), ("histo", "Historique des mouvements")]), ("magasin", "Magasin", None)],
    "achats": [("type", "État", [("etat", "État des achats (par fournisseur)"), ("liste", "Liste des factures"),
                                 ("analyse", "Analyse par article")]),
               ("statut", "Factures", [("", "Toutes"), ("regl", "Réglées"), ("nonregl", "Non réglées")])],
    "ventes": [("type", "État", [("etat", "État des ventes (par client)"), ("liste", "Liste des factures"),
                                 ("analyse", "Analyse par article (marge)")]),
               ("statut", "Factures", [("", "Toutes"), ("regl", "Réglées"), ("nonregl", "Non réglées")])],
    "reglements": [("sens", "État", [("vente", "Règlements clients"), ("achat", "Règlements fournisseurs")]),
                   ("mode", "Mode", [("", "Tous")] + M.PAY_MODES)],
    "od": [("kind", "Type", [("", "Tous")] + M.OP_KINDS)],
}
NO_DATES = ("articles",)


@login_required  # droits vérifiés par état, dans la vue
def report(request, key):
    titles = {k: (t, d) for k, t, d in R.REPORTS}
    if key not in titles:
        raise Http404
    u = request.user
    if not (u.has_priv("BUSINESS.statistiques.read") and u.has_priv(f"BUSINESS.statistiques.{key}")):
        raise PermissionDenied("Vous n'avez pas le droit d'accéder à cet état.")
    c, G = request.company, request.GET
    today = timezone.localdate()
    p = {"du": _d(G.get("du"), date(today.year, 1, 1)), "au": _d(G.get("au"), today)}
    for k, _l, _o in FILTERS[key]:
        p[k] = G.get(k, "")
    if key == "partenaires" and G.get("tiers"):
        p["partner"] = M.Partner.objects.filter(company=c, pk=uid(G["tiers"])).first()
    if key == "tresorerie":
        p["treasury"] = Treasury.objects.filter(company=c, pk=uid(G.get("tresor"))).first()
    if key == "stock" and G.get("magasin"):
        p["warehouse"] = M.Warehouse.objects.filter(company=c, pk=uid(G["magasin"])).first()
    data, error = None, ""
    if G.get("go") or G.get("fmt"):
        if p["au"] < p["du"]:
            error = "La date de fin précède la date de début."
        elif key == "tresorerie" and p.get("treasury") is None:
            error = "Choisissez la banque ou la caisse."
        else:
            data = R.BUILDERS[key](c, p)
    if data and G.get("fmt") == "csv":
        if not u.has_priv("BUSINESS.statistiques.export"):
            raise PermissionDenied
        biz_emit("statistiques", "export", label=f"Export {titles[key][0]}")
        resp = HttpResponse(content_type="text/csv; charset=utf-8")
        resp["Content-Disposition"] = f'attachment; filename="{key}-{p["du"]:%Y%m%d}-{p["au"]:%Y%m%d}.csv"'
        resp.write("﻿")
        w = csv.writer(resp, delimiter=";")
        head, rows = data["csv"]
        w.writerow(head)
        w.writerows(rows)
        return resp
    opts = {}
    if key == "partenaires":
        role = "SUPPLIER" if p["type"] == "fsseur" else "CUSTOMER"
        opts["tiers"] = [("", "Tous")] + [(str(x.pk), f"{x.code} · {x.name}") for x in
                                         M.Partner.objects.filter(company=c, role=role, status="ACTIVE").order_by("name")]
    if key == "tresorerie":
        opts["tresor"] = [(str(t.pk), f"{t.code} · {t.label}") for t in Treasury.objects.filter(company=c, active=True).order_by("kind", "code")]
    if key == "articles":
        opts["famille"] = [("", "Toutes")] + [(f.code, f.name) for f in M.Family.objects.filter(company=c)]
    if key == "stock":
        opts["magasin"] = [("", "Tous")] + [(str(w.pk), f"{w.code} · {w.name}") for w in M.Warehouse.objects.filter(company=c)]
    filters = [{"k": k, "label": l, "options": o if o is not None else opts.get(k, []), "value": p.get(k, "")}
               for k, l, o in FILTERS[key]]
    return render(request, "business/report.html", {"key": key, "title": titles[key][0], "p": p, "data": data, "error": error,
                                                    "filters": filters, "dates": key not in NO_DATES, "today": today})
