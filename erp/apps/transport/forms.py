from django import forms

from apps.core.models import Branch, Currency
from apps.fleet.models import Partner, Vehicle
from apps.transport.models import Fare, FareClass, OperationType, ParcelNature, ParcelType, Route, SeatMap, Settings, Station, TimeBand, VoyageType, LoyaltyRule
from apps.trips.models import CommissionRule, RoadFeeRule
from apps.ui.forms import NonNegative, UiForm


def company_qs(form, model, **kw):
    return model.objects.filter(company=form.company, **kw)


class SeatMapForm(UiForm):
    seats = forms.IntegerField(label="Nombre de sièges (plan initial)", required=False, min_value=1, max_value=99,
                               help_text="Disposition 2 + 2 générée ; à affiner avec « Dessiner le plan ».")
    ui = {"code": {"span": 2, "upper": True}, "label": {"span": 4}, "seats": {"span": 3}}

    class Meta:
        model = SeatMap
        fields = ["code", "label"]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        if not self.instance._state.adding:
            del self.fields["seats"]


class StationForm(UiForm):
    ui = {"branch": {"span": 2, "empty": "—"}, "code": {"span": 2, "upper": True}, "label": {"span": 2},
          "latitude": {"span": 3}, "longitude": {"span": 3}, "address": {"span": 6}}

    class Meta:
        model = Station
        fields = ["branch", "code", "label", "latitude", "longitude", "address"]
        widgets = {"address": forms.Textarea(attrs={"rows": 2})}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["branch"].queryset = company_qs(self, Branch)


class CodeLabelForm(UiForm):
    ui = {"code": {"span": 2, "upper": True}, "label": {"span": 4}}

    def clean_code(self):
        return (self.cleaned_data["code"] or "").upper()


class FareClassForm(CodeLabelForm):
    class Meta:
        model = FareClass
        fields = ["code", "label"]


class NatureForm(CodeLabelForm):
    class Meta:
        model = ParcelNature
        fields = ["code", "label"]


class ParcelTypeForm(UiForm):
    ui = {"code": {"span": 2, "upper": True}, "label": {"span": 4}, "applies_to": {"span": 2, "kind": "seg"},
          "min_price": {"span": 2, "unit": "XAF"}, "max_price": {"span": 2, "unit": "XAF"}, "is_default": {"span": 3},
          "price_editable": {"span": 3}, "description": {"span": 6}}

    class Meta:
        model = ParcelType
        fields = ["code", "label", "label_en", "max_weight_kg", "max_volume_m3", "applies_to", "min_price", "max_price", "is_default", "price_editable", "description"]
        widgets = {"description": forms.Textarea(attrs={"rows": 2})}

    def clean(self):
        d = super().clean()
        if d.get("max_price") is not None and d.get("min_price") is not None and d["max_price"] < d["min_price"]:
            self.add_error("max_price", "Le maximum doit être ≥ au minimum")
        return d


class RouteForm(UiForm):
    stops = forms.ModelMultipleChoiceField(label="Escales", queryset=Station.objects.none(), required=False,
                                           help_text="Cliquez les escales dans l'ordre du parcours.")
    ui = {"code": {"span": 2, "upper": True}, "label": {"span": 2}, "distance_km": {"span": 2, "unit": "km"},
          "from_station": {"span": 3}, "to_station": {"span": 3}, "stops": {"span": 6}}

    class Meta:
        model = Route
        fields = ["code", "label", "distance_km", "from_station", "to_station"]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        st = company_qs(self, Station, active=True)
        for f in ("from_station", "to_station", "stops"):
            self.fields[f].queryset = st
        if not self.instance._state.adding and not self.is_bound:
            self.initial["stops"] = [s.pk for s in self.instance.stop_stations()]
        self.stop_order = [s.pk for s in self.instance.stop_stations()] if not self.instance._state.adding else []

    def clean(self):
        d = super().clean()
        a, b = d.get("from_station"), d.get("to_station")
        if a and b and a == b:
            self.add_error("to_station", "La station d'arrivée doit différer du départ")
        for s in d.get("stops") or []:
            if s in (a, b):
                self.add_error("stops", "Une escale ne peut pas être le départ ou l'arrivée")
                break
        return d


