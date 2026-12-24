"""G-Booking › Bagages, Colisage."""
from django import forms
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.http import JsonResponse
from django.urls import path, reverse
from django.utils import timezone

from apps.core.errors import BusinessError
from apps.courier import services as svc
from apps.courier.models import Baggage, Parcel
from apps.ticketing.models import Ticket
from apps.transport.models import ParcelType, Route, Station
from apps.transport.screens import BkScreen
from apps.transport.scope import arrival_scope, baggage_scope, baggage_withdrawal_scope, scope, trip_scope
from apps.treasury.models import Treasury
from apps.treasury.services import user_desks, open_session, payment_choices, requires_payment
from apps.trips.models import Trip
from apps.ui.crud import Action, Col, Transition, is_fetch, uid
from apps.ui.forms import UiForm

MODES = [("CASH", "Espèces"), ("MOMO", "Mobile Money"), ("TRANSFER", "Virement"), ("GIFT", "Gratuit")]


class PassengerSelect(forms.Select):
    def create_option(self, name, value, label, selected, index, subindex=None, attrs=None):
        option = super().create_option(name, value, label, selected, index, subindex, attrs)
        if hasattr(value, "instance"):
            option["attrs"].update({"data-owner": value.instance.passenger_name, "data-phone": value.instance.phone})
        return option


class BaggageForm(UiForm):
    payment_mode = forms.ChoiceField(label="Mode de paiement")
    price = forms.IntegerField(label="Montant", required=False, min_value=0,
                               help_text="Vide = calculé (franchise avec billet, puis prix par pièce).")
    ui = {"trip": {"span": 3}, "ticket": {"span": 3, "empty": "Sans billet"}, "owner_name": {"span": 3, "upper": True},
          "phone": {"span": 3}, "type": {"span": 2}, "weight_kg": {"span": 2}, "count": {"span": 1}, "declared_value": {"span": 1},
          "price": {"span": 2, "unit": "XAF"}, "description": {"span": 6, "kind": "textarea", "rows": 3}, "payment_mode": {"span": 3},
          "treasury": {"span": 3}}

    class Meta:
        model = Baggage
        fields = ["trip", "ticket", "owner_name", "phone", "type", "count", "weight_kg", "declared_value", "description", "payment_mode",
                  "treasury"]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        c = self.company
        trips = Trip.objects.filter(company=c, status=Trip.SCHEDULED).select_related("route").order_by("departs_at")
        if self.request:
            trips = scope(trips, self.request)
        self.fields["trip"].queryset = trips
        self.fields["trip"].label_from_instance = lambda t: f"{t.number} · {t.route.code} · {timezone.localtime(t.departs_at):%d/%m %H:%M}"
        self.fields["ticket"].queryset = Ticket.objects.filter(company=c, trip__in=trips, status__in=["PAID", "RESERVED", "BOARDED"])
        selected_trip = self.data.get("trip") if self.is_bound else self.initial.get("trip")
        self.fields["ticket"].queryset = self.fields["ticket"].queryset.filter(trip_id=uid(selected_trip))
        self.fields["owner_name"].required = False
        self.fields["phone"].required = False
        self.fields["ticket"].widget = PassengerSelect(choices=self.fields["ticket"].choices, attrs={"class": "in", "id": "f-ticket"})
        self.fields["ticket"].label_from_instance = lambda t: f"{t.number} · {t.passenger_name} · siège {t.seat_number}"
        self.fields["type"].queryset = ParcelType.objects.filter(company=c, active=True, applies_to__in=["ALL", "BAGGAGE"])
        self.fields["payment_mode"].choices = payment_choices(c)
        self.fields["treasury"].queryset = user_desks(self.request.user) if self.request else Treasury.objects.none()
        self.fields["treasury"].required = False
        self.order_fields(["trip", "ticket", "owner_name", "phone", "type", "count", "weight_kg", "declared_value", "price", "description",
                           "payment_mode", "treasury"])
        if not self.instance._state.adding:
            for f in ("trip", "ticket", "type", "count", "weight_kg", "price", "payment_mode", "treasury"):
                self.fields.pop(f, None)
        else:
            client_search(self, {"name": "owner_name", "phone": "phone"})

    def clean(self):
        data = super().clean()
        if self.instance._state.adding:
            ticket = data.get("ticket")
            if ticket:
                data["owner_name"] = data.get("owner_name") or ticket.passenger_name
                data["phone"] = data.get("phone") or ticket.phone
            else:
                for name in ("owner_name", "phone"):
                    if not data.get(name) and name not in self.errors:
                        self.add_error(name, "Ce champ est requis sans billet")
        return data

    def clean_count(self):
        v = self.cleaned_data.get("count")
        if v is not None and v < 1:
            raise forms.ValidationError("Au moins 1 pièce")
        return v


