from datetime import datetime, time

from django import forms
from django.utils import timezone

from apps.fleet.models import CrewMember, Vehicle
from apps.transport.models import FareClass, Route, SeatMap, TimeBand, VoyageType
from apps.treasury.models import Treasury
from apps.trips.models import WEEKDAYS, ScheduleSlot, Trip
from apps.ui.forms import UiForm


class ScheduleForm(UiForm):
    weekdays = forms.MultipleChoiceField(label="Jours", choices=[(str(k), v) for k, v in WEEKDAYS])
    ui = {"route": {"span": 3}, "fare_class": {"span": 3}, "seat_map": {"span": 3}, "vehicle": {"span": 3, "empty": "À affecter"},
          "weekdays": {"span": 6}, "departs_at": {"span": 2}, "arrives_at": {"span": 2}, "status": {"span": 2, "kind": "seg"},
          "crew": {"span": 6}}

    class Meta:
        model = ScheduleSlot
        fields = ["route", "fare_class", "seat_map", "vehicle", "time_band", "voyage_type", "valid_from", "valid_to", "weekdays", "departs_at", "arrives_at", "status", "crew"]
        widgets = {"valid_from": forms.DateInput(attrs={"type": "date"}), "valid_to": forms.DateInput(attrs={"type": "date"}), "departs_at": forms.TimeInput(attrs={"type": "time"}), "arrives_at": forms.TimeInput(attrs={"type": "time"})}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        c = self.company
        self.fields["time_band"].queryset = TimeBand.objects.filter(company=c, active=True)
        self.fields["voyage_type"].queryset = VoyageType.objects.filter(company=c, active=True)
        self.fields["route"].queryset = Route.objects.filter(company=c, active=True)
        self.fields["fare_class"].queryset = FareClass.objects.filter(company=c, active=True)
        self.fields["seat_map"].queryset = SeatMap.objects.filter(company=c, active=True)
        self.fields["vehicle"].queryset = Vehicle.objects.filter(company=c, status=Vehicle.IN_SERVICE)
        self.fields["crew"].queryset = CrewMember.objects.filter(company=c, status="ACTIVE")
        self.fields["crew"].required = False
        self.fields["weekdays"].error_messages["required"] = "Choisissez au moins un jour"
        if not self.instance._state.adding and not self.is_bound:
            self.initial["weekdays"] = [str(x) for x in self.instance.weekdays or []]

    def clean(self):
        data = super().clean()
        if data.get("valid_from") and data.get("valid_to") and data["valid_to"] < data["valid_from"]:
            self.add_error("valid_to", "La fin doit suivre le début")
        band = data.get("time_band")
        if band and data.get("departs_at") and not band.contains(data["departs_at"]):
            self.add_error("departs_at", "Le départ doit appartenir à la plage horaire")
        return data


