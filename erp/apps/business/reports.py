"""G-Business — statistiques (§14.2) et tableau de bord (§14.1).

Chaque état renvoie {title, subtitle, meta, tables:[{title?, columns, right, rows, foot}], csv} ; une ligne
est une liste de cellules, {"gh": titre} ou {"st": cellules} (sous-total). Documents annulés exclus."""
from collections import defaultdict
from datetime import timedelta
from decimal import Decimal

from django.db.models import Q, Sum
from django.utils import timezone

from apps.business import documents as DOC
from apps.business import stock as STK
from apps.business.models import (Article, Document, DocumentLine, Operation, Packaging, Partner, SalesRep, Settlement,
                                  StockLot, StockMove, Warehouse, PAY_MODES)
from apps.business.services import money

REPORTS = [("partenaires", "Partenaires", "Relevés de compte clients, fournisseurs et commerciaux."),
           ("tresorerie", "Trésorerie", "Relevé d'une banque ou d'une caisse."),
           ("articles", "Articles", "Catalogue, prix et gammes de prix."),
           ("stock", "Stock", "Inventaire valorisé et historique."),
           ("achats", "Achats", "Achats par fournisseur, facture ou article."),
           ("ventes", "Ventes", "Ventes par client, facture ou article, avec marge."),
           ("reglements", "Règlements", "Encaissements et décaissements par mode."),
           ("od", "Opérations diverses", "Dépenses, recettes et transferts par nature.")]
MODE = dict(PAY_MODES + [("OFFSET", "Compensation")])


def _r(title, sub):
    return {"title": title, "subtitle": sub, "meta": [], "tables": [], "csv": ([], [])}


def per(p):
    return f"du {p['du']:%d/%m/%Y} au {p['au']:%d/%m/%Y}"


def q(v):
    return STK._q(v)


# ─── Partenaires ────────────────────────────────────────────────────────────
def ledger(partner, d1, d2):
    """Mouvements du compte d'un tiers (débit = augmente ce qu'il doit / ce que nous devons)."""
    direction = "SALE" if partner.role == "CUSTOMER" else "PURCHASE"
    rows = []
    docs = Document.objects.filter(partner=partner, direction=direction, kind__in=["INVOICE", "CREDIT_NOTE"], date__range=(d1, d2),
                                   is_deleted=False).exclude(status="CANCELLED")
    for d in docs:
        if d.kind == "INVOICE":
            rows.append((d.date, d.number, f"Facture {d.number}", d.total_ttc, 0))
            if d.advance:
                rows.append((d.date, d.number, f"Avance sur {d.number}", 0, d.advance))
        else:
            rows.append((d.date, d.number, f"Avoir {d.number}", 0, d.total_ttc))
    for s in Settlement.objects.filter(partner=partner, direction=direction, date__range=(d1, d2), is_deleted=False) \
            .exclude(status="CANCELLED").exclude(kind="OFFSET"):
        if s.kind == "REFUND":
            rows.append((s.date, s.number, f"Remboursement {MODE.get(s.mode, s.mode).lower()} {s.number}", s.amount, 0))
        else:
            rows.append((s.date, s.number, f"Règlement {MODE.get(s.mode, s.mode).lower()} {s.number}", 0, s.amount + s.withholding))
    for o in partner.operations.filter(status="VALIDATED", date__range=(d1, d2), is_deleted=False):
        rows.append((o.date, o.number, o.label, o.amount if o.side == "INCREASE" else 0, o.amount if o.side == "DECREASE" else 0))
    return sorted(rows, key=lambda r: (r[0], r[1]))