def client_search(form, fill):
    """Recherche de clients existants sur les champs nom et téléphone (saisie seulement)."""
    import json
    url = reverse("ticketing:customer_search")
    for name in (fill.get("name"), fill.get("phone")):
        if name in form.fields:
            form.fields[name].widget.attrs.update({"data-client-search": url, "data-client-fill": json.dumps(fill), "autocomplete": "off"})


def _bag(fn):
    return lambda o, note, request: fn(o, note, request.user)


def _withdraw(o, note, request):
    # Only the destination branch hands baggage back to its traveller.
    if not baggage_withdrawal_scope(Baggage.objects.filter(pk=o.pk), request).exists():
        raise BusinessError("ARRIVAL_BRANCH_ONLY")
    return svc.withdraw_baggage(o, note, request.user)


class RegistrationScreen(BkScreen):
    form_template = "courier/registration_form.html"
    has_calc = True
    new_page = True
    entry_sections = ()
    print_documents = ()  # (code, libellé) imprimés après l'enregistrement, dans cet ordre

    def form_context(self, request, form, obj):
        ctx = super().form_context(request, form, obj)
        ctx["panes"] = [{"title": title, "fields": [form[name] for name in names if name in form.fields]}
                        for title, names in self.entry_sections]
        ctx["entry_kind"] = "baggage" if self.id == "bk-bagages" else "parcel"
        ctx["choices_url"] = reverse("bk-bagages-choices") if ctx["entry_kind"] == "baggage" else ""
        ctx["as_page"] = obj is None
        ctx["list_url"] = self.url("list")
        ctx["print_on"] = request.POST.get("print") == "on" if request.method == "POST" else True
        ctx["print_label"] = ("Imprimer le reçu et l’étiquette après l’enregistrement" if len(self.print_documents) > 1
                              else "Imprimer le reçu après l’enregistrement")
        return ctx

    def new_view(self, request):
        if request.method == "POST" or is_fetch(request):
            return super().new_view(request)
        self.need(request, ".create")
        form = self._form(request, initial=self.initial(request, None))
        ctx = self.form_context(request, form, None)
        printed = None
        if request.GET.get("printed"):
            printed = self.get_queryset(request).filter(pk=uid(request.GET["printed"])).first()
        ctx["printed"] = printed
        ctx["print_docs"] = [{"code": code, "label": label, "url": reverse("documents:document", args=[code, printed.pk])}
                             for code, label in self.print_documents] if printed else []
        return render(request, "courier/registration_page.html", ctx)

    def after_save_url(self, request, saved, is_new):
        if not is_new:
            return super().after_save_url(request, saved, is_new)
        url = reverse(f"{self.id}-new")
        return url + (f"?printed={saved.pk}" if request.POST.get("print") == "on" else "")

    def initial_desk(self, request):
        desks = list(user_desks(request.user))
        desk = next((d for d in desks if (session := open_session(d)) and session.cashier_id == request.user.pk), None)
        return (desk or (desks[0] if desks else None))

    def calc(self, request, form, obj):
        if obj:
            return [("Montant enregistré", f"{obj.price:,} XAF".replace(",", " "), "")]
        from apps.transport.services import baggage_price, parcel_price, check_price_in_range
        data = form.cleaned_data
        kind = data.get("type")
        if not kind:
            return [("Total à payer", "Choisissez le type", "")]
        if self.id == "bk-bagages":
            proposed = baggage_price(request.company, kind, data.get("count") or 1, bool(data.get("ticket")))
        else:
            weight = data.get("weight") or 1
            if data.get("weight_unit") == "g":
                weight /= 1000
            proposed = parcel_price(request.company, kind, data.get("route"), weight, data.get("declared_value") or 0)
        price = proposed
        mode = data.get("payment_mode", "CASH")
        if not requires_payment(request.company, mode):
            price = 0
        elif self.id == "bk-bagages":
            if kind.price_editable and data.get("price") is not None and data["price"] != proposed:
                price = check_price_in_range(kind, data["price"]) if data["price"] else 0
        elif data.get("price"):
            price = check_price_in_range(kind, data["price"])
        rows = [("Total à payer", f"{price:,} XAF".replace(",", " "), "")]
        if price and mode != "ON_ARRIVAL":
            desk = data.get("treasury")
            session = open_session(desk) if desk else None
            if not session or session.cashier_id != request.user.pk:
                rows.append(("Caisse", "Ouvrez votre session avant l’encaissement", "warn"))
        return rows


