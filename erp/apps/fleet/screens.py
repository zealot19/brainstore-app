"""G-Booking › Configuration : partenaires, véhicules, documents, pannes, personnels."""
from datetime import timedelta

from django import forms
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.urls import path, reverse
from django.utils import timezone

from apps.core.errors import BusinessError
from apps.core.models import Branch
from apps.fleet.models import Breakdown, CrewMember, Partner, Vehicle, VehicleDocument
from apps.transport.models import SeatMap
from apps.transport.screens import BkScreen
from apps.transport.services import bk_emit
from apps.ui.crud import Action, Col, Transition, is_fetch
from apps.ui.forms import UiForm
from apps.fleet.forms import FleetForm
from apps.fleet.catalog_models import warning_days


class PartnerForm(FleetForm):
    ui = {"branch": {"span": 2}, "code": {"span": 2, "upper": True}, "label": {"span": 2}, "kind": {"span": 2, "kind": "seg"},
          "gl_account": {"span": 2}, "retention_rate": {"span": 2, "unit": "%"}, "is_own_fleet": {"span": 6},
          "po_box": {"span": 2}, "phone": {"span": 2}, "email": {"span": 2}, "tax_id": {"span": 2}, "trade_register": {"span": 2},
          "address": {"span": 6}}

    class Meta:
        model = Partner
        fields = ["branch", "code", "label", "kind", "gl_account", "retention_rate", "is_own_fleet", "po_box", "phone",
                  "email", "tax_id", "trade_register", "address"]
        widgets = {"address": forms.Textarea(attrs={"rows": 2})}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["branch"].queryset = Branch.objects.filter(company=self.company)


class PartnerScreen(BkScreen):
    id, menu, title, base, function = "bk-partenaires", "t-conf", "Partenaires", "transport/configuration/partenaires", "partenaires"
    model, form_class = Partner, PartnerForm
    search_fields = ["code", "label", "phone", "tax_id"]
    columns = [Col("code", "Code", "code", sort="code"), Col("label", "Nom", sort="label"), Col("kind", "Type", "chip"),
               Col("rate", "Taux retenu", value=lambda o: "Flotte propre" if o.is_own_fleet else f"{o.retention_rate:g} %"),
               Col("balance", "Solde", "money", value=lambda o: _balance(o))]
    row_actions = [Action("stmt", "Relevé du partenaire", "doc", "sheet", lambda s, o: reverse("bk-partenaires-statement", args=[o.pk]))]

    def label(self, o):
        return o.label

    def perform_save(self, request, form, is_new):
        o = form.save(commit=False)
        o.code = o.code.upper()
        if is_new:
            o.company = request.company
        self.check_code(request, o, Partner)
        o.save()
        bk_emit("partenaires", "create" if is_new else "edit", obj=o, label=f"Partenaire {o.code}")
        return o

    def can_delete(self, o):
        return (False, "Propriétaire de véhicules") if o.vehicles.exists() else (True, "")

    def extra_urls(self):
        return [path(f"{self.base}/<uuid:pk>/releve/", login_required(self.statement_view), name=f"{self.id}-statement")]

    def statement_view(self, request, pk):
        from apps.trips.models import Trip
        from apps.trips.services import ledger
        self.need(request, ".read")
        p = self.get_object(request, pk)
        rows = []
        for t in Trip.objects.filter(vehicle__partner=p, status=Trip.ARRIVED).select_related("vehicle", "route").order_by("departs_at"):
            rows.append((t, ledger(t)))
        tot = {k: sum(L[k] for _t, L in rows) for k in ("gross", "commission", "fees", "partner_net")}
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        return render(request, "fleet/statement.html", {"p": p, "rows": rows, "tot": tot, "balance": _balance(p),
                                                        "n_vehicles": p.vehicles.count()})


def _balance(p):
    from apps.trips.services import partner_balance
    return 0 if p.is_own_fleet else partner_balance(p)