def partenaires(company, p):
    kind = p.get("type") or "client"
    d1, d2 = p["du"], p["au"]
    if kind == "commercial":
        cols = ["Commercial", "Clients", "Factures", "CA HT", "Encaissé", "Créances"]
        rows, csv = [], []
        for rep in SalesRep.objects.filter(company=company).order_by("last_name"):
            custs = list(rep.customers.all())
            inv = Document.objects.filter(partner__in=custs, kind="INVOICE", date__range=(d1, d2)).exclude(status="CANCELLED")
            ca = inv.aggregate(s=Sum("net_ht"))["s"] or 0
            paid = Settlement.objects.filter(partner__in=custs, direction="SALE", date__range=(d1, d2)).exclude(status="CANCELLED") \
                .exclude(kind__in=["OFFSET", "REFUND"]).aggregate(s=Sum("amount"))["s"] or 0
            rec = sum(DOC.partner_balance(c) for c in custs)
            row = [str(rep), len(custs), inv.count(), ca, paid, rec]
            rows.append(row)
            csv.append(row)
        r = _r("Relevé des commerciaux", per(p))
        r["tables"] = [{"columns": cols, "right": [1, 2, 3, 4, 5], "rows": rows,
                        "foot": ["Total", sum(x[1] for x in rows), sum(x[2] for x in rows), sum(x[3] for x in rows),
                                 sum(x[4] for x in rows), sum(x[5] for x in rows)]}]
        r["csv"] = (cols, csv)
        return r
    role = "CUSTOMER" if kind == "client" else "SUPPLIER"
    who = "client" if role == "CUSTOMER" else "fournisseur"
    one = p.get("partner")
    if one is not None:
        opening = DOC.partner_balance(one, until=d1 - timedelta(days=1))
        run, rows, csv, td, tc = opening, [], [], 0, 0
        rows.append(["", "", "Solde antérieur", "", "", run])
        for dt, piece, lab, deb, cre in ledger(one, d1, d2):
            run += deb - cre
            td, tc = td + deb, tc + cre
            rows.append([dt.strftime("%d/%m/%Y"), piece, lab, deb, cre, run])
            csv.append([dt.isoformat(), piece, lab, deb, cre, run])
        r = _r(f"Relevé {who} · {one.name}", f"{one.code} · {per(p)}")
        r["meta"] = [("Solde antérieur", money(opening)), ("Débit", money(td)), ("Crédit", money(tc)), ("Solde final", money(run))]
        cols = ["Date", "Pièce", "Libellé", "Débit", "Crédit", "Solde"]
        r["tables"] = [{"columns": cols, "right": [3, 4, 5], "rows": rows, "foot": ["Total", "", f"{len(rows) - 1} mouvement(s)", td, tc, run]}]
        r["csv"] = (cols, csv)
        return r
    cols = ["Code", "Tiers", "Solde d'ouverture", "Débit", "Crédit", "Solde"]
    rows, T = [], [0, 0, 0, 0]
    for pt in Partner.objects.filter(company=company, role=role, status="ACTIVE").order_by("name"):
        o = DOC.partner_balance(pt, until=d1 - timedelta(days=1))
        mv = ledger(pt, d1, d2)
        deb, cre = sum(x[3] for x in mv), sum(x[4] for x in mv)
        if not (o or deb or cre):
            continue
        row = [pt.code, pt.name, o, deb, cre, o + deb - cre]
        rows.append(row)
        for i in range(4):
            T[i] += row[2 + i]
    r = _r(f"Balance {who}s", per(p))
    r["meta"] = [("Tiers", len(rows)), ("Débit", money(T[1])), ("Crédit", money(T[2])), ("Solde", money(T[3]))]
    r["tables"] = [{"columns": cols, "right": [2, 3, 4, 5], "rows": rows, "foot": ["Total", "", *T]}]
    r["csv"] = (cols, rows)
    return r


# ─── Trésorerie ─────────────────────────────────────────────────────────────
def tresorerie(company, p):
    from apps.treasury.models import Operation as TOp, Payment
    from apps.treasury.services import balance
    t = p.get("treasury")
    if t is None:
        return None
    d1, d2 = p["du"], p["au"]

    def flows(a, b):
        out = []
        ops = TOp.objects.filter(company=company, status="VALIDATED", date__range=(a, b)).exclude(source="REVERSAL") \
            .filter(Q(treasury=t) | Q(counter_treasury=t))
        for o in ops:
            if o.kind == "TRANSFER":
                inflow = o.counter_treasury_id == t.pk
                out.append((o.date, o.number, o.label, o.amount if inflow else 0, 0 if inflow else o.amount))
            else:
                out.append((o.date, o.number, o.label, o.amount if o.kind == "RECEIPT" else 0, o.amount if o.kind == "EXPENSE" else 0))
        pays = Payment.objects.filter(treasury=t, at__date__range=(a, b))
        by_day = defaultdict(int)
        for pm in pays:
            by_day[timezone.localtime(pm.at).date()] += pm.amount
        for d, amt in by_day.items():
            out.append((d, "G-Booking", "Encaissements billetterie, bagages et colis", amt, 0))
        return sorted(out, key=lambda x: (x[0], x[1]))
    before = sum(i - o for _d, _n, _l, i, o in flows(d1.replace(year=1990, month=1, day=1), d1 - timedelta(days=1))) + (t.opening_balance or 0)
    run, rows, csv, ti, to = before, [["", "", "Solde d'ouverture", "", "", before]], [], 0, 0
    for d, n, lab, i, o in flows(d1, d2):
        run += i - o
        ti, to = ti + i, to + o
        rows.append([d.strftime("%d/%m/%Y"), n, lab, i, o, run])
        csv.append([d.isoformat(), n, lab, i, o, run])
    r = _r(f"Relevé · {t.code} · {t.label}", per(p))
    r["meta"] = [("Solde d'ouverture", money(before)), ("Entrées", money(ti)), ("Sorties", money(to)), ("Solde final", money(run))]
    if d2 >= timezone.localdate():
        r["meta"].append(("Solde actuel", money(balance(t))))
    cols = ["Date", "Pièce", "Libellé", "Entrée", "Sortie", "Solde"]
    r["tables"] = [{"columns": cols, "right": [3, 4, 5], "rows": rows, "foot": ["Total", "", "", ti, to, run]}]
    r["csv"] = (cols, csv)
    return r


