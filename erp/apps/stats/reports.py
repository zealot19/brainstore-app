"""G-Booking › Statistique : 11 états paramétrés par période (et agence selon la portée).

Chaque état renvoie {cols: [(clé, libellé, type)], rows: [dict], total: dict|None}.
Les montants proviennent des écritures réelles (registre des encaissements, opérations),
jamais de compteurs stockés."""
from collections import defaultdict
from decimal import Decimal

from django.db.models import Count, Q, Sum
from django.utils import timezone

from apps.courier.models import Baggage, Parcel
from apps.ticketing.models import Ticket
from apps.stats.filters import apply
from apps.transport.scope import scope
from apps.treasury.models import CashSession, Operation, Payment, Treasury
from apps.treasury.services import CASH_MODES, balance
from apps.trips.models import Trip
from apps.trips.services import ledger, sold_count

M, N, T, D = "money", "num", "text", "date"


def _tot(rows, keys):
    return {k: sum(r.get(k) or 0 for r in rows) for k in keys}


def voyages(rq, d1, d2):
    qs = apply(scope(Trip.objects.filter(company=rq.company, departs_at__date__range=(d1, d2)), rq), "trip", rq) \
        .select_related("route", "vehicle", "fare_class").order_by("departs_at")
    rows = []
    for t in qs:
        L, n = ledger(t), sold_count(t)
        rows.append({"date": t.departs_at, "numero": t.number, "trajet": t.route.code, "cat": t.fare_class.code,
                     "vehicule": t.vehicle.plate if t.vehicle_id else "—", "statut": t.display_status_label,
                     "pax": n, "places": t.seats_on_sale, "taux": round(100 * n / t.seats_on_sale) if t.seats_on_sale else 0,
                     "recette": L["gross"], "frais": L["fees"]})
    cols = [("date", "Départ", "datetime"), ("numero", "Voyage", T), ("trajet", "Trajet", T), ("cat", "Cat.", T),
            ("vehicule", "Véhicule", T), ("statut", "Statut", T), ("pax", "Voyageurs", N), ("places", "Places", N),
            ("taux", "Remplissage %", N), ("recette", "Recette", M), ("frais", "Frais", M)]
    return cols, rows, _tot(rows, ["pax", "places", "recette", "frais"])


def billets(rq, d1, d2):
    qs = apply(scope(Ticket.objects.filter(company=rq.company, sold_at__date__range=(d1, d2)), rq), "ticket", rq)
    rows = [{"trajet": r["route__code"], "caisse": r["treasury__code"] or "—", "mode": r["payment_mode"], "n": r["n"],
             "montant": r["m"] or 0, "paye": r["p"] or 0, "rembourse": r["rf"] or 0}
            for r in qs.values("route__code", "treasury__code", "payment_mode")
            .annotate(n=Count("pk"), m=Sum("amount"), p=Sum("paid_amount"), rf=Sum("refunded_amount"))
            .order_by("route__code", "treasury__code")]
    cols = [("trajet", "Trajet", T), ("caisse", "Caisse", T), ("mode", "Mode", T), ("n", "Billets", N), ("montant", "Facturé", M),
            ("paye", "Encaissé", M), ("rembourse", "Remboursé", M)]
    return cols, rows, _tot(rows, ["n", "montant", "paye", "rembourse"])


def bagages(rq, d1, d2):
    qs = apply(scope(Baggage.objects.filter(company=rq.company, created_at__date__range=(d1, d2)), rq), "baggage", rq)
    rows = [{"trajet": r["trip__route__code"], "type": r["type__label"], "statut": dict(Baggage.STATUS)[r["status"]],
             "n": r["n"], "pieces": r["c"] or 0, "montant": r["m"] or 0}
            for r in qs.values("trip__route__code", "type__label", "status").annotate(n=Count("pk"), c=Sum("count"), m=Sum("price"))
            .order_by("trip__route__code")]
    cols = [("trajet", "Trajet", T), ("type", "Type", T), ("statut", "Statut", T), ("n", "Tickets", N), ("pieces", "Pièces", N),
            ("montant", "Montant", M)]
    return cols, rows, _tot(rows, ["n", "pieces", "montant"])