class BaggageScreen(RegistrationScreen):
    entry_sections = [("Voyage et voyageur", ["trip", "ticket", "owner_name", "phone"]),
                      ("Bagage", ["type", "weight_kg", "count", "declared_value", "description"]),
                      ("Paiement", ["payment_mode", "price", "treasury"])]
    id, menu, title, base, function = "bk-bagages", "bag", "Bagages", "transport/bagages/bagages", "bagages"
    model, form_class = Baggage, BaggageForm
    can_duplicate = False
    status_field = "status"
    status_styles = {"REGISTERED": "out", "LOADED": "solid", "ARRIVED": "dash", "WITHDRAWN": "mute", "CANCELLED": "mute"}
    search_fields = ["number", "owner_name", "phone", "trip__number", "ticket__number"]
    columns = [Col("number", "N° ticket", "code", sort="number"), Col("owner_name", "Voyageur", sort="owner_name"),
               Col("type", "Type", "code", value=lambda o: o.type.code), Col("description", "Description"),
               Col("trip", "Voyage", "code", value=lambda o: o.trip.number), Col("count", "Nb", "num"),
               Col("price", "Montant", "money", sort="price"), Col("status", "Statut", "status")]
    new_label = "Nouveau bagage"
    print_documents = (("baggage_ticket", "Reçu de bagage"),)
    transitions = [
        Transition("load", "Charger", "box", ["REGISTERED"], _bag(svc.load_baggage), ".load"),
        Transition("arrive", "Marquer arrivé", "check", ["LOADED"], _bag(svc.arrive_baggage), ".load"),
        Transition("withdraw", "Remettre au voyageur", "user", ["ARRIVED"], _withdraw, ".withdraw",
                   ask="N° de pièce de la personne qui retire"),
        Transition("cancel", "Annuler", "x", ["REGISTERED"], lambda o, n, r: svc.cancel_baggage(o, r.user), ".cancel",
                   confirm="Le bagage est annulé et son montant remboursé depuis votre session ouverte."),
    ]
    row_actions = [Action("label", "Imprimer l'étiquette", "doc", "sheet", lambda s, o: reverse("bk-bagages-label", args=[o.pk]))]

    def get_queryset(self, request):
        return baggage_scope(Baggage.objects.filter(company=request.company), request).select_related("trip", "type", "ticket")

    def label(self, o):
        return f"{o.number} · {o.owner_name}"

    def can_delete(self, o):
        return False, "Un bagage ne se supprime pas : annulez-le"

    def initial(self, request, source=None):
        desk = self.initial_desk(request)
        return {"count": 1, "payment_mode": "CASH", "treasury": desk.pk if desk else None,
                "type": ParcelType.objects.filter(company=request.company, applies_to__in=["ALL", "BAGGAGE"], is_default=True)
                .values_list("pk", flat=True).first()}

    def perform_save(self, request, form, is_new):
        b = form.save(commit=False)
        if is_new:
            b.company = request.company
            if b.ticket_id and not b.owner_name:
                b.owner_name = b.ticket.passenger_name
            return svc.register_baggage(b, request.user, getattr(request, "branch", None), form.cleaned_data.get("price"))
        b.owner_name = b.owner_name.upper()
        b.save()
        return b

    def saved_toast(self, o, is_new):
        return f"Bagage {o.number} enregistré · {o.price:,} XAF".replace(",", " ") if is_new else "Enregistré"

    def extra_urls(self):
        return [path("transport/bagages/choix/", login_required(self.choices_view), name=f"{self.id}-choices"),
                path(f"{self.base}/<uuid:pk>/etiquette/", login_required(self.label_view), name=f"{self.id}-label")]

    def choices_view(self, request):
        self.need(request, ".create")
        trips = trip_scope(Trip.objects.filter(company=request.company, status=Trip.SCHEDULED), request)
        tickets = Ticket.objects.filter(company=request.company, trip__in=trips,
                                       trip_id=uid(request.GET.get("trip")), status__in=["PAID", "RESERVED", "BOARDED"])
        return JsonResponse({"tickets": [{"id": str(t.pk), "label": f"{t.number} · {t.passenger_name} · siège {t.seat_number}",
                                          "owner_name": t.passenger_name, "phone": t.phone} for t in tickets]})

    def label_view(self, request, pk):
        self.need(request, ".read")
        b = self.get_object(request, pk)
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        return render(request, "courier/bag_label.html", {"b": b, "settings": request.company.settings})