class VehicleForm(FleetForm):
    ui = {"plate": {"span": 2, "upper": True}, "name": {"span": 2}, "brand": {"span": 2}, "kind": {"span": 2},
          "fuel": {"span": 2, "kind": "seg"}, "tank_litres": {"span": 2, "unit": "L"}, "partner": {"span": 3},
          "seat_map": {"span": 3}, "retention_rate": {"span": 3, "unit": "%"}, "odometer_km": {"span": 3, "unit": "km"}}

    class Meta:
        model = Vehicle
        fields = ["plate", "name", "brand", "kind", "fuel", "tank_litres", "partner", "seat_map", "retention_rate", "odometer_km", "code", "color", "vin", "manufacture_year", "registration_date", "brand_catalog", "vehicle_model", "category", "fuel_type", "transmission", "traction", "doors", "horsepower", "payload_kg", "parking", "tags", "catalog_value", "purchase_value", "residual_value", "fiscal_horsepower", "ticket_retention_rate", "parcel_retention_rate", "baggage_retention_rate"]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["partner"].queryset = Partner.objects.filter(company=self.company)
        self.fields["seat_map"].queryset = SeatMap.objects.filter(company=self.company, active=True)


def _out(o, note, request):
    if o.status != Vehicle.IN_SERVICE:
        raise BusinessError("STATUS_INCOMPATIBLE")
    o.status, o.out_of_service_reason = Vehicle.OUT_OF_SERVICE, note
    o.save(update_fields=["status", "out_of_service_reason"])
    bk_emit("vehicules", "update", obj=o, label=f"Mis hors service · {note}")


def _in(o, note, request):
    o.status, o.out_of_service_reason = Vehicle.IN_SERVICE, ""
    o.save(update_fields=["status", "out_of_service_reason"])
    bk_emit("vehicules", "update", obj=o, label="Remis en service")


class VehicleScreen(BkScreen):
    id, menu, title, base, function = "bk-vehicules", "t-conf", "Véhicules", "transport/configuration/vehicules", "vehicules"
    model, form_class = Vehicle, VehicleForm
    status_field = "status"
    status_styles = {"IN_SERVICE": "solid", "OUT_OF_SERVICE": "mute"}
    search_fields = ["plate", "name", "brand"]
    columns = [Col("plate", "Immatriculation", "code", sort="plate"), Col("name", "Désignation", sort="name"),
               Col("brand", "Marque"), Col("seat_map", "Plan", value=lambda o: o.seat_map.code),
               Col("partner", "Partenaire", value=lambda o: o.partner.code),
               Col("docs", "Documents", value=lambda o: _doc_summary(o)),
               Col("status", "Statut", "status", value=lambda o: "En panne" if o.has_open_breakdown() else o.get_status_display())]
    transitions = [Transition("out", "Mettre hors service", "x", ["IN_SERVICE"], _out, ".edit", ask="Motif"),
                   Transition("in", "Remettre en service", "check", ["OUT_OF_SERVICE"], _in, ".edit")]

    def get_queryset(self, request):
        return Vehicle.objects.filter(company=request.company).select_related("partner", "seat_map").order_by("plate")

    def status_label(self, obj):
        return "En panne" if obj.has_open_breakdown() else obj.get_status_display()

    def perform_save(self, request, form, is_new):
        o = form.save(commit=False)
        o.plate = o.plate.upper().strip()
        if is_new:
            o.company = request.company
        self.check_code(request, o, Vehicle, field="plate")
        o.save()
        form.save_m2m()
        bk_emit("vehicules", "create" if is_new else "edit", obj=o, label=f"Véhicule {o.plate}")
        return o

    def can_delete(self, o):
        return (False, "Véhicule utilisé par des voyages") if o.trips.exists() else (True, "")


def _doc_summary(v):
    states = [d.state for d in v.documents.all()]
    if "EXPIRED" in states:
        return "Expiré"
    if "TO_RENEW" in states:
        return "À renouveler"
    return f"{len(states)} à jour" if states else "Aucun"