# ─── Articles et stock ──────────────────────────────────────────────────────
def articles(company, p):
    kind, fam = p.get("type") or "liste", p.get("famille") or ""
    if kind == "emb":
        cols = ["Réf.", "Emballage", "Type", "Stock", "Consignés", "Prix", "Valeur"]
        rows = []
        for e in Packaging.objects.filter(company=company, active=True):
            st = STK.on_hand(company, e)
            rows.append([e.ref, e.name, e.get_kind_display(), q(st), q(STK.consigned(company, e)), round(e.deposit_price),
                         round(st * e.deposit_price)])
        r = _r("Liste des emballages", f"{len(rows)} emballage(s)")
        r["tables"] = [{"columns": cols, "right": [3, 4, 5, 6], "rows": rows, "foot": ["Total", "", "", "", "", "", sum(x[6] for x in rows)]}]
        r["csv"] = (cols, rows)
        return r
    qs = Article.objects.filter(company=company, active=True).select_related("family", "unit").prefetch_related("price_ranges")
    if fam:
        qs = qs.filter(family__code=fam)
    smap = STK.stock_map(company)
    if kind == "prix":
        cols = ["Réf.", "Article", "Achat", "Vente", "Min", "Max", "Marge", "Taux de marque", "Gamme de prix"]
        rows = []
        for a in qs:
            m = a.sale_price - a.purchase_price
            rate = f"{m / a.sale_price * 100:.1f} %".replace(".", ",") if a.sale_price else "—"
            rg = " ; ".join(f"{q(x.min_qty)}–{q(x.max_qty)} : " + (f"{money(x.price)} XAF" if x.kind == "FIXED_PRICE" else f"−{x.rate:g} %")
                            for x in a.price_ranges.all())
            rows.append([a.ref, a.name, round(a.purchase_price), round(a.sale_price), round(a.min_price or 0), round(a.max_price or 0),
                         round(m), rate, rg or "—"])
        r = _r("Fiche de prix", f"{len(rows)} article(s)")
        r["tables"] = [{"columns": cols, "right": [2, 3, 4, 5, 6, 7], "rows": rows, "foot": None}]
        r["csv"] = (cols, rows)
        return r
    cols = ["Réf.", "Article", "Famille", "Type", "Stock", "Réservé", "Prix de vente", "Valeur stock"]
    rows = []
    val = defaultdict(Decimal)
    for l in StockLot.objects.filter(company=company, article__isnull=False, qty_on_hand__gt=0):
        val[l.article_id] += l.qty_on_hand * l.unit_cost
    for a in qs:
        on, res = smap.get(a.pk, (Decimal(0), Decimal(0)))
        rows.append([a.ref, a.name, a.family.code if a.family_id else "—", a.get_kind_display(), "" if not a.stocked else q(on),
                     "" if not a.stocked else q(res), round(a.sale_price), round(val.get(a.pk, 0))])
    r = _r("Liste des articles", f"{len(rows)} article(s)" + (f" · famille {fam}" if fam else ""))
    r["tables"] = [{"columns": cols, "right": [4, 5, 6, 7], "rows": rows, "foot": ["Total", "", "", "", "", "", "", sum(x[7] for x in rows)]}]
    r["csv"] = (cols, rows)
    return r


