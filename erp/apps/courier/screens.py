"""G-Booking › Bagages, Colisage."""
from django import forms
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.urls import path, reverse
from django.utils import timezone

from apps.core.errors import BusinessError
from apps.courier import services as svc
from apps.courier.models import Baggage, Parcel
from apps.ticketing.models import Ticket
from apps.transport.models import ParcelNature, ParcelType, Route, Station
from apps.transport.screens import BkScreen
from apps.transport.scope import arrival_scope, scope
from apps.treasury.models import Treasury
from apps.treasury.services import user_desks
from apps.trips.models import Trip
from apps.ui.crud import Action, Col, Transition, is_fetch
from apps.ui.forms import UiForm

MODES = [("CASH", "Espèces"), ("MOMO", "Mobile Money"), ("TRANSFER", "Virement"), ("GIFT", "Gratuit")]


class BaggageForm(UiForm):
    price = forms.IntegerField(label="Montant", required=False, min_value=0,
                               help_text="Vide = calculé (franchise avec billet, puis prix par pièce).")
    ui = {"trip": {"span": 3}, "ticket": {"span": 3, "empty": "Sans billet"}, "owner_name": {"span": 3, "upper": True},
          "phone": {"span": 3}, "type": {"span": 2}, "count": {"span": 1}, "declared_value": {"span": 1},
          "price": {"span": 2, "unit": "XAF"}, "description": {"span": 6}, "payment_mode": {"span": 3},
          "treasury": {"span": 3}}

    class Meta:
        model = Baggage
        fields = ["trip", "ticket", "owner_name", "phone", "type", "count", "declared_value", "description", "payment_mode",
                  "treasury"]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        c = self.company
        trips = Trip.objects.filter(company=c, status=Trip.SCHEDULED).select_related("route").order_by("departs_at")
        self.fields["trip"].queryset = trips
        self.fields["trip"].label_from_instance = lambda t: f"{t.number} · {t.route.code} · {timezone.localtime(t.departs_at):%d/%m %H:%M}"
        self.fields["ticket"].queryset = Ticket.objects.filter(company=c, trip__in=trips, status__in=["PAID", "RESERVED", "BOARDED"])
        self.fields["ticket"].label_from_instance = lambda t: f"{t.number} · {t.passenger_name} · siège {t.seat_number}"
        self.fields["type"].queryset = ParcelType.objects.filter(company=c, active=True, applies_to__in=["ALL", "BAGGAGE"])
        self.fields["payment_mode"].choices = MODES
        self.fields["treasury"].queryset = user_desks(self.request.user) if self.request else Treasury.objects.none()
        self.fields["treasury"].required = False
        self.order_fields(["trip", "ticket", "owner_name", "phone", "type", "count", "declared_value", "price", "description",
                           "payment_mode", "treasury"])
        if not self.instance._state.adding:
            for f in ("trip", "ticket", "type", "count", "price", "payment_mode", "treasury"):
                self.fields.pop(f, None)

    def clean_count(self):
        v = self.cleaned_data.get("count")
        if v is not None and v < 1:
            raise forms.ValidationError("Au moins 1 pièce")
        return v


def _bag(fn):
    return lambda o, note, request: fn(o, note, request.user)


