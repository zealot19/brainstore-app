"""G-Booking › Billetterie : billets, clients fidèles."""
from django import forms
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render
from django.urls import path, reverse
from django.views.decorators.http import require_POST

from apps.core.errors import BusinessError
from apps.ticketing import services as svc
from apps.ticketing.models import Customer, Ticket
from apps.transport.screens import BkScreen
from apps.transport.scope import scope, ticket_scope, trip_scope
from apps.transport.services import bk_emit
from apps.treasury.models import Treasury
from apps.trips.models import Trip
from apps.ui.crud import Action, Col, Transition, done, fail, is_fetch, uid
from apps.ui.forms import UiForm


class TicketForm(UiForm):
    ui = {"passenger_name": {"span": 3, "upper": True}, "phone": {"span": 3}, "id_type": {"span": 2}, "id_number": {"span": 2},
          "observation": {"span": 6}}

    class Meta:
        model = Ticket
        fields = ["passenger_name", "phone", "id_type", "id_number", "observation"]
        widgets = {"observation": forms.Textarea(attrs={"rows": 2})}


def _t(fn):
    return lambda o, note, request: fn(o, request.user) if fn not in (svc.cancel,) else fn(o, note, request.user)


class TicketScreen(BkScreen):
    id, menu, title, base, function = "bk-billets", "bil", "Billets", "transport/billetterie/billets", "billets"
    model, form_class = Ticket, TicketForm
    can_create, can_duplicate = False, False
    status_field = "status"
    status_styles = {"RESERVED": "out", "PAID": "solid", "BOARDED": "solid", "NO_SHOW": "dash", "CANCELLED": "mute",
                     "REFUNDED": "mute"}
    search_fields = ["number", "passenger_name", "phone", "trip__number", "id_number"]
    columns = [Col("number", "N° billet", "code", sort="number"), Col("passenger_name", "Voyageur", sort="passenger_name"),
               Col("route", "Trajet", "code", value=lambda o: o.route.code),
               Col("to_station", "Destination", value=lambda o: o.to_station.short),
               Col("fare_class", "Cat.", "chip", value=lambda o: o.fare_class.code),
               Col("departure", "Départ", "datetime", value=lambda o: o.trip.departs_at if o.trip_id else None),
               Col("seat_number", "Siège", "num"), Col("treasury", "Caisse", value=lambda o: o.treasury.code if o.treasury_id else "—"),
               Col("amount", "Montant", "money", sort="amount"),
               Col("status", "Statut", "status", value=lambda o: "Retour ouvert" if o.is_open_return else o.get_status_display())]
    transitions = [
        Transition("pay", "Encaisser le solde", "cash", ["RESERVED"], lambda o, n, r: svc.pay_balance(o, r.user), ".pay",
                   primary=True, confirm="Encaisser le solde du billet en espèces dans la session ouverte de sa caisse ?"),
        Transition("board", "Embarquer", "check", ["PAID"], lambda o, n, r: svc.board(o, r.user), ".board"),
        Transition("noshow", "Déclarer non-partant", "clock", ["PAID", "RESERVED"], lambda o, n, r: svc.no_show(o, r.user),
                   ".noshow"),
        Transition("cancel", "Annuler le billet", "x", ["RESERVED", "PAID", "NO_SHOW"], lambda o, n, r: svc.cancel(o, n, r.user),
                   ".cancel", ask="Motif (Demande du voyageur, Erreur de saisie, Double vente…)"),
        Transition("refund", "Rembourser", "undo", ["CANCELLED"], lambda o, n, r: svc.refund(o, r.user), ".refund",
                   confirm="Le montant payé moins la pénalité est décaissé de votre session ouverte."),
    ]
    row_actions = [
        Action("print", "Réimprimer le billet", "doc", "sheet", lambda s, o: reverse("ticketing:print", args=[o.pk]) + "?dup=1",
               priv=".reprint"),
        Action("change", "Changer de voyage", "swap", "sheet", lambda s, o: reverse("bk-billets-change", args=[o.pk]),
               priv=".change", visible=lambda o, u: o.status in ("RESERVED", "PAID", "NO_SHOW") and not o.is_open_return),
        Action("ret", "Affecter le retour", "swap", "sheet", lambda s, o: reverse("bk-billets-change", args=[o.pk]),
               priv=".change", visible=lambda o, u: o.is_open_return and o.status in ("PAID", "RESERVED")),
    ]
    FILTERS = [("RESERVED", "Réservé"), ("PAID", "Payé"), ("BOARDED", "Embarqué"), ("NO_SHOW", "Non-partant"),
               ("CANCELLED", "Annulé"), ("REFUNDED", "Remboursé"), ("OPEN", "Retours ouverts")]

    def _base(self, request):
        return ticket_scope(Ticket.objects.filter(company=request.company), request).select_related(
            "trip", "route", "to_station", "fare_class", "treasury")

    def get_queryset(self, request):
        qs = self._base(request)
        f = request.GET.get("filter", "")
        if f == "OPEN":
            qs = qs.filter(is_return_leg=True, trip__isnull=True, status__in=Ticket.LIVE)
        elif f:
            qs = qs.filter(status=f)
        return qs.order_by("-sold_at") if not request.GET.get("sort") else qs

    def filter_spec(self):
        return None, []

    def list_context(self, request):
        ctx = super().list_context(request)
        base, cur = self._base(request), request.GET.get("filter", "")
        counts = {k: base.filter(status=k).count() for k, _l in self.FILTERS if k != "OPEN"}
        counts["OPEN"] = base.filter(is_return_leg=True, trip__isnull=True, status__in=Ticket.LIVE).count()
        ctx["filters"] = [{"v": "", "label": "Tout", "n": None, "on": cur == ""}] + [
            {"v": k, "label": l, "n": counts[k], "on": cur == k} for k, l in self.FILTERS]
        ctx["toolbar"] = [{"label": "Vendre un billet", "icon": "ticket", "href": reverse("ticketing:sale")}] + ctx["toolbar"]
        return ctx

    def label(self, o):
        return f"{o.number} · {o.passenger_name}"

    def can_delete(self, o):
        return False, "Un billet ne se supprime pas : annulez-le"

    def perform_save(self, request, form, is_new):
        o = form.save(commit=False)
        o.passenger_name = o.passenger_name.upper()
        o.save()
        bk_emit("billets", "edit", obj=o, label="Voyageur modifié")
        return o

    def detail_extra(self, request, o):
        from django.template.loader import render_to_string
        return render_to_string("ticketing/_ticket_extra.html", {"t": o, "payments": o.payments.select_related("session")})

    def extra_urls(self):
        return [path(f"{self.base}/<uuid:pk>/changer/", login_required(self.change_view), name=f"{self.id}-change")]

    def change_view(self, request, pk):
        self.need(request, ".change")
        t = self.get_object(request, pk)
        allowed = trip_scope(Trip.objects.filter(company=t.company), request)
        allowed_ids = set(allowed.values_list("pk", flat=True))
        targets = [target for target in (svc.return_targets(t) if t.is_open_return else svc.change_targets(t))
                   if target.pk in allowed_ids]
        if request.method == "POST":
            tgt = allowed.filter(pk=uid(request.POST.get("target"))).first()
            if tgt is None:
                return fail(request, "Choisissez un voyage")
            try:
                if t.is_open_return:
                    svc.assign_return(t, tgt, request.user)
                elif t.is_return_leg:
                    desk = Treasury.objects.filter(company=request.company, pk=uid(request.POST.get("desk"))).first()
                    svc.change_return(t, tgt, request.user, desk, request.POST.get("mode") or "CASH")
                else:
                    svc.change_trip(t, tgt, request.user)
            except BusinessError as e:
                return fail(request, e.message)
            return done(request, self.url("list", flash=t.pk), f"Billet reporté sur {tgt.number} · siège {t.seat_number}", "swap")
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        fee = svc.settings_for(t.company).return_change_fee if t.is_return_leg and t.trip_id else 0
        from apps.treasury.services import payment_choices, user_desks
        return render(request, "ticketing/change.html", {"t": t, "targets": targets, "fee": fee,
                                                         "desks": user_desks(request.user) if fee else [],
                                                         "modes": payment_choices(request.company) if fee else []})