def colis(rq, d1, d2):
    qs = apply(scope(Parcel.objects.filter(company=rq.company, created_at__date__range=(d1, d2)), rq), "parcel", rq)
    by = defaultdict(lambda: {"n": 0, "montant": 0, "delai": [], "livres": 0})
    for p in qs.select_related("to_station"):
        k = (p.to_station.short, p.get_status_display())
        b = by[k]
        b["n"] += 1
        b["montant"] += p.price
        if p.delivered_at:
            b["livres"] += 1
            b["delai"].append((p.delivered_at - p.created_at).total_seconds() / 86400)
    rows = [{"destination": k[0], "statut": k[1], "n": v["n"], "montant": v["montant"],
             "delai": round(sum(v["delai"]) / len(v["delai"]), 1) if v["delai"] else None} for k, v in sorted(by.items())]
    cols = [("destination", "Destination", T), ("statut", "Statut", T), ("n", "Colis", N), ("montant", "Montant", M),
            ("delai", "Délai moyen (j)", N)]
    return cols, rows, _tot(rows, ["n", "montant"])


def _payments(rq, d1, d2):
    return apply(scope(Payment.objects.filter(company=rq.company, at__date__range=(d1, d2)), rq, "treasury__branch"), "payment", rq)


def _ops(rq, d1, d2):
    # Mercantis collections share the treasuries but are not transport revenue or expenses.
    return apply(scope(Operation.objects.filter(company=rq.company, date__range=(d1, d2), status="VALIDATED"), rq, "treasury__branch"),
                 "operation", rq).exclude(source__in=["REVERSAL", "SESSION_TRANSFER", "BUSINESS"])


UNCONFIRMED_MODES = ("MOMO",)


def recettes(rq, d1, d2):
    rows = [{"origine": dict(Payment.SOURCES)[r["source"]],
             "mode": r["mode"] + (" · déclaré, non confirmé par le prestataire" if r["mode"] in UNCONFIRMED_MODES else ""),
             "n": r["n"], "montant": r["m"], "_pending": r["mode"] in UNCONFIRMED_MODES}
            for r in _payments(rq, d1, d2).values("source", "mode").annotate(n=Count("pk"), m=Sum("amount")).order_by("source")]
    rows += [{"origine": f"Recette · {r['type__label'] or r['label'] or 'diverse'}", "mode": "—", "n": r["n"], "montant": r["m"]}
             for r in _ops(rq, d1, d2).filter(kind="RECEIPT").values("type__label", "label").annotate(n=Count("pk"), m=Sum("amount"))]
    # Declared Mobile Money stays listed but is not counted as collected until the provider confirms it.
    return [("origine", "Origine", T), ("mode", "Mode", T), ("n", "Nombre", N), ("montant", "Montant", M)], rows, \
        _tot([r for r in rows if not r.get("_pending")], ["n", "montant"])


def depenses(rq, d1, d2):
    groups = dict(Operation.GROUPS)
    rows = [{"groupe": groups.get(r["group"], r["group"]), "operation": r["type__label"] or "—", "n": r["n"], "montant": r["m"]}
            for r in _ops(rq, d1, d2).filter(kind="EXPENSE").values("group", "type__label")
            .annotate(n=Count("pk"), m=Sum("amount")).order_by("group")]
    return [("groupe", "Groupe", T), ("operation", "Opération", T), ("n", "Pièces", N), ("montant", "Montant", M)], rows, \
        _tot(rows, ["n", "montant"])


def flux(rq, d1, d2):
    rows = []
    pays = _payments(rq, d1, d2)
    ops = scope(Operation.objects.filter(company=rq.company, date__range=(d1, d2), status="VALIDATED"), rq, "treasury__branch") \
        .exclude(source="REVERSAL")
    for t in apply(scope(Treasury.objects.filter(company=rq.company), rq), "treasury", rq):
        # comme le solde : une caisse ne compte que les espèces ; le Mobile Money déclaré au guichet est montré à part
        mine = pays.filter(treasury=t)
        declared = 0
        if t.kind == Treasury.CASH:
            declared = mine.exclude(mode__in=CASH_MODES).aggregate(s=Sum("amount"))["s"] or 0
            mine = mine.filter(mode__in=CASH_MODES)
        ins = (mine.aggregate(s=Sum("amount"))["s"] or 0) + \
              (ops.filter(treasury=t, kind="RECEIPT").aggregate(s=Sum("amount"))["s"] or 0) + \
              (ops.filter(counter_treasury=t, kind="TRANSFER").aggregate(s=Sum("amount"))["s"] or 0)
        outs = (ops.filter(treasury=t, kind__in=["EXPENSE", "TRANSFER"]).aggregate(s=Sum("amount"))["s"] or 0)
        rows.append({"tresorerie": f"{t.code} · {t.label}", "type": t.get_kind_display(), "entrees": ins, "sorties": outs,
                     "net": ins - outs, "solde": balance(t), "declare": declared})
    return [("tresorerie", "Trésorerie", T), ("type", "Type", T), ("entrees", "Entrées", M), ("sorties", "Sorties", M),
            ("net", "Flux net", M), ("solde", "Solde actuel", M),
            ("declare", "Mobile Money déclaré, non confirmé (hors flux)", M)], rows, \
        _tot(rows, ["entrees", "sorties", "net", "solde", "declare"])