class FareForm(UiForm):
    currency = forms.ChoiceField(label="Devise")
    ui = {"route": {"span": 2}, "from_station": {"span": 2}, "to_station": {"span": 2}, "fare_class": {"span": 2},
          "trip_type": {"span": 4, "kind": "seg"}, "price": {"span": 2}, "currency": {"span": 2}, "valid_from": {"span": 2}, "valid_to": {"span": 2}, "vat_rate": {"span": 2, "unit": "%"},
          "transit_fee": {"span": 2, "unit": "XAF"}, "active": {"span": 6}}

    class Meta:
        model = Fare
        fields = ["route", "from_station", "to_station", "fare_class", "trip_type", "price", "currency", "vat_rate", "transit_fee", "valid_from", "valid_to", "active"]
        widgets = {"valid_from": forms.DateInput(attrs={"type": "date"}), "valid_to": forms.DateInput(attrs={"type": "date"})}
        labels = {"from_station": "Départ", "to_station": "Destination"}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["route"].queryset = company_qs(self, Route)
        st = company_qs(self, Station)
        self.fields["from_station"].queryset = st
        self.fields["to_station"].queryset = st
        self.fields["fare_class"].queryset = company_qs(self, FareClass)
        self.fields["from_station"].required = False
        local = getattr(getattr(self.company, "settings", None), "local_currency_code", "XAF") or "XAF"
        codes = list(Currency.objects.filter(company=self.company, is_active=True).values_list("code", flat=True))
        self.fields["currency"].choices = [(c, c) for c in dict.fromkeys([local] + codes)]
        if self.instance._state.adding:
            self.initial.setdefault("currency", local)

    def clean(self):
        data = super().clean()
        if data.get("valid_from") and data.get("valid_to") and data["valid_to"] < data["valid_from"]:
            self.add_error("valid_to", "La fin doit suivre le début")
        return data


class RuleForm(UiForm):
    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        for f, m in (("route", Route), ("from_station", Station), ("to_station", Station), ("fare_class", FareClass),
                     ("partner", Partner), ("seat_map", SeatMap), ("vehicle", Vehicle)):
            if f in self.fields:
                self.fields[f].queryset = company_qs(self, m)
                self.fields[f].empty_label = "Tous"


class CommissionForm(RuleForm):
    ui = {"route": {"span": 3}, "from_station": {"span": 3}, "to_station": {"span": 3}, "fare_class": {"span": 3},
          "partner": {"span": 2}, "seat_map": {"span": 2}, "vehicle": {"span": 2}, "priority": {"span": 2},
          "rate": {"span": 2, "unit": "%"}, "active": {"span": 2}}

    class Meta:
        model = CommissionRule
        fields = ["route", "from_station", "to_station", "fare_class", "partner", "seat_map", "vehicle", "priority", "rate", "active"]


class RoadFeeForm(RuleForm):
    ui = {"fee_type": {"span": 6}, "route": {"span": 3}, "from_station": {"span": 3}, "to_station": {"span": 3},
          "fare_class": {"span": 3}, "partner": {"span": 2}, "seat_map": {"span": 2}, "vehicle": {"span": 2},
          "priority": {"span": 2}, "amount": {"span": 2, "unit": "XAF"}, "active": {"span": 2}}

    class Meta:
        model = RoadFeeRule
        fields = ["fee_type", "route", "from_station", "to_station", "fare_class", "partner", "seat_map", "vehicle",
                  "priority", "amount", "active"]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["fee_type"].queryset = company_qs(self, OperationType, group="TRIP", kind="EXPENSE", active=True)


class OperationTypeForm(UiForm):
    ui = {"kind": {"span": 2, "kind": "seg"}, "group": {"span": 2}, "code": {"span": 2, "upper": True}, "label": {"span": 3},
          "gl_account": {"span": 3}, "default_amount": {"span": 2, "unit": "XAF"}, "receipt_required": {"span": 2},
          "active": {"span": 2}}

    class Meta:
        model = OperationType
        fields = ["kind", "group", "code", "label", "gl_account", "default_amount", "receipt_required", "active"]