def stock(company, p):
    kind, wh = p.get("type") or "inv", p.get("warehouse")
    if kind == "histo":
        qs = StockMove.objects.filter(company=company, date__range=(p["du"], p["au"])).select_related(
            "lot__article", "lot__packaging", "lot__warehouse").order_by("date", "created_at")
        if wh:
            qs = qs.filter(lot__warehouse=wh)
        cols = ["Date", "Réf.", "Article", "Magasin", "Origine", "Pièce", "Initial", "Entrée", "Sortie", "Final", "Coût", "Marge"]
        rows = [[m.date.strftime("%d/%m/%Y"), m.lot.item.ref, m.lot.item.name, m.lot.warehouse.code, m.get_origin_display(), m.reference,
                 q(m.stock_before), q(m.qty) if m.direction == "IN" else "", q(m.qty) if m.direction == "OUT" else "", q(m.stock_after),
                 round(m.unit_cost), m.margin] for m in qs]
        r = _r("Historique des mouvements", per(p) + (f" · {wh.code}" if wh else ""))
        r["meta"] = [("Mouvements", len(rows)), ("Marge des ventes", money(sum(x[11] for x in rows)))]
        r["tables"] = [{"columns": cols, "right": [6, 7, 8, 9, 10, 11], "rows": rows, "foot": None}]
        r["csv"] = (cols, rows)
        r["landscape"] = True
        return r
    lots = StockLot.objects.filter(company=company, qty_on_hand__gt=0).select_related("article", "packaging", "warehouse")
    if wh:
        lots = lots.filter(warehouse=wh)
    agg = defaultdict(lambda: [Decimal(0), Decimal(0), None])
    for l in lots:
        k = (l.warehouse.code, l.item.ref, l.item.name)
        a = agg[k]
        a[0] += l.qty_on_hand
        a[1] += l.qty_on_hand * l.unit_cost
        a[2] = l.item
    cols = ["Magasin", "Réf.", "Article", "Quantité", "Coût moyen", "Valeur", "Seuil", "État"]
    rows = []
    for (w, ref, name), (qt, v, item) in sorted(agg.items()):
        alert = item.alert_qty
        rows.append([w, ref, name, q(qt), round(v / qt) if qt else 0, round(v), q(alert),
                     "Rupture" if qt <= 0 else "Alerte" if qt <= alert else "En stock"])
    r = _r("Inventaire valorisé", f"au {timezone.localdate():%d/%m/%Y}" + (f" · {wh.code}" if wh else ""))
    r["meta"] = [("Lignes", len(rows)), ("Valeur totale", money(sum(x[5] for x in rows)))]
    r["tables"] = [{"columns": cols, "right": [3, 4, 5, 6], "rows": rows, "foot": ["Total", "", "", "", "", sum(x[5] for x in rows), "", ""]}]
    r["csv"] = (cols, rows)
    return r


# ─── Achats et ventes ───────────────────────────────────────────────────────
def _invoices(company, direction, p):
    qs = Document.objects.filter(company=company, direction=direction, kind="INVOICE", date__range=(p["du"], p["au"])) \
        .exclude(status="CANCELLED").select_related("partner")
    st = p.get("statut") or ""
    if st == "regl":
        qs = qs.filter(status="PAID")
    elif st == "nonregl":
        qs = qs.exclude(status="PAID")
    return qs.order_by("date", "number")


