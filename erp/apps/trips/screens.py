"""G-Booking › Voyages : planification, voyages (cycle de vie et actions)."""
from datetime import timedelta

from django.contrib.auth.decorators import login_required
from django.http import Http404, JsonResponse
from django.shortcuts import render
from django.urls import path, reverse
from django.utils import timezone

from apps.core.errors import BusinessError
from apps.transport.screens import BkScreen
from apps.transport.scope import scope, trip_scope
from apps.transport.services import bk_emit
from apps.trips import services as svc
from apps.trips.forms import GenerateForm, ScheduleForm, TripForm
from apps.trips.models import ScheduleSlot, Trip
from apps.ui.crud import Action, Col, Transition, done, fail, is_fetch, uid


class PlanningScreen(BkScreen):
    id, menu, title, base, function = "bk-planning", "voy", "Planification", "transport/voyages/planification", "planification"
    model, form_class = ScheduleSlot, ScheduleForm
    status_field = "status"
    status_styles = {"ACTIVE": "solid", "INACTIVE": "mute"}
    search_fields = ["route__code", "route__label"]
    columns = [Col("route", "Trajet", "code", value=lambda o: o.route.code, sort="route__code"),
               Col("fare_class", "Catégorie", "chip", value=lambda o: o.fare_class.code),
               Col("seat_map", "Plan", value=lambda o: o.seat_map.code),
               Col("vehicle", "Véhicule", value=lambda o: o.vehicle.plate if o.vehicle_id else "À affecter"),
               Col("time_band", "Plage horaire"), Col("voyage_type", "Type opérationnel"),
               Col("valid_from", "Du", "date"), Col("valid_to", "Au", "date"),
               Col("weekdays", "Jours", value=lambda o: o.weekdays_label),
               Col("hours", "Horaire", value=lambda o: f"{o.departs_at:%H:%M} → {o.arrives_at:%H:%M}", sort="departs_at"),
               Col("status", "Statut", "status")]
    toolbar = [Action("gen", "Générer les voyages", "bolt", "sheet", lambda s, o: reverse("bk-planning-generate"),
                      priv=".generate")]

    def get_queryset(self, request):
        return ScheduleSlot.objects.filter(company=request.company).select_related("route", "fare_class", "seat_map", "vehicle")

    def perform_save(self, request, form, is_new):
        o = form.save(commit=False)
        o.weekdays = sorted(int(x) for x in form.cleaned_data["weekdays"])
        if is_new:
            o.company = request.company
        o.save()
        form.save_m2m()
        bk_emit("planification", "create" if is_new else "edit", obj=o, label=f"Créneau {o}")
        return o

    def extra_urls(self):
        return [path(f"{self.base}/generer/", login_required(self.generate_view), name=f"{self.id}-generate")]

    def generate_view(self, request):
        self.need(request, ".generate")
        today = timezone.localdate()
        form = GenerateForm(request.POST or None, company=request.company,
                            initial={"date_from": today + timedelta(days=1), "date_to": today + timedelta(days=7)})
        preview = None
        if request.method == "POST" and form.is_valid():
            d = form.cleaned_data
            try:
                if request.POST.get("preview"):
                    plan, skipped = svc.generation_plan(request.company, d["date_from"], d["date_to"], d["route"], d["fare_class"])
                    return JsonResponse({"create": len(plan), "skipped": skipped})
                created, skipped, warnings = svc.generate(request.company, d["date_from"], d["date_to"], request.user,
                                                          d["route"], d["fare_class"], d["status_mode"])
            except BusinessError as e:
                form.add_error(None, e.message)
            else:
                text = f"{len(created)} voyage(s) générés · {skipped} déjà existant(s)"
                if warnings:
                    text += f" · {len(warnings)} sans véhicule ({warnings[0]})"
                return done(request, reverse("bk-voyages-list"), text, "bolt")
        if not is_fetch(request) and request.method == "GET":
            return self.sheet_or_list(request, request.path)
        return render(request, "trips/generate.html", {"form": form}, status=422 if request.method == "POST" else 200)


T = Trip


def _trans(fn):
    return lambda o, note, request: fn(o, note, request.user)