class DocumentForm(FleetForm):
    ui = {"vehicle": {"span": 3}, "kind": {"span": 3}, "number": {"span": 2}, "issued_on": {"span": 2}, "expires_on": {"span": 2}}

    class Meta:
        model = VehicleDocument
        fields = ["vehicle", "document_type", "kind", "number", "issued_on", "expires_on"]
        widgets = {"issued_on": forms.DateInput(attrs={"type": "date"}), "expires_on": forms.DateInput(attrs={"type": "date"})}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["vehicle"].queryset = Vehicle.objects.filter(company=self.company)

    def clean(self):
        d = super().clean()
        if d.get("issued_on") and d.get("expires_on") and d["expires_on"] <= d["issued_on"]:
            self.add_error("expires_on", "L'expiration doit suivre la délivrance")
        return d


class DocumentScreen(BkScreen):
    id, menu, title, base, function = "bk-documents", "t-conf", "Documents", "transport/configuration/documents", "documents"
    model, form_class = VehicleDocument, DocumentForm
    status_field = "state"
    status_styles = {"VALID": "solid", "TO_RENEW": "dash", "EXPIRED": "out", "PERMANENT": "mute"}
    search_fields = ["vehicle__plate", "number"]
    columns = [Col("vehicle", "Véhicule", "code", value=lambda o: o.vehicle.plate, sort="vehicle__plate"),
               Col("kind", "Document", value=lambda o: str(o.document_type) if o.document_type_id else o.get_kind_display()), Col("number", "N°"), Col("issued_on", "Délivré le", "date"),
               Col("expires_on", "Expire le", "date", sort="expires_on"),
               Col("state", "État", "status", value=lambda o: o.state_label)]

    def _window(self, request):
        today = timezone.localdate()
        return today, today + timedelta(days=warning_days(request.company.pk))

    def get_queryset(self, request):
        qs = VehicleDocument.objects.filter(company=request.company).select_related("vehicle").order_by("expires_on")
        today, soon = self._window(request)
        f = request.GET.get("filter", "")
        if f == "EXPIRED":
            qs = qs.filter(expires_on__lt=today)
        elif f == "TO_RENEW":
            qs = qs.filter(expires_on__gte=today, expires_on__lt=soon)
        return qs

    def filter_spec(self):
        return None, []  # l'état est calculé depuis la date d'expiration

    def list_context(self, request):
        cur = request.GET.get("filter", "")
        today, soon = self._window(request)
        base = VehicleDocument.objects.filter(company=request.company)
        ctx = super().list_context(request)
        ctx["filters"] = [{"v": "", "label": "Tout", "n": None, "on": cur == ""},
                          {"v": "EXPIRED", "label": "Expirés", "n": base.filter(expires_on__lt=today).count(),
                           "on": cur == "EXPIRED"},
                          {"v": "TO_RENEW", "label": "À renouveler",
                           "n": base.filter(expires_on__gte=today, expires_on__lt=soon).count(), "on": cur == "TO_RENEW"}]
        return ctx

    def status_label(self, o):
        return o.state_label

    def label(self, o):
        return str(o)


class BreakdownForm(FleetForm):
    ui = {"vehicle": {"span": 2}, "diagnosed_on": {"span": 2}, "fixed_on": {"span": 2}, "description": {"span": 6}}

    class Meta:
        model = Breakdown
        fields = ["vehicle", "diagnosed_on", "fixed_on", "description"]
        widgets = {"diagnosed_on": forms.DateInput(attrs={"type": "date"}), "fixed_on": forms.DateInput(attrs={"type": "date"}),
                   "description": forms.Textarea(attrs={"rows": 3})}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["vehicle"].queryset = Vehicle.objects.filter(company=self.company)

    def clean(self):
        d = super().clean()
        if d.get("fixed_on") and d.get("diagnosed_on") and d["fixed_on"] < d["diagnosed_on"]:
            self.add_error("fixed_on", "Le dépannage ne peut précéder le diagnostic")
        return d


def _fix(o, note, request):
    o.status, o.fixed_on = Breakdown.FIXED, o.fixed_on or timezone.localdate()
    o.save(update_fields=["status", "fixed_on"])
    bk_emit("pannes", "update", obj=o, label="Panne traitée")


def _reopen(o, note, request):
    o.status = Breakdown.OPEN
    o.save(update_fields=["status"])
    bk_emit("pannes", "update", obj=o, label="Panne rouverte")


