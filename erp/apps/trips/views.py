"""G-Booking › Voyages › Contrôle avant départ (§14.6)."""
from datetime import date

from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils import timezone

from apps.core.errors import BusinessError
from apps.iam.decorators import require_priv
from apps.transport.scope import scope, trip_scope
from apps.trips import services as svc
from apps.trips.models import Trip
from apps.ui.crud import done, fail


@require_priv("BOOKING.controle.read")
def control(request):
    day = timezone.localdate()
    if request.GET.get("date"):
        try:
            day = date.fromisoformat(request.GET["date"])
        except ValueError:
            pass
    trips = list(trip_scope(Trip.objects.filter(company=request.company, departs_at__date=day), request)
                 .exclude(status=Trip.CANCELLED).select_related("route", "route__to_station", "vehicle").order_by("departs_at"))
    trip = next((t for t in trips if str(t.pk) == request.GET.get("trip")), None) or \
        next((t for t in trips if t.status == Trip.SCHEDULED), None) or (trips[0] if trips else None)
    if request.method == "POST" and trip is not None:
        if not request.user.has_priv("BOOKING.controle.check"):
            return fail(request, "Vous n'avez pas le droit de contrôler ce départ")
        items = {k[5:]: v for k, v in request.POST.items() if k.startswith("item_")}
        action = request.POST.get("action")
        if action == "start" and not request.user.has_priv("BOOKING.voyages.start"):
            return fail(request, "Vous n'avez pas le droit de démarrer ce voyage")
        try:
            c = svc.save_check(trip, items, request.user, then_start=(action == "start"))
        except BusinessError as e:
            return fail(request, e.message)
        url = reverse("trips:control") + f"?date={day}&trip={trip.pk}"
        if c.blocking_items:
            return done(request, url, f"Départ bloqué · {trip.number}", "x")
        return done(request, url, f"Départ autorisé{' et démarré' if action == 'start' else ''} · {trip.number}", "shield")
    ctx = {"trips": trips, "trip": trip, "day": day}
    if trip is not None:
        last = trip.checks.first()
        items = dict(last.items) if last else svc.default_items(trip)
        clean, blocking, warnings = svc.evaluate(trip, items)
        docs = svc.document_states(trip)
        sections = []
        for title, icon, rows in svc.CHECK_SECTIONS:
            sections.append({"title": title, "icon": icon, "rows": [
                {"key": k, "label": l, "value": clean[k], "options": svc.CHECK_OPTIONS[kind],
                 "bad": clean[k] != svc.CHECK_OPTIONS[kind][0], "expires": docs.get(k, {}).get("expires") if kind == "doc" else None,
                 "missing": kind == "doc" and k not in docs}
                for k, l, kind in rows]})
        ctx.update(sections=sections, blocking=blocking, warnings=warnings, ok=not blocking, last=last,
                   checks={t.pk: t.checks.first() for t in trips})
    return render(request, "trips/control.html", ctx)