def commercial(company, p, direction):
    kind = p.get("type") or "etat"
    who = "client" if direction == "SALE" else "fournisseur"
    title = "ventes" if direction == "SALE" else "achats"
    invs = list(_invoices(company, direction, p))
    cns = Document.objects.filter(company=company, direction=direction, kind="CREDIT_NOTE", date__range=(p["du"], p["au"])) \
        .exclude(status="CANCELLED")
    if kind == "liste":
        cols = ["Facture", "Date", who.title(), "HT", "TVA", "Précompte", "TTC", "Payé", "Reste", "Statut"]
        rows = [[d.number, d.date.strftime("%d/%m/%Y"), d.partner.name, d.net_ht, d.vat_amount, d.precompte_amount, d.total_ttc,
                 d.paid_amount, d.rest, d.status_label()] for d in invs]
        r = _r(f"Liste des factures ({title})", per(p))
        T = [sum(x[i] for x in rows) for i in range(3, 9)]
        r["meta"] = [("Factures", len(rows)), ("HT", money(T[0])), ("TTC", money(T[3])), ("Reste dû", money(T[5]))]
        r["tables"] = [{"columns": cols, "right": [3, 4, 5, 6, 7, 8], "rows": rows, "foot": ["Total", "", "", *T, ""]}]
        r["csv"] = (cols, rows)
        r["landscape"] = True
        return r
    if kind == "analyse":
        # chiffre HT par article (remises globales réparties au prorata), coût des sorties, marge
        agg = defaultdict(lambda: [Decimal(0), Decimal(0), Decimal(0), ""])
        for d in invs:
            ratio = Decimal(d.net_ht) / Decimal(d.gross) if d.gross else Decimal(1)
            for l in d.lines.select_related("article", "packaging"):
                ref = l.item.ref if l.item else "—"
                a = agg[ref]
                a[0] += l.qty
                a[1] += Decimal(l.line_total) * ratio
                a[3] = l.label if not l.item else l.item.name
        if direction == "SALE":
            for m in StockMove.objects.filter(company=company, direction="OUT", origin__in=["DELIVERY", "DIRECT_INVOICE", "POS"],
                                              date__range=(p["du"], p["au"])).select_related("lot__article", "lot__packaging"):
                agg[m.lot.item.ref][2] += m.qty * m.unit_cost
        cols = ["Réf.", "Article", "Quantité", "CA HT" if direction == "SALE" else "Achats HT"] + \
            (["Coût", "Marge", "Taux de marge"] if direction == "SALE" else [])
        rows = []
        for ref, (qt, ht, cost, name) in sorted(agg.items(), key=lambda x: -x[1][1]):
            row = [ref, name, q(qt), round(ht)]
            if direction == "SALE":
                mg = ht - cost
                row += [round(cost), round(mg), f"{mg / ht * 100:.1f} %".replace(".", ",") if ht else "—"]
            rows.append(row)
        r = _r(f"Analyse des {title} par article", per(p))
        tot = sum(x[3] for x in rows)
        r["meta"] = [("Articles", len(rows)), ("Total HT", money(tot))]
        foot = ["Total", "", "", tot]
        if direction == "SALE":
            tm = sum(x[5] for x in rows)
            r["meta"] += [("Marge", money(tm)), ("Taux", f"{tm / tot * 100:.1f} %".replace(".", ",") if tot else "—")]
            foot += [sum(x[4] for x in rows), tm, ""]
        r["tables"] = [{"columns": cols, "right": list(range(2, len(cols))), "rows": rows, "foot": foot}]
        r["csv"] = (cols, rows)
        return r
    by = defaultdict(lambda: [0, 0, 0, 0, 0, 0])
    for d in invs:
        b = by[(d.partner.code, d.partner.name)]
        b[0] += 1
        b[1] += d.net_ht
        b[2] += d.vat_amount
        b[3] += d.total_ttc
        b[5] += d.rest
    for c in cns:
        by[(c.partner.code, c.partner.name)][4] += c.total_ttc
    cols = [who.title(), "Désignation", "Factures", "HT", "TVA", "TTC", "Avoirs", "Reste dû"]
    rows = [[k[0], k[1], *v] for k, v in sorted(by.items(), key=lambda x: -x[1][3])]
    r = _r(f"État des {title} par {who}", per(p))
    T = [sum(x[i] for x in rows) for i in range(2, 8)]
    r["meta"] = [(f"{who.title()}s", len(rows)), ("HT", money(T[1])), ("TTC", money(T[3])), ("Avoirs", money(T[4]))]
    r["tables"] = [{"columns": cols, "right": [2, 3, 4, 5, 6, 7], "rows": rows, "foot": ["Total", "", *T]}]
    r["csv"] = (cols, rows)
    return r


def ventes(company, p):
    return commercial(company, p, "SALE")


def achats(company, p):
    return commercial(company, p, "PURCHASE")


