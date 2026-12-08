"""G-Booking › Tableau de bord et états statistiques."""
import csv
from datetime import date, timedelta

from django.db.models import Count, Q, Sum
from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.utils import timezone

from apps.courier.models import Baggage, Parcel
from apps.fleet.models import Breakdown, VehicleDocument
from apps.iam.decorators import require_priv
from apps.stats.reports import RECAP_AXES, REPORTS
from apps.transport.scope import scope
from apps.treasury.models import CashSession, ExplanationRequest, Payment
from apps.trips.models import Trip
from apps.trips.services import live_tickets, sold_count


@require_priv("BOOKING.statistique.read", "BOOKING.voyages.read", "BOOKING.vente.sell", any_of=True)
def dashboard(request):
    c, today = request.company, timezone.localdate()
    trips = list(scope(Trip.objects.filter(company=c, departs_at__date=today), request)
                 .select_related("route", "route__to_station", "fare_class", "vehicle").order_by("departs_at"))
    for t in trips:
        # parti / arrivé : seuls les embarqués ont voyagé (les non-partants gardent leur siège mais ne comptent pas)
        t.sold = (live_tickets(t).filter(status="BOARDED").count() if t.status in (Trip.DEPARTED, Trip.ARRIVED)
                  else sold_count(t))
        t.fill = round(100 * t.sold / t.seats_on_sale) if t.seats_on_sale else 0
    live = [t for t in trips if t.status != Trip.CANCELLED]
    pax, cap = sum(t.sold for t in live), sum(t.seats_on_sale for t in live)
    pays = scope(Payment.objects.filter(company=c), request, "treasury__branch")
    days = []
    for i in range(13, -1, -1):
        d = today - timedelta(days=i)
        q = pays.filter(at__date=d)
        days.append({"d": d, "v": q.aggregate(s=Sum("amount"))["s"] or 0, "p": q.filter(source="TICKET").count()})
    vmax, pmax = max([1] + [x["v"] for x in days]), max([1] + [x["p"] for x in days])
    bw = 552 / 14  # place à droite pour l'axe des billets
    for i, x in enumerate(days):
        x["x"], x["w"] = 44 + i * bw + bw * .18, bw * .64
        x["h"] = 165 * x["v"] / vmax
        x["y"] = 190 - x["h"]
        x["py"] = 190 - 165 * x["p"] / pmax
        x["cx"] = 44 + i * bw + bw / 2
    line = " ".join(f"{x['cx']:.1f},{x['py']:.1f}" for x in days)
    routes = list(pays.filter(source="TICKET", at__date__gte=today - timedelta(days=13))
                  .values("ticket__route__code").annotate(m=Sum("amount")).order_by("-m")[:7])
    rmax = max([1] + [r["m"] for r in routes])
    for r in routes:
        r["pct"] = round(100 * r["m"] / rmax)
    soon = today + timedelta(days=30)
    alerts = []
    for d in VehicleDocument.objects.filter(company=c, expires_on__lt=soon).select_related("vehicle")[:6]:
        alerts.append({"i": "doc", "t": f"{d.get_kind_display()} · {d.vehicle.plate}",
                       "d": ("Expiré depuis le " if d.expires_on < today else "Expire le ") + d.expires_on.strftime("%d/%m/%Y"),
                       "u": "bk-documents-list"})
    for b in Breakdown.objects.filter(company=c, status="OPEN").select_related("vehicle")[:4]:
        alerts.append({"i": "wheel", "t": f"Panne · {b.vehicle.plate}", "d": b.description[:90], "u": "bk-pannes-list"})
    for e in ExplanationRequest.objects.filter(company=c, status="PENDING").select_related("treasury")[:4]:
        alerts.append({"i": "cash", "t": f"Explication attendue · {e.treasury.code}", "d": e.subject, "u": "bk-demandes-list"})
    n = Parcel.objects.filter(company=c, status=Parcel.RECEIVED).count()
    if n:
        alerts.append({"i": "box", "t": f"{n} colis à remettre", "d": "Reçus en agence, en attente du destinataire",
                       "u": "courier:deliver"})
    n = Baggage.objects.filter(company=c, status=Baggage.ARRIVED).count()
    if n:
        alerts.append({"i": "case", "t": f"{n} bagage(s) à remettre", "d": "Arrivés, non retirés", "u": "courier:bag_lookup"})
    parcels = Parcel.objects.filter(company=c)
    return render(request, "stats/dashboard.html", {
        "trips": trips, "pax": pax, "cap": cap, "fill": round(100 * pax / cap) if cap else 0,
        "departed": sum(1 for t in trips if t.status in ("DEPARTED", "ARRIVED")), "late": sum(1 for t in trips if t.is_delayed),
        "transit": parcels.filter(status__in=["SHIPPED", "RECEIVED"]).count(), "to_ship": parcels.filter(status="REGISTERED").count(),
        "open_sessions": CashSession.objects.filter(company=c, status="OPEN").count(),
        "today_rec": days[-1]["v"], "days": days, "vmax": vmax, "pmax": pmax, "line": line, "routes": routes, "alerts": alerts,
        "today": today, "now": timezone.localtime()})


def _period(request):
    today = timezone.localdate()
    try:
        d1 = date.fromisoformat(request.GET.get("du", ""))
    except ValueError:
        d1 = today.replace(day=1)
    try:
        d2 = date.fromisoformat(request.GET.get("au", ""))
    except ValueError:
        d2 = today
    return (d1, d2) if d1 <= d2 else (d2, d1)


@require_priv("BOOKING.statistique.read")
def report(request, key):
    fn = REPORTS.get(key)
    if fn is None:
        raise Http404
    d1, d2 = _period(request)
    cols, rows, total = fn(request, d1, d2)
    if request.GET.get("fmt") == "csv":
        if not request.user.has_priv("BOOKING.statistique.export"):
            raise Http404
        from apps.transport.services import bk_emit
        bk_emit("statistique", "export", label=f"Export {key} · {d1} → {d2}")
        resp = HttpResponse(content_type="text/csv; charset=utf-8")
        resp["Content-Disposition"] = f'attachment; filename="{key}-{d1}-{d2}.csv"'
        resp.write("﻿")
        w = csv.writer(resp, delimiter=";")
        w.writerow([c[1] for c in cols])
        for r in rows:
            w.writerow([_csv(r.get(c[0])) for c in cols])
        if total:
            w.writerow(["Total"] + [total.get(c[0], "") for c in cols[1:]])
        return resp
    return render(request, "stats/report.html", {"key": key, "cols": cols, "rows": rows, "total": total, "d1": d1, "d2": d2,
                                                 "axes": RECAP_AXES if key == "recap" else None,
                                                 "axe": request.GET.get("axe", "jour")})


def _csv(v):
    if hasattr(v, "astimezone"):
        return timezone.localtime(v).strftime("%d/%m/%Y %H:%M")
    if hasattr(v, "strftime"):
        return v.strftime("%d/%m/%Y")
    return "" if v is None else v