SETTINGS_SECTIONS = [
    ("Numérotation", "%a = code agence, %n = numéro séquentiel complété à la taille, %y = année sur 2 chiffres. "
                     "« Dernier n° » sert à reprendre la numérotation après une panne (en avant seulement).",
     ["ticket_format", "ticket_size", "last_ticket", "baggage_format", "baggage_size", "last_baggage", "parcel_format",
      "parcel_size", "last_parcel", "trip_format", "trip_size", "last_trip", "customer_format", "customer_size",
      "session_format", "session_size", "explanation_format", "explanation_size"]),
    ("Fidélité", "", ["loyalty_enabled", "points_one_way", "points_return", "points_for_gift", "gift_label"]),
    ("Archivage", "Au-delà du délai, les éléments terminés quittent les listes (« Archives »).",
     ["archiving_enabled", "archive_days_trip", "archive_days_ticket", "archive_days_baggage", "archive_days_parcel"]),
    ("Comptes comptables (Equilibra)", "", ["gl_ticket", "gl_baggage", "gl_parcel", "gl_third_party", "gl_commission",
                                              "gl_retention", "gl_surplus", "gl_shortage"]),
    ("Caisse", "Au-delà des seuils, une demande d'explication est créée à la fermeture.",
     ["label_session_open", "label_session_close", "surplus_tolerance", "shortage_tolerance", "explanation_due_hours",
      "max_pending_explanations", "subject_surplus", "subject_shortage"]),
    ("Vente", "", ["auto_print_ticket", "auto_sms", "ticket_expiry_days", "return_validity_days", "return_change_fee", "departure_delay_hours", "arrival_delay_hours", "late_tolerance_minutes", "release_unpaid_minutes",
                   "unpaid_reservations_per_trip", "default_transit_fee", "free_baggage_kg", "predeparture_check_required",
                   "driver_required", "courier_vat_rate"]),
    ("Annulation des billets", "Pénalité retenue sur le montant payé ; un voyage annulé par la compagnie est remboursé sans pénalité.",
     ["penalty_over_24h", "penalty_under_24h", "penalty_after_departure"]),
    ("Tarification des colis et bagages", "Prix proposé = minimum du type + kg supplémentaires + part de la valeur, "
                                          "× coefficient au-delà du seuil de distance, arrondi à 500 et borné par le type.",
     ["parcel_price_per_kg", "parcel_value_rate", "parcel_long_distance_km", "parcel_long_distance_factor",
      "baggage_extra_piece_price"]),
]


class SettingsForm(NonNegative, forms.ModelForm):
    last_ticket = forms.IntegerField(label="Dernier n° billet", min_value=0, required=False)
    last_baggage = forms.IntegerField(label="Dernier n° bagage", min_value=0, required=False)
    last_parcel = forms.IntegerField(label="Dernier n° colis", min_value=0, required=False)
    last_trip = forms.IntegerField(label="Dernier n° voyage", min_value=0, required=False)

    class Meta:
        model = Settings
        fields = [f for _t, _d, fs in SETTINGS_SECTIONS for f in fs if not f.startswith("last_")]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        for name, f in self.fields.items():
            f.error_messages["required"] = "Ce champ est requis"
            if isinstance(f.widget, forms.CheckboxInput):
                f.widget.attrs["class"] = "sw"
                continue
            cls = "in"
            if isinstance(f, (forms.IntegerField, forms.DecimalField)):
                cls += " num"
            if name in ("gift_label", "label_session_open", "label_session_close", "subject_surplus", "subject_shortage"):
                cls += " wide"
            f.widget.attrs.update({"class": cls, "aria-label": f.label})

    def clean(self):
        d = super().clean()
        for k in ("ticket_format", "baggage_format", "parcel_format", "trip_format", "customer_format", "session_format",
                  "explanation_format"):
            if d.get(k) and "%n" not in d[k]:
                self.add_error(k, "Le format doit contenir %n")
        self._check_accounts(d)
        return d

    GL_FIELDS = ("gl_ticket", "gl_baggage", "gl_parcel", "gl_third_party", "gl_commission", "gl_retention", "gl_surplus",
                 "gl_shortage")

    def _check_accounts(self, d):
        """Un compte saisi doit être un numéro, et exister dans le plan comptable quand Equilibra est installé
        (seuls les comptes modifiés sont contrôlés : une valeur par défaut inchangée ne bloque pas l'enregistrement)."""
        from apps.iam.services.privileges import _module_status
        company = self.instance.company
        with_chart = _module_status(company.pk).get("ACCOUNTING") not in (None, "UNINSTALLED")
        if with_chart:
            from apps.accounting.services import resolve_account
        for k in self.GL_FIELDS:
            v = (d.get(k) or "").strip()
            if not v or k not in self.changed_data:
                continue
            if not v.isdigit():
                self.add_error(k, "Numéro de compte : chiffres uniquement")
            elif with_chart and resolve_account(company, v) is None:
                self.add_error(k, "Compte introuvable dans le plan comptable")

    def sections(self):
        return [{"title": t, "foot": d, "rows": [self[f] for f in fs]} for t, d, fs in SETTINGS_SECTIONS]


class TimeBandForm(CodeLabelForm):
    class Meta:
        model = TimeBand
        fields = ["code", "label", "start_time", "end_time", "display_order", "active"]
        widgets = {"start_time": forms.TimeInput(attrs={"type": "time"}), "end_time": forms.TimeInput(attrs={"type": "time"})}


class VoyageTypeForm(CodeLabelForm):
    class Meta:
        model = VoyageType
        fields = ["code", "label", "is_default", "active"]


class LoyaltyRuleForm(UiForm):
    class Meta:
        model = LoyaltyRule
        fields = ["label", "points_one_way", "points_return", "points_for_gift", "gift_label", "valid_from", "valid_to", "priority", "active"]
        widgets = {"valid_from": forms.DateInput(attrs={"type": "date"}), "valid_to": forms.DateInput(attrs={"type": "date"})}