def reglements(company, p):
    direction = "PURCHASE" if p.get("sens") == "achat" else "SALE"
    qs = Settlement.objects.filter(company=company, direction=direction, date__range=(p["du"], p["au"])).select_related(
        "partner", "treasury").order_by("date")
    if p.get("mode"):
        qs = qs.filter(mode=p["mode"])
    cols = ["Date", "Pièce", "Tiers", "Mode", "Trésorerie", "Montant", "Retenue", "Statut"]
    rows = [[s.date.strftime("%d/%m/%Y"), s.number, s.partner.name, MODE.get(s.mode, s.mode), s.treasury.code if s.treasury_id else "—",
             s.amount, s.withholding, s.get_status_display()] for s in qs]
    by = defaultdict(int)
    for s in qs:
        if s.status != "CANCELLED":
            by[(MODE.get(s.mode, s.mode), s.get_status_display())] += s.amount
    r = _r("Règlements clients" if direction == "SALE" else "Règlements fournisseurs", per(p))
    live = [x for x, s in zip(rows, qs) if s.status != "CANCELLED"]
    r["meta"] = [("Règlements", len(live)), ("Total", money(sum(x[5] for x in live))),
                 ("Encaissé", money(sum(s.amount for s in qs if s.status == "CASHED"))),
                 ("En portefeuille", money(sum(s.amount for s in qs if s.status in ("PORTFOLIO", "REMITTED")))),
                 ("Retenues", money(sum(x[6] for x in live)))]
    r["tables"] = [{"columns": cols, "right": [5, 6], "rows": rows, "foot": ["Total", "", "", "", "", sum(x[5] for x in live),
                                                                         sum(x[6] for x in live), ""]},
                   {"title": "Par mode et statut", "columns": ["Mode", "Statut", "Montant"], "right": [2],
                    "rows": [[k[0], k[1], v] for k, v in sorted(by.items())], "foot": None}]
    r["csv"] = (cols, rows)
    return r


def od(company, p):
    qs = Operation.objects.filter(company=company, status="VALIDATED", date__range=(p["du"], p["au"])).select_related(
        "nature", "treasury", "counter_treasury", "partner").order_by("date")
    if p.get("kind"):
        qs = qs.filter(kind=p["kind"])
    cols = ["Date", "Pièce", "Type", "Nature / contrepartie", "Libellé", "Montant"]
    rows = []
    by = defaultdict(int)
    for o in qs:
        what = (o.nature.label if o.nature_id else o.partner.name if o.partner_id else
                f"{o.treasury.code} → {o.counter_treasury.code}" if o.kind == "TRANSFER" else "—")
        rows.append([o.date.strftime("%d/%m/%Y"), o.number, o.get_kind_display(), what, o.label, o.amount])
        by[(o.get_kind_display(), what)] += o.amount
    r = _r("Opérations diverses", per(p))
    r["meta"] = [("Opérations", len(rows)), ("Total", money(sum(x[5] for x in rows)))]
    r["tables"] = [{"columns": cols, "right": [5], "rows": rows, "foot": ["Total", "", "", "", "", sum(x[5] for x in rows)]},
                   {"title": "Par nature / contrepartie", "columns": ["Type", "Nature", "Montant"], "right": [2],
                    "rows": [[k[0], k[1], v] for k, v in sorted(by.items())], "foot": None}]
    r["csv"] = (cols, rows)
    return r


BUILDERS = {"partenaires": partenaires, "tresorerie": tresorerie, "articles": articles, "stock": stock, "achats": achats,
            "ventes": ventes, "reglements": reglements, "od": od}


# ─── Tableau de bord ────────────────────────────────────────────────────────
def ageing(company, direction, today):
    keys = ['Non échu', '1-30', '31-60', '61-90', '90+']
    buckets = dict.fromkeys(keys, 0)
    buckets['échu'] = 0
    for row in aged_balances(company, direction, today):
        for key, amount in zip(keys, row['buckets']):
            buckets[key] += amount
        if row['document'].due_date < today:
            buckets['échu'] += row['outstanding']
    return buckets