class BaggageScreen(BkScreen):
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
    transitions = [
        Transition("load", "Charger", "box", ["REGISTERED"], _bag(svc.load_baggage), ".load"),
        Transition("arrive", "Marquer arrivé", "check", ["LOADED"], _bag(svc.arrive_baggage), ".load"),
        Transition("withdraw", "Remettre au voyageur", "user", ["ARRIVED"], _bag(svc.withdraw_baggage), ".withdraw",
                   ask="N° de pièce de la personne qui retire"),
        Transition("cancel", "Annuler", "x", ["REGISTERED"], lambda o, n, r: svc.cancel_baggage(o, r.user), ".cancel",
                   confirm="Le bagage est annulé et son montant remboursé depuis votre session ouverte."),
    ]
    row_actions = [Action("label", "Imprimer l'étiquette", "doc", "sheet", lambda s, o: reverse("bk-bagages-label", args=[o.pk]))]

    def get_queryset(self, request):
        return scope(Baggage.objects.filter(company=request.company), request).select_related("trip", "type", "ticket")

    def label(self, o):
        return f"{o.number} · {o.owner_name}"

    def can_delete(self, o):
        return False, "Un bagage ne se supprime pas : annulez-le"

    def initial(self, request, source=None):
        desks = user_desks(request.user)
        return {"count": 1, "payment_mode": "CASH", "treasury": desks[0].pk if desks else None,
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
        return [path(f"{self.base}/<uuid:pk>/etiquette/", login_required(self.label_view), name=f"{self.id}-label")]

    def label_view(self, request, pk):
        self.need(request, ".read")
        b = self.get_object(request, pk)
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        return render(request, "courier/bag_label.html", {"b": b, "settings": request.company.settings})


class ParcelForm(UiForm):
    price = forms.IntegerField(label="Montant", required=False, min_value=0,
                               help_text="Vide = prix proposé selon le type, le poids, la valeur et la distance.")
    ui = {"route": {"span": 3}, "to_station": {"span": 3}, "type": {"span": 3}, "nature": {"span": 3},
          "sender_phone": {"span": 3}, "sender_name": {"span": 3, "upper": True}, "sender_id_number": {"span": 6},
          "recipient_phone": {"span": 3}, "recipient_name": {"span": 3, "upper": True}, "recipient_id_number": {"span": 6},
          "count": {"span": 2}, "declared_value": {"span": 2, "unit": "XAF"}, "weight": {"span": 1}, "weight_unit": {"span": 1},
          "description": {"span": 3}, "content": {"span": 3}, "price": {"span": 2, "unit": "XAF"}, "payment_mode": {"span": 2},
          "treasury": {"span": 2}}

    class Meta:
        model = Parcel
        fields = ["route", "to_station", "type", "nature", "sender_phone", "sender_name", "sender_id_number", "recipient_phone",
                  "recipient_name", "recipient_id_number", "count", "declared_value", "weight", "weight_unit", "description",
                  "content", "payment_mode", "treasury"]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        c = self.company
        self.fields["route"].queryset = Route.objects.filter(company=c, active=True)
        self.fields["to_station"].queryset = Station.objects.filter(company=c, active=True)
        self.fields["type"].queryset = ParcelType.objects.filter(company=c, active=True, applies_to__in=["ALL", "PARCEL"])
        self.fields["nature"].queryset = ParcelNature.objects.filter(company=c, active=True)
        self.fields["treasury"].queryset = user_desks(self.request.user) if self.request else Treasury.objects.none()
        self.fields["treasury"].required = False
        self.order_fields(list(self.Meta.fields[:-2]) + ["price", "payment_mode", "treasury"])
        if not self.instance._state.adding:
            for f in ("route", "to_station", "type", "count", "price", "payment_mode", "treasury", "weight", "weight_unit",
                      "declared_value"):
                self.fields.pop(f, None)

    def clean_count(self):
        v = self.cleaned_data.get("count")
        if v is not None and v < 1:
            raise forms.ValidationError("Au moins 1 pièce")
        return v

    def clean_weight(self):
        v = self.cleaned_data.get("weight")
        if v is not None and v <= 0:
            raise forms.ValidationError("Le poids doit être supérieur à 0")
        return v


class ParcelScreen(BkScreen):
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
    steps = [("Envoi", ["route", "to_station", "type", "nature"]),
             ("Expéditeur", ["sender_phone", "sender_name", "sender_id_number"]),
             ("Destinataire", ["recipient_phone", "recipient_name", "recipient_id_number"]),
             ("Colis et paiement", ["count", "declared_value", "weight", "weight_unit", "description", "content", "price",
                                    "payment_mode", "treasury"])]
    columns = [Col("number", "N° colis", "code", sort="number"), Col("sender_name", "Expéditeur", sort="sender_name"),
               Col("recipient_name", "Destinataire"), Col("type", "Type", "code", value=lambda o: o.type.code),
               Col("to_station", "Destination", value=lambda o: o.to_station.short),
               Col("trip", "Voyage", value=lambda o: o.trip.number if o.trip_id else "—"),
               Col("created_at", "Saisi le", "date", sort="created_at"), Col("price", "Montant", "money", sort="price"),
               Col("status", "Statut", "status")]
    new_label = "Nouveau colis"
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
        desks = user_desks(request.user)
        return {"count": 1, "weight": 1, "weight_unit": "kg", "payment_mode": "CASH",
                "treasury": desks[0].pk if desks else None,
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