class ParcelForm(UiForm):
    departure = forms.ModelChoiceField(label="Départ", queryset=Station.objects.none(),
                                       help_text="Votre agence : seuls ses trajets peuvent être vendus.")
    payment_mode = forms.ChoiceField(label="Mode de paiement")
    price = forms.IntegerField(label="Montant", required=False, min_value=0,
                               help_text="Vide = prix proposé selon le type, le poids, la valeur et la distance.")
    ui = {"departure": {"span": 3}, "to_station": {"span": 3}, "type": {"span": 6},
          "sender_phone": {"span": 3}, "sender_name": {"span": 3, "upper": True}, "sender_id_type": {"span": 3}, "sender_id_number": {"span": 3},
          "recipient_phone": {"span": 3}, "recipient_name": {"span": 3, "upper": True}, "recipient_id_number": {"span": 6},
          "count": {"span": 2}, "declared_value": {"span": 2, "unit": "XAF"}, "weight": {"span": 1}, "weight_unit": {"span": 1},
          "description": {"span": 6, "kind": "textarea", "rows": 3}, "content": {"span": 6, "kind": "textarea", "rows": 3},
          "price": {"span": 2, "unit": "XAF"}, "payment_mode": {"span": 2},
          "treasury": {"span": 2}}

    class Meta:
        model = Parcel
        fields = ["to_station", "type", "sender_phone", "sender_name", "sender_id_type", "sender_id_number", "recipient_phone",
                  "recipient_name", "recipient_id_number", "count", "declared_value", "weight", "weight_unit", "description",
                  "content", "payment_mode", "treasury"]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        c = self.company
        from apps.transport.scope import departure_stations, destinations_from, routes_from
        departures = departure_stations(self.request) if self.request else []
        self.fields["departure"].queryset = Station.objects.filter(pk__in=[s.pk for s in departures])
        self.fields["departure"].empty_label = None
        if departures:
            self.fields["departure"].initial = departures[0].pk
        if len(departures) == 1:
            self.fields["departure"].disabled = True  # locked to the user's agency
        self._routes = {s.pk: routes_from(self.request, s) for s in departures}
        reachable = destinations_from([r for routes in self._routes.values() for r in routes])
        self.fields["to_station"].queryset = Station.objects.filter(pk__in=[s.pk for s in reachable]).order_by("label")
        self.fields["to_station"].label = "Destination"
        self.fields["type"].queryset = ParcelType.objects.filter(company=c, active=True, applies_to__in=["ALL", "PARCEL"])
        self.fields["payment_mode"].choices = payment_choices(c, include_arrival=True)
        self.fields["treasury"].queryset = user_desks(self.request.user) if self.request else Treasury.objects.none()
        self.fields["treasury"].required = False
        self.order_fields(["departure"] + list(self.Meta.fields[:-2]) + ["price", "payment_mode", "treasury"])
        if not self.instance._state.adding:
            for f in ("departure", "to_station", "type", "count", "price", "payment_mode", "treasury", "weight", "weight_unit",
                      "declared_value"):
                self.fields.pop(f, None)
        else:
            client_search(self, {"name": "sender_name", "phone": "sender_phone", "id_type": "sender_id_type",
                                 "id_number": "sender_id_number"})
            client_search(self, {"name": "recipient_name", "phone": "recipient_phone", "id_number": "recipient_id_number"})

    def clean_count(self):
        v = self.cleaned_data.get("count")
        if v is not None and v < 1:
            raise forms.ValidationError("Au moins 1 pièce")
        return v

    def clean(self):
        data = super().clean()
        if not self.instance._state.adding:
            return data
        departure, destination = data.get("departure"), data.get("to_station")
        if departure and destination:
            # The route is found from the agency's departure: no other agency's route can be sold.
            route = next((r for r in self._routes.get(departure.pk, []) if r.serves(destination)), None)
            if route is None:
                self.add_error("to_station", f"Aucun trajet ne relie {departure.short} à {destination.short}")
            else:
                data["route"] = self.instance.route = route
        return data

    def clean_weight(self):
        v = self.cleaned_data.get("weight")
        if v is not None and v <= 0:
            raise forms.ValidationError("Le poids doit être supérieur à 0")
        return v