def dashboard(company, year):
    from apps.treasury.models import Treasury
    from apps.treasury.services import balance
    today = timezone.localdate()
    inv = Document.objects.filter(company=company, kind="INVOICE", is_deleted=False).exclude(status="CANCELLED")
    cn = Document.objects.filter(company=company, kind="CREDIT_NOTE", is_deleted=False).exclude(status="CANCELLED")

    def monthly(y):
        out = [0] * 12
        for r in inv.filter(direction="SALE", date__year=y).values("date__month").annotate(s=Sum("net_ht")):
            out[r["date__month"] - 1] += r["s"] or 0
        for r in cn.filter(direction="SALE", date__year=y).values("date__month").annotate(s=Sum("net_ht")):
            out[r["date__month"] - 1] -= r["s"] or 0
        return out
    cur, prev = monthly(year), monthly(year - 1)
    customers = [b for b in (DOC.partner_balance(p) for p in Partner.objects.filter(company=company, role="CUSTOMER")) if b]
    suppliers = [b for b in (DOC.partner_balance(p) for p in Partner.objects.filter(company=company, role="SUPPLIER")) if b]
    treas = [(t, balance(t)) for t in Treasury.objects.filter(company=company, active=True).order_by("kind", "code")]
    taxes = {}
    for direction in ("SALE", "PURCHASE"):
        a = inv.filter(direction=direction, date__year=year).aggregate(v=Sum("vat_amount"), p=Sum("precompte_amount"), e=Sum("excise_amount"))
        taxes[direction] = {k: v or 0 for k, v in a.items()}
    disc = inv.filter(direction="SALE", date__year=year).aggregate(d=Sum("discount_amount"), r=Sum("rebate_amount"),
                                                                   c=Sum("cash_discount_amount"))
    line_disc = sum(round(l.qty * l.unit_price) - l.line_total for l in DocumentLine.objects.filter(
        document__company=company, document__direction="SALE", document__kind="INVOICE", document__date__year=year,
        document__is_deleted=False).exclude(document__status="CANCELLED").exclude(line_discount_rate=0))
    off = cn.filter(direction="SALE", date__year=year, reason="OFF_INVOICE_DISCOUNT").aggregate(s=Sum("net_ht"))["s"] or 0
    smap = STK.stock_map(company)
    alerts = []
    for a in Article.objects.filter(company=company, active=True).exclude(kind="SERVICE").order_by("ref"):
        on = smap.get(a.pk, (Decimal(0), Decimal(0)))[0]
        if on <= a.alert_qty:
            alerts.append({"a": a, "on": q(on), "out": on <= 0})
    overdue = [d for d in inv.filter(direction="SALE").exclude(status="PAID").select_related("partner").order_by("date")
               if d.rest and d.due_date < today][:8]
    return {"year": year, "ca": sum(cur), "ca_prev": sum(prev), "monthly": cur, "monthly_prev": prev,
            "receivables": sum(b for b in customers if b > 0), "debts": sum(b for b in suppliers if b > 0),
            "overdue_total": sum(d.rest for d in inv.filter(direction="SALE").exclude(status="PAID") if d.due_date < today),
            "banks": sum(b for t, b in treas if t.kind != "CASH"), "desks": sum(b for t, b in treas if t.kind == "CASH"),
            "treas": treas, "stock_value": STK.valuation(company), "lots": StockLot.objects.filter(company=company, qty_on_hand__gt=0).count(),
            "ageing_c": ageing(company, "SALE", today), "ageing_s": ageing(company, "PURCHASE", today), "taxes": taxes,
            "discounts": {"Remises de ligne": line_disc, "Remises globales": disc["d"] or 0, "Rabais": disc["r"] or 0,
                          "Escomptes": disc["c"] or 0, "Ristournes (avoirs)": off},
            "alerts": alerts, "overdue": overdue, "today": today}


def aged_balances(company, direction, as_of, documents=None):
    """Invoice exposure at the selected date, aged from contractual due date.

    Settlements are dated by their business date; current paid_amount is deliberately
    ignored. Cancellation is evaluated from the retained document/settlement status.
    """
    docs = documents if documents is not None else Document.objects.all()
    docs = docs.filter(company=company, direction=direction, kind='INVOICE', date__lte=as_of).exclude(status='CANCELLED')
    rows = []
    for doc in docs.select_related('partner').prefetch_related('allocations__settlement'):
        paid = doc.advance + sum(a.amount for a in doc.allocations.all()
                                 if a.settlement.company_id == company.pk
                                 and not a.settlement.is_deleted and a.settlement.status != 'CANCELLED'
                                 and a.settlement.date <= as_of)
        outstanding = max(0, doc.total_ttc - paid)
        if not outstanding:
            continue
        age = (as_of - doc.due_date).days
        index = 0 if age <= 0 else 1 if age <= 30 else 2 if age <= 60 else 3 if age <= 90 else 4
        buckets = [0] * 5
        buckets[index] = outstanding
        rows.append({'document': doc, 'outstanding': outstanding, 'buckets': buckets})
    return rows