class TripForm(UiForm):
    dep_date = forms.DateField(label="Date de départ", widget=forms.DateInput(attrs={"type": "date"}))
    dep_time = forms.TimeField(label="Heure de départ", widget=forms.TimeInput(attrs={"type": "time"}))
    arr_date = forms.DateField(label="Date d'arrivée", required=False, widget=forms.DateInput(attrs={"type": "date"}))
    arr_time = forms.TimeField(label="Heure d'arrivée", required=False, widget=forms.TimeInput(attrs={"type": "time"}))
    blocked = forms.CharField(label="Sièges bloqués", required=False,
                              help_text="Ex. 1, 2, 14 : non vendus tant qu’ils restent ici. Retirez un numéro pour le débloquer.")
    ui = {"route": {"span": 3}, "fare_class": {"span": 3}, "seat_map": {"span": 3}, "vehicle": {"span": 3, "empty": "À affecter"},
          "dep_date": {"span": 3}, "dep_time": {"span": 3}, "arr_date": {"span": 3, "help": "Vide = calculée selon la distance."},
          "arr_time": {"span": 3}, "code": {"span": 2, "help": "Auto : 07H00YDE181126"},
          "retention_rate": {"span": 2, "unit": "%"}, "status_mode": {"span": 2, "kind": "seg"},
          "road_fee_mode": {"span": 3, "kind": "seg"}, "road_fee_treasury": {"span": 3, "show_if": "road_fee_mode=AUTO", "req_if": True},
          "seats_on_sale": {"span": 2, "help": "Vide = toutes les places du plan."}, "reservations_allowed": {"span": 2},
          "blocked": {"span": 2}, "seat_assignment": {"span": 6, "kind": "seg",
                                                       "help": "Automatique : 1, 2, 3… jusqu’au dernier siège. Manuel : le guichet choisit le siège."},
          "crew": {"span": 6}}

    class Meta:
        model = Trip
        fields = ["route", "fare_class", "seat_map", "vehicle", "time_band", "voyage_type", "code", "retention_rate", "status_mode", "road_fee_mode",
                  "road_fee_treasury", "seats_on_sale", "reservations_allowed", "seat_assignment", "crew"]
        labels = {"seats_on_sale": "Places en vente", "reservations_allowed": "Réservations sans paiement"}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        c = self.company
        self.fields["time_band"].queryset = TimeBand.objects.filter(company=c, active=True)
        self.fields["voyage_type"].queryset = VoyageType.objects.filter(company=c, active=True)
        self.fields["route"].queryset = Route.objects.filter(company=c, active=True)
        self.fields["fare_class"].queryset = FareClass.objects.filter(company=c, active=True)
        self.fields["seat_map"].queryset = SeatMap.objects.filter(company=c, active=True)
        self.fields["vehicle"].queryset = Vehicle.objects.filter(company=c, status=Vehicle.IN_SERVICE)
        self.fields["road_fee_treasury"].queryset = Treasury.objects.filter(company=c, active=True, kind=Treasury.CASH)
        self.fields["crew"].queryset = CrewMember.objects.filter(company=c, status="ACTIVE")
        for f in ("crew", "seats_on_sale", "code"):
            self.fields[f].required = False
        self.order_fields(["route", "fare_class", "seat_map", "vehicle", "time_band", "voyage_type", "dep_date", "dep_time", "arr_date", "arr_time", "code",
                           "retention_rate", "status_mode", "road_fee_mode", "road_fee_treasury", "seats_on_sale",
                           "reservations_allowed", "blocked", "seat_assignment", "crew"])
        t = self.instance
        if not t._state.adding and not self.is_bound:
            d, a = timezone.localtime(t.departs_at), timezone.localtime(t.arrives_at)
            self.initial.update(dep_date=d.date(), dep_time=d.time().replace(second=0, microsecond=0), arr_date=a.date(),
                                arr_time=a.time().replace(second=0, microsecond=0),
                                blocked=", ".join(str(x) for x in t.blocked_seats or []))

    def clean_seats_on_sale(self):
        return self.cleaned_data.get("seats_on_sale") or 0

    def clean(self):
        d = super().clean()
        tz = timezone.get_current_timezone()
        band = d.get("time_band")
        if band and d.get("dep_time") and not band.contains(d["dep_time"]):
            self.add_error("dep_time", "Le départ doit appartenir à la plage horaire")
        if d.get("dep_date") and d.get("dep_time"):
            d["departs_at"] = timezone.make_aware(datetime.combine(d["dep_date"], d["dep_time"]), tz)
            if d.get("arr_date") and d.get("arr_time"):
                d["arrives_at"] = timezone.make_aware(datetime.combine(d["arr_date"], d["arr_time"]), tz)
                if d["arrives_at"] <= d["departs_at"]:
                    self.add_error("arr_time", "L'arrivée doit suivre le départ")
        d["blocked_list"] = [int(x) for x in (d.get("blocked") or "").replace(";", ",").split(",") if x.strip().isdigit()]
        return d


class GenerateForm(forms.Form):
    route = forms.ModelChoiceField(label="Trajet", queryset=Route.objects.none(), required=False, empty_label="Tous les trajets")
    fare_class = forms.ModelChoiceField(label="Catégorie", queryset=FareClass.objects.none(), required=False, empty_label="Toutes")
    status_mode = forms.ChoiceField(label="Statut", choices=Trip.MODES, initial="AUTO")
    date_from = forms.DateField(label="Date début", widget=forms.DateInput(attrs={"type": "date"}))
    date_to = forms.DateField(label="Date fin", widget=forms.DateInput(attrs={"type": "date"}))

    def __init__(self, *a, company=None, **kw):
        super().__init__(*a, **kw)
        self.fields["route"].queryset = Route.objects.filter(company=company, active=True)
        self.fields["fare_class"].queryset = FareClass.objects.filter(company=company, active=True)
        self.ui = {"route": {"span": 6}, "fare_class": {"span": 3}, "status_mode": {"span": 3}, "date_from": {"span": 3},
                   "date_to": {"span": 3}}