def sessions(rq, d1, d2):
    qs = apply(scope(CashSession.objects.filter(company=rq.company, opened_at__date__range=(d1, d2)), rq, "treasury__branch"),
               "session", rq).select_related("treasury", "cashier")
    from apps.treasury.services import totals
    rows = []
    for s in qs:
        live = s.status == CashSession.OPEN  # session en cours : théorique en direct, compté/écart à la fermeture
        rows.append({"numero": s.number, "caisse": s.treasury.code, "caissier": s.cashier.username, "ouverture": s.opened_at,
                     "statut": s.get_status_display(), "theorique": totals(s)["theoretical"] if live else s.theoretical_balance,
                     "compte": None if live else s.counted_balance, "excedent": 0 if live else max(0, s.gap),
                     "manquant": 0 if live else max(0, -s.gap)})
    return [("numero", "Session", T), ("caisse", "Caisse", T), ("caissier", "Caissier", T), ("ouverture", "Ouverture", "datetime"),
            ("statut", "Statut", T), ("theorique", "Théorique", M), ("compte", "Compté", M), ("excedent", "Excédent", M),
            ("manquant", "Manquant", M)], rows, _tot(rows, ["theorique", "excedent", "manquant"])


RECAP_AXES = {"jour": "Jour", "trajet": "Trajet", "vehicule": "Véhicule", "categorie": "Catégorie", "caisse": "Caisse"}


def recap(rq, d1, d2):
    axis = rq.GET.get("axe", "jour") if rq.GET.get("axe") in RECAP_AXES else "jour"
    by = defaultdict(lambda: {"billets": 0, "bagages": 0, "colis": 0, "pax": 0, "declare": 0})
    for p in _payments(rq, d1, d2).select_related("ticket__trip__vehicle", "ticket__route", "ticket__fare_class", "treasury",
                                                   "baggage__trip__vehicle", "baggage__trip__route", "parcel__route"):
        obj = p.ticket or p.baggage or p.parcel
        trip = getattr(obj, "trip", None)
        key = {"jour": lambda: p.at.date().strftime("%d/%m/%Y"),
               "trajet": lambda: (getattr(obj, "route", None) or getattr(trip, "route", None)).code,
               "vehicule": lambda: trip.vehicle.plate if trip and trip.vehicle_id else "—",
               "categorie": lambda: p.ticket.fare_class.code if p.ticket else "—",
               "caisse": lambda: p.treasury.code if p.treasury_id else "—"}[axis]()
        b = by[key]
        if p.mode in UNCONFIRMED_MODES:  # déclaré au guichet : montré, mais pas compté comme encaissé
            b["declare"] += p.amount
            continue
        b[{"TICKET": "billets", "BAGGAGE": "bagages"}.get(p.source, "colis")] += p.amount
        if p.source == "TICKET":
            b["pax"] += 1
    rows = [{"axe": k, **v, "total": v["billets"] + v["bagages"] + v["colis"]} for k, v in sorted(by.items())]
    return [("axe", RECAP_AXES[axis], T), ("pax", "Encaissements billets", N), ("billets", "Billets", M), ("bagages", "Bagages", M),
            ("colis", "Colis", M), ("total", "Total", M), ("declare", "Mobile Money déclaré, non confirmé (hors total)", M)], \
        rows, _tot(rows, ["pax", "billets", "bagages", "colis", "total", "declare"])