class ParcelScreen(RegistrationScreen):
    entry_sections = [("Envoi", ["departure", "to_station"]),
                      ("Expéditeur", ["sender_phone", "sender_name", "sender_id_type", "sender_id_number"]),
                      ("Destinataire", ["recipient_phone", "recipient_name", "recipient_id_number"]),
                      ("Colis", ["type", "count", "declared_value", "weight", "weight_unit", "description", "content"]),
                      ("Paiement", ["payment_mode", "price", "treasury"])]
    i18n_ctx = "parcel"  # « Reçu » = statut (Received), pas un reçu de paiement
    id, menu, title, base, function = "bk-colis", "col", "Colis", "transport/colisage/colis", "colis"
    model, form_class = Parcel, ParcelForm
    can_duplicate = False
    status_field = "status"
    status_styles = {"REGISTERED": "out", "SHIPPED": "solid", "RECEIVED": "dash", "DELIVERED": "mute", "CANCELLED": "mute",
                     "LOST": "out", "DAMAGED": "out"}
    filter_values = [("REGISTERED", "Enregistré"), ("SHIPPED", "Expédié"), ("RECEIVED", "Reçu"), ("DELIVERED", "Livré"),
                     ("CANCELLED", "Annulé")]
    search_fields = ["number", "sender_name", "sender_phone", "recipient_name", "recipient_phone"]
    columns = [Col("number", "N° colis", "code", sort="number"), Col("sender_name", "Expéditeur", sort="sender_name"),
               Col("recipient_name", "Destinataire"), Col("type", "Type", "code", value=lambda o: o.type.code),
               Col("to_station", "Destination", value=lambda o: o.to_station.short),
               Col("trip", "Voyage", value=lambda o: o.trip.number if o.trip_id else "—"),
               Col("created_at", "Saisi le", "date", sort="created_at"), Col("price", "Montant", "money", sort="price"),
               Col("status", "Statut", "status")]
    new_label = "Nouveau colis"
    print_documents = (("parcel_receipt", "Reçu de colis"), ("parcel_label", "Étiquette de colis"))
    transitions = [
        Transition("cancel", "Annuler", "x", ["REGISTERED"], lambda o, n, r: svc.cancel_parcel(o, n, r.user), ".cancel",
                   confirm="Le colis est annulé et remboursé (sauf « payé à l'arrivée »)."),
        Transition("lost", "Déclarer perdu", "x", ["SHIPPED", "RECEIVED"], lambda o, n, r: svc.declare(o, "LOST", n, r.user),
                   ".incident", ask="Constat"),
        Transition("damaged", "Déclarer endommagé", "x", ["RECEIVED"], lambda o, n, r: svc.declare(o, "DAMAGED", n, r.user),
                   ".incident", ask="Constat"),
    ]
    row_actions = [Action("receipt", "Imprimer le reçu", "doc", "sheet", lambda s, o: reverse("bk-colis-receipt", args=[o.pk])),
                   Action("track", "Suivi du colis", "clock", "sheet", lambda s, o: reverse("bk-colis-track", args=[o.pk]))]

    def get_queryset(self, request):
        return arrival_scope(Parcel.objects.filter(company=request.company), request).select_related("type", "to_station", "trip")

    def label(self, o):
        return f"{o.number} · {o.recipient_name}"

    def can_delete(self, o):
        return False, "Un colis ne se supprime pas : annulez-le"

    def initial(self, request, source=None):
        desk = self.initial_desk(request)
        return {"count": 1, "weight": 1, "weight_unit": "kg", "payment_mode": "CASH",
                "treasury": desk.pk if desk else None,
                "type": ParcelType.objects.filter(company=request.company, applies_to__in=["ALL", "PARCEL"], is_default=True)
                .values_list("pk", flat=True).first()}

    def perform_save(self, request, form, is_new):
        p = form.save(commit=False)
        if is_new:
            p.company = request.company
            return svc.register_parcel(p, request.user, getattr(request, "branch", None), form.cleaned_data.get("price"))
        p.sender_name, p.recipient_name = p.sender_name.upper(), p.recipient_name.upper()
        p.save()
        return p

    def saved_toast(self, o, is_new):
        return f"Colis {o.number} enregistré · {o.price:,} XAF".replace(",", " ") if is_new else "Enregistré"

    def detail_extra(self, request, o):
        from django.template.loader import render_to_string
        return render_to_string("courier/_track.html", {"p": o, "events": o.events.select_related("trip")})

    def extra_urls(self):
        v = login_required
        return [path(f"{self.base}/<uuid:pk>/recu/", v(self.receipt_view), name=f"{self.id}-receipt"),
                path(f"{self.base}/<uuid:pk>/suivi/", v(self.track_view), name=f"{self.id}-track")]

    def receipt_view(self, request, pk):
        self.need(request, ".read")
        p = self.get_object(request, pk)
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        return render(request, "courier/parcel_receipt.html", {"p": p, "settings": request.company.settings})

    def track_view(self, request, pk):
        self.need(request, ".read")
        p = self.get_object(request, pk)
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        return render(request, "courier/track_sheet.html", {"p": p, "events": p.events.select_related("trip")})


SCREENS = [BaggageScreen(), ParcelScreen()]