class BreakdownScreen(BkScreen):
    id, menu, title, base, function = "bk-pannes", "t-conf", "Pannes", "transport/configuration/pannes", "pannes"
    model, form_class = Breakdown, BreakdownForm
    status_field = "status"
    status_styles = {"OPEN": "out", "FIXED": "solid"}
    search_fields = ["vehicle__plate", "description"]
    columns = [Col("vehicle", "Véhicule", "code", value=lambda o: o.vehicle.plate, sort="vehicle__plate"),
               Col("description", "Description", "wrap"), Col("diagnosed_on", "Diagnostic", "date", sort="diagnosed_on"),
               Col("fixed_on", "Dépannage", "date"), Col("status", "État", "status")]
    transitions = [Transition("fix", "Marquer traitée", "check", ["OPEN"], _fix, ".edit"),
                   Transition("reopen", "Invalider", "undo", ["FIXED"], _reopen, ".edit")]

    def get_queryset(self, request):
        return Breakdown.objects.filter(company=request.company).select_related("vehicle")

    def perform_save(self, request, form, is_new):
        o = form.save(commit=False)
        if is_new:
            o.company = request.company
        if o.fixed_on:
            o.status = Breakdown.FIXED
        o.save()
        bk_emit("pannes", "create" if is_new else "edit", obj=o, label=f"Panne {o.vehicle.plate}")
        return o


class CrewForm(FleetForm):
    ui = {"name": {"span": 3, "upper": True}, "sex": {"span": 3, "kind": "seg"}, "role": {"span": 2}, "phone": {"span": 2},
          "id_number": {"span": 2}, "licence_number": {"span": 3, "help": "Obligatoire pour un chauffeur (type ou poste historique)."}, "status": {"span": 3, "kind": "seg"},
          "address": {"span": 6}}

    class Meta:
        model = CrewMember
        fields = ["name", "sex", "crew_type", "branch", "role", "phone", "id_number", "licence_number", "status", "address"]
        widgets = {"address": forms.Textarea(attrs={"rows": 2})}

    def __init__(self, *args, **kwargs):
        # Driver type IDs belong to this form's company, never the shared class hints.
        self.ui = {name: dict(hint) for name, hint in self.ui.items()}
        super().__init__(*args, **kwargs)
        driver_ids = self.fields["crew_type"].queryset.filter(is_driver=True).values_list("pk", flat=True)
        conditions = ["crew_type=" + "|".join(str(pk) for pk in driver_ids)] if driver_ids else []
        conditions.append("crew_type=&&role=DRIVER")
        self.ui["licence_number"]["req_if"] = "||".join(conditions)

    def clean(self):
        d = super().clean()
        if ((d["crew_type"].is_driver if d.get("crew_type") else d.get("role") == CrewMember.DRIVER) and not d.get("licence_number")):
            self.add_error("licence_number", "Permis obligatoire pour un chauffeur")
        return d


class CrewScreen(BkScreen):
    id, menu, title, base, function = "bk-personnels", "t-conf", "Personnels navigants", "transport/configuration/personnels", "personnels"
    model, form_class = CrewMember, CrewForm
    status_field = "status"
    status_styles = {"ACTIVE": "solid", "INACTIVE": "mute"}
    filter_field = "role"
    filter_values = CrewMember.ROLES
    search_fields = ["name", "phone", "licence_number"]
    columns = [Col("name", "Nom", sort="name"),
               Col("role", "Poste", "chip", value=lambda o: str(o.crew_type) if o.crew_type_id else o.get_role_display()),
               Col("branch", "Agence"), Col("phone", "Téléphone"),
               Col("licence_number", "Permis"), Col("status", "Statut", "status")]

    def perform_save(self, request, form, is_new):
        o = form.save(commit=False)
        o.name = o.name.upper()
        if is_new:
            o.company = request.company
        o.save()
        bk_emit("personnels", "create" if is_new else "edit", obj=o, label=f"Personnel {o.name}")
        return o


SCREENS = [PartnerScreen(), VehicleScreen(), DocumentScreen(), BreakdownScreen(), CrewScreen()]