class CustomerForm(UiForm):
    ui = {"name": {"span": 3, "upper": True}, "phone": {"span": 3}, "title": {"span": 2, "kind": "seg"}, "id_type": {"span": 2},
          "id_number": {"span": 2}, "birth_date": {"span": 3}, "email": {"span": 3}, "sms_opt_out": {"span": 6}}

    class Meta:
        model = Customer
        fields = ["name", "phone", "title", "id_type", "id_number", "birth_date", "email", "sms_opt_out"]
        widgets = {"birth_date": forms.DateInput(attrs={"type": "date"})}


class CustomerScreen(BkScreen):
    id, menu, title, base, function = "bk-clients", "bil", "Fidélité", "transport/billetterie/fidelite", "fidelite"
    model, form_class = Customer, CustomerForm
    search_fields = ["name", "phone", "code", "id_number"]
    columns = [Col("code", "Code", "code", sort="code"), Col("name", "Nom", sort="name"), Col("phone", "Téléphone"),
               Col("points", "Points", "num", sort="points"), Col("last_gift_on", "Dernier cadeau", "date")]
    row_actions = [
        Action("gift", "Offrir le cadeau", "gift", "post", lambda s, o: reverse("bk-clients-gift", args=[o.pk]), priv=".gift",
               confirm="Offrir le cadeau ?", text="Les points requis seront déduits ; vendez ensuite le billet en mode Gratuit.",
               ok="Offrir"),
        Action("reset", "Réinitialiser les points", "refresh", "post", lambda s, o: reverse("bk-clients-reset", args=[o.pk]),
               priv=".reset", confirm="Réinitialiser les points ?", ask="Motif", ok="Réinitialiser"),
        Action("hist", "Historique des voyages", "clock", "sheet", lambda s, o: reverse("bk-clients-history", args=[o.pk])),
    ]

    def label(self, o):
        return o.name

    def perform_save(self, request, form, is_new):
        from apps.sms.services import normalize_phone
        from apps.transport.services import next_number
        o = form.save(commit=False)
        o.name, o.phone = o.name.upper(), normalize_phone(o.phone)
        if is_new:
            o.company = request.company
            o.code = next_number(request.company, "customer", getattr(request, "branch", None))
        self.check_code(request, o, Customer, field="phone", error="PHONE_EXISTS")
        o.save()
        bk_emit("fidelite", "create" if is_new else "edit", obj=o, label=f"Client {o.name}")
        return o

    def can_delete(self, o):
        return (False, "Client ayant des billets") if o.tickets.exists() else (True, "")

    def extra_urls(self):
        v = login_required
        return [path(f"{self.base}/<uuid:pk>/cadeau/", v(require_POST(self.gift_view)), name=f"{self.id}-gift"),
                path(f"{self.base}/<uuid:pk>/points/", v(require_POST(self.reset_view)), name=f"{self.id}-reset"),
                path(f"{self.base}/<uuid:pk>/historique/", v(self.history_view), name=f"{self.id}-history")]

    def gift_view(self, request, pk):
        self.need(request, ".gift")
        c = self.get_object(request, pk)
        try:
            svc.give_gift(c, request.user)
        except BusinessError as e:
            return fail(request, e.message)
        return done(request, self.url("list", flash=c.pk), "Cadeau enregistré · vendez le billet en mode Gratuit", "gift")

    def reset_view(self, request, pk):
        self.need(request, ".reset")
        c = self.get_object(request, pk)
        svc.reset_points(c, request.POST.get("note", ""), request.user)
        return done(request, self.url("list", flash=c.pk), "Points réinitialisés", "refresh")

    def history_view(self, request, pk):
        self.need(request, ".read")
        c = self.get_object(request, pk)
        rows = Ticket.objects.filter(company=c.company, phone=c.phone).select_related("trip", "to_station", "route")
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        return render(request, "ticketing/history.html", {"c": c, "rows": rows})


SCREENS = [TicketScreen(), CustomerScreen()]