class TripScreen(BkScreen):
    id, menu, title, base, function = "bk-voyages", "voy", "Voyages", "transport/voyages/voyages", "voyages"
    model, form_class = Trip, TripForm
    status_field = "display_status"
    status_styles = {"SCHEDULED": "out", "LATE": "dash", "DEPARTED": "solid", "ARRIVED": "mute", "SUSPENDED": "dash",
                     "CANCELLED": "mute"}
    search_fields = ["number", "code", "route__code", "vehicle__plate"]
    wide_form = True
    columns = [Col("number", "N° voyage", "code", sort="number"), Col("code", "Code"),
               Col("route", "Trajet", "code", value=lambda o: o.route.code, sort="route__code"),
               Col("fare_class", "Cat.", "chip", value=lambda o: o.fare_class.code),
               Col("vehicle", "Véhicule", value=lambda o: o.vehicle.plate if o.vehicle_id else "—"),
               Col("departs_at", "Départ", "datetime", sort="departs_at"),
               Col("fill", "Remplissage", value=lambda o: f"{svc.sold_count(o)}/{o.seats_on_sale}"),
               Col("display_status", "Statut", "status", value=lambda o: o.display_status_label)]
    transitions = [
        Transition("ontime", "Mettre en attente", "clock", ["LATE", "SUSPENDED"], _trans(svc.on_time), ".delay"),
        Transition("delay", "Mettre en retard", "clock", ["SCHEDULED"], _trans(svc.delay), ".delay",
                   ask="Retard estimé et motif (ex. 30 min, panne)"),
        Transition("start", "Démarrer", "play", ["SCHEDULED", "LATE"], _trans(svc.start), ".start", primary=True,
                   confirm="Les billets payés passent « Embarqué », les réservations non soldées « Non-partant », les bagages « Chargé »."),
        Transition("suspend", "Suspendre", "pause", ["SCHEDULED", "LATE", "DEPARTED"], _trans(svc.suspend), ".suspend",
                   ask="Motif de la suspension"),
        Transition("arrive", "Terminer (arrivé)", "check", ["DEPARTED"], _trans(svc.arrive), ".arrive", primary=True,
                   confirm="Les bagages passent « Arrivé » et les colis apparaissent en réception à destination."),
        Transition("cancel", "Annuler", "x", ["SCHEDULED", "LATE", "SUSPENDED"], _trans(svc.cancel), ".cancel",
                   ask="Motif de l'annulation"),
    ]
    row_actions = [
        Action("ledger", "Bilan du voyage", "cash", "sheet", lambda s, o: reverse("bk-voyages-ledger", args=[o.pk]), priv=".ledger"),
        Action("manifest", "Manifeste passagers", "doc", "sheet", lambda s, o: reverse("bk-voyages-manifest", args=[o.pk]),
               priv=".manifest"),
        Action("seats", "Plan de salle", "grid", "sheet", lambda s, o: reverse("bk-voyages-seats", args=[o.pk])),
        Action("transfer", "Transbordement", "swap", "sheet", lambda s, o: reverse("bk-voyages-transfer", args=[o.pk]),
               priv=".transfer", visible=lambda o, u: o.status in ("SCHEDULED", "SUSPENDED", "DEPARTED")),
        Action("late", "Retardataires / non-partants", "clock", "sheet", lambda s, o: reverse("bk-voyages-latecomers", args=[o.pk]),
               priv="BOOKING.billets.noshow", visible=lambda o, u: o.status == "SCHEDULED"),
        Action("release", "Libérer les sièges non payés", "unlock", "post",
               lambda s, o: reverse("bk-voyages-release", args=[o.pk]), priv=".release",
               confirm="Libérer les sièges non payés ?",
               text="Les réservations non soldées sont annulées. Les avances éventuelles restent à rembourser.",
               ok="Libérer", visible=lambda o, u: o.status == "SCHEDULED"),
        Action("tickets", "Voir les billets", "ticket", "link", lambda s, o: reverse("bk-billets-list") + f"?q={o.number}",
               priv="BOOKING.billets.read"),
    ]
    toolbar = [Action("gen", "Générer", "bolt", "sheet", lambda s, o: reverse("bk-planning-generate"),
                      priv="BOOKING.planification.generate")]
    FILTERS = [("SCHEDULED", "En attente"), ("LATE", "En retard"), ("DEPARTED", "Démarré"), ("ARRIVED", "Arrivé"),
               ("SUSPENDED", "Suspendu"), ("CANCELLED", "Annulé")]

    def _base(self, request):
        return trip_scope(Trip.objects.filter(company=request.company), request).select_related(
            "route", "route__to_station", "fare_class", "vehicle", "vehicle__partner", "seat_map")

    def get_queryset(self, request):
        qs = self._base(request)
        f = request.GET.get("filter", "")
        if f == "LATE":
            qs = qs.filter(status=T.SCHEDULED, delay_minutes__gt=0)
        elif f == "SCHEDULED":
            qs = qs.filter(status=T.SCHEDULED)
        elif f:
            qs = qs.filter(status=f)
        if request.GET.get("date"):
            qs = qs.filter(departs_at__date=request.GET["date"])
        return qs.order_by("-departs_at") if not request.GET.get("sort") else qs

    def filter_spec(self):
        return None, []

    def list_context(self, request):
        ctx = super().list_context(request)
        base, cur = self._base(request), request.GET.get("filter", "")
        counts = {"LATE": base.filter(status=T.SCHEDULED, delay_minutes__gt=0).count()}
        for k in ("SCHEDULED", "DEPARTED", "ARRIVED", "SUSPENDED", "CANCELLED"):
            counts[k] = base.filter(status=k).count()
        ctx["filters"] = [{"v": "", "label": "Tout", "n": None, "on": cur == ""}] + [
            {"v": k, "label": l, "n": counts[k], "on": cur == k} for k, l in self.FILTERS]
        return ctx

    def status_label(self, o):
        return o.display_status_label

    def label(self, o):
        return f"{o.number} · {o.route.code} · {o.hour}"

    def can_delete(self, o):
        return svc.deletable(o)

    def initial(self, request, source=None):
        if source is not None:
            d = super().initial(request, source)
            d["code"] = ""
            return d
        from apps.transport.services import settings_for
        return {"status_mode": "MANUAL", "road_fee_mode": "MANUAL", "seat_assignment": "MANUAL",
                "reservations_allowed": settings_for(request.company).unpaid_reservations_per_trip,
                "dep_date": timezone.localdate()}

    def perform_save(self, request, form, is_new):
        d = form.cleaned_data
        t = form.save(commit=False)
        if is_new:
            t.company = request.company
        t.departs_at = d["departs_at"]
        t.arrives_at = d.get("arrives_at") or svc.default_arrival(t.route, t.departs_at)
        t.blocked_seats = d["blocked_list"]
        return svc.save_trip(t, is_new, request.user, crew=list(d.get("crew") or []), branch=getattr(request, "branch", None))

    def detail_extra(self, request, o):
        from django.template.loader import render_to_string
        return render_to_string("trips/_trip_extra.html", {"t": o, "sold": svc.sold_count(o), "events": o.events.all()[:8],
                                                           "last_check": o.checks.first()})

    # ── actions supplémentaires ──
    def extra_urls(self):
        v = login_required
        return [path(f"{self.base}/<uuid:pk>/bilan/", v(self.ledger_view), name=f"{self.id}-ledger"),
                path(f"{self.base}/<uuid:pk>/manifeste/", v(self.manifest_view), name=f"{self.id}-manifest"),
                path(f"{self.base}/<uuid:pk>/sieges/", v(self.seats_view), name=f"{self.id}-seats"),
                path(f"{self.base}/<uuid:pk>/transbordement/", v(self.transfer_view), name=f"{self.id}-transfer"),
                path(f"{self.base}/<uuid:pk>/retardataires/", v(self.latecomers_view), name=f"{self.id}-latecomers"),
                path(f"{self.base}/<uuid:pk>/liberer/", v(self.release_view), name=f"{self.id}-release")]

    def _sheet_only(self, request):
        if not is_fetch(request) and request.method == "GET":
            return self.sheet_or_list(request, request.path)

    def ledger_view(self, request, pk):
        self.need(request, ".ledger")
        t = self.get_object(request, pk)
        return self._sheet_only(request) or render(request, "trips/ledger.html", {"t": t, "L": svc.ledger(t),
                                                                                  "sold": svc.sold_count(t)})

    def manifest_view(self, request, pk):
        self.need(request, ".manifest")
        t = self.get_object(request, pk)
        pax = svc.live_tickets(t).order_by("seat_number").select_related("to_station")
        return self._sheet_only(request) or render(request, "trips/manifest.html", {"t": t, "pax": pax})

    def seats_view(self, request, pk):
        self.need(request, ".read")
        t = self.get_object(request, pk)
        return self._sheet_only(request) or render(request, "trips/seats.html", {"t": t, "rows": seat_rows(t),
                                                                                 "sold": svc.sold_count(t)})

    def transfer_view(self, request, pk):
        self.need(request, ".transfer")
        t = self.get_object(request, pk)
        targets = [x for x in Trip.objects.filter(company=t.company, route=t.route, status=T.SCHEDULED).exclude(pk=t.pk)
                   .order_by("departs_at")[:30] if svc.free_seats(x)]
        if request.method == "POST":
            tgt = Trip.objects.filter(company=t.company, pk=uid(request.POST.get("target"))).first()
            if tgt is None:
                return fail(request, "Choisissez le voyage de destination")
            try:
                n = svc.transfer(t, tgt, request.POST.getlist("tickets"), request.POST.get("move") == "on", request.user)
            except BusinessError as e:
                return fail(request, e.message)
            return done(request, self.url("list", flash=t.pk), f"{n} passager(s) transbordé(s) vers {tgt.number}", "swap")
        pax = svc.live_tickets(t).exclude(status="NO_SHOW").order_by("seat_number")
        return self._sheet_only(request) or render(request, "trips/transfer.html", {"t": t, "pax": pax, "targets": targets,
                                                                                    "free": {x.pk: len(svc.free_seats(x)) for x in targets}})

    def latecomers_view(self, request, pk):
        self.need(request, ".read")
        t = self.get_object(request, pk)
        if request.method == "POST":
            action = request.POST.get("action")
            self.need(request, "BOOKING.billets.noshow" if action == "no_show" else ".delay")
            n = svc.latecomers(t, request.POST.getlist("tickets"), action, request.user)
            return done(request, self.url("list", flash=t.pk),
                        f"{n} {'non-partant(s) déclaré(s)' if action == 'no_show' else 'retardataire(s)'}", "clock")
        pax = svc.live_tickets(t).filter(status__in=["PAID", "RESERVED"]).order_by("seat_number")
        return self._sheet_only(request) or render(request, "trips/latecomers.html", {"t": t, "pax": pax})

    def release_view(self, request, pk):
        if request.method != "POST":
            raise Http404
        self.need(request, ".release")
        t = self.get_object(request, pk)
        n = svc.release_unpaid(t, request.user)
        return done(request, self.url("list", flash=t.pk), f"{n} siège(s) libéré(s)" if n else "Aucune réservation non payée",
                    "unlock")


def seat_rows(trip, user=None, selected=None):
    """Grille pour le gabarit : rangées de cellules {kind, n, state, title}."""
    states = svc.seat_states(trip, user)
    rows = []
    for r in svc.layout_rows(trip):
        row = []
        for c in r:
            c = str(c)
            if c.isdigit():
                n = int(c)
                s = states.get(n, {"state": "blk", "ticket": None})
                st = "sel" if selected == n else s["state"]
                t = s["ticket"]
                title = f"Siège {n}" + (f" · {t.passenger_name} · {t.get_status_display()}" if t else
                                        " · bloqué" if st == "blk" else " · en cours de vente" if st == "held" else " · libre")
                row.append({"kind": "seat", "n": n, "state": st, "title": title, "ticket": t})
            else:
                row.append({"kind": {"C": "drv", "P": "door"}.get(c, "gap")})
        rows.append(row)
    return rows


SCREENS = [PlanningScreen(), TripScreen()]