def analyse(rq, d1, d2):
    by = defaultdict(lambda: {"voyages": 0, "recette": 0, "frais": 0, "commission": 0, "net": 0})
    qs = apply(scope(Trip.objects.filter(company=rq.company, status=Trip.ARRIVED, departs_at__date__range=(d1, d2)), rq), "trip", rq) \
        .select_related("vehicle", "vehicle__partner")
    for t in qs:
        L = ledger(t)
        k = (t.vehicle.plate if t.vehicle_id else "—", t.vehicle.partner.label if t.vehicle_id else "—")
        b = by[k]
        b["voyages"] += 1
        b["recette"] += L["gross"]
        b["frais"] += L["fees"]
        b["commission"] += L["commission"] if not L["own_fleet"] else L["result"]
        b["net"] += L["partner_net"]
    rows = [{"vehicule": k[0], "partenaire": k[1], **v} for k, v in sorted(by.items())]
    return [("vehicule", "Véhicule", T), ("partenaire", "Partenaire", T), ("voyages", "Voyages", N), ("recette", "Recette brute", M),
            ("frais", "Frais de route", M), ("commission", "Part compagnie", M), ("net", "Reversement partenaire", M)], rows, \
        _tot(rows, ["voyages", "recette", "frais", "commission", "net"])


def fiscal(rq, d1, d2):
    by = defaultdict(lambda: {"ht": Decimal(0), "tva": Decimal(0), "ttc": 0})
    for p in _payments(rq, d1, d2).select_related("ticket"):
        rate = Decimal(p.ticket.vat_rate) if p.ticket_id else Decimal(0)
        ht = Decimal(p.amount) / (1 + rate / 100)
        b = by[(dict(Payment.SOURCES)[p.source], f"{rate.normalize():f} %")]
        b["ht"] += ht
        b["tva"] += Decimal(p.amount) - ht
        b["ttc"] += p.amount
    rows = [{"nature": k[0], "taux": k[1], "ht": round(v["ht"]), "tva": round(v["tva"]), "ttc": v["ttc"]} for k, v in sorted(by.items())]
    return [("nature", "Nature", T), ("taux", "Taux TVA", T), ("ht", "Hors taxes", M), ("tva", "TVA collectée", M),
            ("ttc", "TTC encaissé", M)], rows, _tot(rows, ["ht", "tva", "ttc"])


REPORTS = {"voyages": voyages, "billets": billets, "bagages": bagages, "colis": colis, "recettes": recettes,
           "depenses": depenses, "flux": flux, "sessions": sessions, "recap": recap, "analyse": analyse, "fiscal": fiscal}


def agency_month(rq, d1, d2):
    by = defaultdict(lambda: {'billets': 0, 'bagages': 0, 'colis': 0, 'livraison': 0})
    labels = {None: 'Sans agence'}
    for p in _payments(rq, d1, d2).select_related('treasury__branch'):
        branch = p.treasury.branch if p.treasury_id and p.treasury.branch_id else None
        branch_id = branch.pk if branch else None
        if branch:
            labels[branch_id] = f'{branch.code} · {branch.name}'
        key = (branch_id, timezone.localtime(p.at).strftime('%Y-%m'))
        by[key][{'TICKET': 'billets', 'BAGGAGE': 'bagages', 'PARCEL': 'colis', 'DELIVERY': 'livraison'}[p.source]] += p.amount
    rows = sorted([{'agence': labels[k[0]], 'mois': k[1], **v, 'total': sum(v.values())} for k, v in by.items()],
                  key=lambda row: (row['agence'], row['mois']))
    return [('agence', 'Agence', T), ('mois', 'Mois', T), ('billets', 'Billets', M), ('bagages', 'Bagages', M),
            ('colis', 'Colis', M), ('livraison', 'Livraison', M), ('total', 'Production encaissée', M)], rows, \
        _tot(rows, ['billets', 'bagages', 'colis', 'livraison', 'total'])


REPORTS['production-agences'] = agency_month
REPORT_LABELS = dict(zip(REPORTS, ['Voyages', 'Billets', 'Bagages', 'Colis', 'Recettes', 'Dépenses', 'Flux de trésorerie',
    'Sessions de caisse', 'Récapitulatif', 'Analyse financière', 'Fiscalité', 'Production par agence et mois']))
