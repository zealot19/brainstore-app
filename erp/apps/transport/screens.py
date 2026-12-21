"""G-Booking › Configuration : plans, stations, catégories, natures, types,
trajets, tarifs, commissions, frais de route, types d'opération."""
import json

from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.shortcuts import render
from django.urls import path, reverse

from apps.core.errors import BusinessError
from apps.transport import forms as F
from apps.transport.models import Fare, FareClass, OperationType, ParcelNature, ParcelType, Route, RouteStop, SeatMap, Station, TimeBand, VoyageType, LoyaltyRule
from apps.transport.services import bk_emit, check_fare, default_layout, save_layout
from apps.trips.models import CommissionRule, RoadFeeRule
from apps.ui.crud import Action, Col, CrudScreen, done, is_fetch

YES = lambda v: v  # noqa: E731


class BkScreen(CrudScreen):
    """Écran G-Booking : privilèges BOOKING.<fonction>.*, traçage systématique."""
    module = "BOOKING"
    status_field = None

    def perform_save(self, request, form, is_new):
        obj = form.save(commit=False)
        if is_new:
            obj.company = request.company
        obj.save()
        form.save_m2m()
        bk_emit(self.function, "create" if is_new else "edit", obj=obj,
                label=f"{'Création' if is_new else 'Modification'} · {self.label(obj)}")
        return obj

    def perform_delete(self, request, obj):
        bk_emit(self.function, "delete", obj=obj, label=f"Suppression · {self.label(obj)}")
        obj.soft_delete()

    def check_code(self, request, obj, model, field="code", error="CODE_EXISTS", **extra):
        val = getattr(obj, field)
        if model.objects.filter(company=request.company, **{field: val}, **extra).exclude(pk=obj.pk).exists():
            raise BusinessError(error, field=field)


class SeatMapScreen(BkScreen):
    id, menu, title, base, function = "bk-plans", "t-conf", "Plans des bus", "transport/configuration/plans", "plans"
    model, form_class = SeatMap, F.SeatMapForm
    search_fields = ["code", "label"]
    columns = [Col("code", "Code", "code", sort="code"), Col("label", "Libellé", sort="label"),
               Col("seats_count", "Sièges", "num", sort="seats_count"), Col("n_vehicles", "Véhicules", "num")]
    row_actions = [Action("draw", "Dessiner le plan", "grid", "sheet", lambda s, o: reverse("bk-plans-editor", args=[o.pk]),
                          priv=".edit")]

    def get_queryset(self, request):
        return SeatMap.objects.filter(company=request.company).annotate(
            n_vehicles=Count("vehicles", filter=Q(vehicles__is_deleted=False))).order_by("code")

    def label(self, o):
        return o.label

    def can_delete(self, o):
        from apps.trips.models import Trip
        if o.vehicles.exists() or Trip.objects.filter(seat_map=o).exists():
            return False, "Plan utilisé par des véhicules ou des voyages"
        return True, ""

    def perform_save(self, request, form, is_new):
        obj = form.save(commit=False)
        obj.code = obj.code.upper()
        if is_new:
            obj.company = request.company
            obj.layout = default_layout(form.cleaned_data.get("seats") or 70)
            obj.normalize()
        self.check_code(request, obj, SeatMap)
        obj.save()
        bk_emit("plans", "create" if is_new else "edit", obj=obj, label=f"Plan {obj.code} · {obj.seats_count} sièges")
        return obj

    def extra_urls(self):
        return [path(f"{self.base}/<uuid:pk>/plan/", login_required(self.editor_view), name=f"{self.id}-editor")]

    def editor_view(self, request, pk):
        self.need(request, ".edit")
        o = self.get_object(request, pk)
        if request.method == "POST":
            try:
                save_layout(o, json.loads(request.POST.get("layout", "[]")))
            except (ValueError, BusinessError) as e:
                from django.http import JsonResponse
                return JsonResponse({"error": getattr(e, "message", "Plan invalide")}, status=400)
            return done(request, self.url("list", flash=o.pk), f"Plan enregistré · {o.seats_count} sièges", "grid")
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        return render(request, "transport/seat_editor.html", {"o": o, "layout": o.layout})


class StationScreen(BkScreen):
    id, menu, title, base, function = "bk-stations", "t-conf", "Stations", "transport/configuration/stations", "stations"
    model, form_class = Station, F.StationForm
    search_fields = ["code", "label", "address"]
    columns = [Col("code", "Code", "code", sort="code"), Col("label", "Libellé", sort="label"),
               Col("branch", "Agence", value=lambda o: o.branch.name if o.branch else "—"),
               Col("gps", "GPS", value=lambda o: f"{o.latitude}, {o.longitude}" if o.latitude is not None else "—")]

    def label(self, o):
        return o.label

    def perform_save(self, request, form, is_new):
        obj = form.save(commit=False)
        obj.code = obj.code.upper()
        if is_new:
            obj.company = request.company
        self.check_code(request, obj, Station)
        obj.save()
        bk_emit("stations", "create" if is_new else "edit", obj=obj, label=f"Station {obj.code}")
        return obj

    def can_delete(self, o):
        if Route.objects.filter(Q(from_station=o) | Q(to_station=o)).exists() or RouteStop.objects.filter(station=o).exists():
            return False, "Station utilisée par des trajets"
        return True, ""


class SimpleCodeScreen(BkScreen):
    search_fields = ["code", "label"]
    columns = [Col("code", "Code", "code", sort="code"), Col("label", "Libellé", sort="label")]

    def label(self, o):
        return o.label

    def perform_save(self, request, form, is_new):
        obj = form.save(commit=False)
        if is_new:
            obj.company = request.company
        self.check_code(request, obj, self.model)
        obj.save()
        bk_emit(self.function, "create" if is_new else "edit", obj=obj, label=f"{self.title} · {obj.code}")
        return obj


class FareClassScreen(SimpleCodeScreen):
    id, menu, title, base, function = "bk-categories", "t-conf", "Catégories tarifaires", "transport/configuration/categories", "categories"
    model, form_class = FareClass, F.FareClassForm

    def can_delete(self, o):
        from apps.trips.models import Trip
        if Fare.objects.filter(fare_class=o).exists() or Trip.objects.filter(fare_class=o).exists():
            return False, "Catégorie utilisée"
        return True, ""


class NatureScreen(SimpleCodeScreen):
    id, menu, title, base, function = "bk-natures", "t-conf", "Natures des colis", "transport/configuration/natures", "natures"
    model, form_class = ParcelNature, F.NatureForm


class ParcelTypeScreen(BkScreen):
    id, menu, title, base, function = "bk-types", "t-conf", "Types de colis et bagages", "transport/configuration/types", "typescolis"
    model, form_class = ParcelType, F.ParcelTypeForm
    search_fields = ["code", "label"]
    filter_field = "applies_to"
    filter_values = [("ALL", "Tous"), ("PARCEL", "Colis"), ("BAGGAGE", "Bagage")]
    columns = [Col("code", "Code", "code", sort="code"), Col("label", "Libellé", sort="label"),
               Col("applies_to", "S'applique à", "chip"), Col("min_price", "Minimum", "money", sort="min_price"),
               Col("max_price", "Maximum", "money", sort="max_price"), Col("is_default", "Par défaut", "bool")]

    def label(self, o):
        return o.label

    def perform_save(self, request, form, is_new):
        obj = form.save(commit=False)
        obj.code = obj.code.upper()
        if is_new:
            obj.company = request.company
        self.check_code(request, obj, ParcelType)
        if obj.is_default:
            for other in ParcelType.objects.filter(company=request.company, applies_to=obj.applies_to, is_default=True).exclude(pk=obj.pk):
                other.is_default = False
                other.save(update_fields=["is_default"])
        obj.save()
        bk_emit("typescolis", "create" if is_new else "edit", obj=obj, label=f"Type {obj.code}")
        return obj


class RouteScreen(BkScreen):
    id, menu, title, base, function = "bk-trajets", "t-conf", "Trajets", "transport/configuration/trajets", "trajets"
    model, form_class = Route, F.RouteForm
    search_fields = ["code", "label"]
    columns = [Col("code", "Code", "code", sort="code"), Col("label", "Libellé", sort="label"),
               Col("distance_km", "Kilométrage", "num", sort="distance_km"),
               Col("stops", "Escales", "wrap", value=lambda o: " · ".join(s.short for s in o.stop_stations()) or "Direct")]
    form_template = "transport/route_form.html"

    def label(self, o):
        return o.label

    def perform_save(self, request, form, is_new):
        obj = form.save(commit=False)
        obj.code = obj.code.upper()
        if is_new:
            obj.company = request.company
        self.check_code(request, obj, Route)
        obj.save()
        chosen = {s.pk: s for s in form.cleaned_data.get("stops") or []}
        order = [x for x in request.POST.get("stops_order", "").split(",") if x]
        ids = [o for o in order if o in {str(k) for k in chosen}] + [str(k) for k in chosen if str(k) not in order]
        obj.stops.all().delete()
        for i, sid in enumerate(ids, 1):
            RouteStop.objects.create(route=obj, station_id=sid, position=i)
        bk_emit("trajets", "create" if is_new else "edit", obj=obj, label=f"Trajet {obj.code}")
        return obj

    def can_delete(self, o):
        if o.trips.exists() or o.fares.exists():
            return False, "Trajet utilisé par des voyages ou des tarifs"
        return True, ""


class FareScreen(BkScreen):
    id, menu, title, base, function = "bk-tarifs", "t-conf", "Tarification", "transport/configuration/tarifs", "tarifs"
    model, form_class = Fare, F.FareForm
    search_fields = ["route__code", "to_station__label", "fare_class__code"]
    columns = [Col("route", "Trajet", "code", value=lambda o: o.route.code, sort="route__code"),
               Col("from_station", "Départ", value=lambda o: o.from_station.short),
               Col("to_station", "Destination", value=lambda o: o.to_station.short, sort="to_station__label"),
               Col("fare_class", "Catégorie", "chip", value=lambda o: o.fare_class.code),
               Col("trip_type", "Type"), Col("price", "Tarif", "money", sort="price"),
               Col("currency", "Devise"), Col("valid_from", "Du", "date"), Col("valid_to", "Au", "date"),
               Col("transit_fee", "Transit", "money"), Col("active", "Actif", "bool")]

    def get_queryset(self, request):
        return Fare.objects.filter(company=request.company).select_related("route", "from_station", "to_station", "fare_class")

    def filter_spec(self):
        return "fare_class__code", []

    def list_context(self, request):
        ctx = super().list_context(request)
        codes = list(FareClass.objects.filter(company=request.company).values_list("code", flat=True))
        cur = request.GET.get("filter", "")
        ctx["filters"] = [{"v": "", "label": "Tout", "n": None, "on": cur == ""}] + [
            {"v": c, "label": c, "n": Fare.objects.filter(company=request.company, fare_class__code=c).count(), "on": cur == c}
            for c in codes]
        return ctx

    def label(self, o):
        return f"{o.route.code} → {o.to_station.short} · {o.fare_class.code}"

    def initial(self, request, source=None):
        if source is not None:
            return super().initial(request, source)
        return {"trip_type": "ONE_WAY", "active": True}

    def perform_save(self, request, form, is_new):
        obj = form.save(commit=False)
        if is_new:
            obj.company = request.company
        if not obj.from_station_id:
            obj.from_station = obj.route.from_station
        check_fare(obj)
        obj.save()
        bk_emit("tarifs", "create" if is_new else "edit", obj=obj, label=f"Tarif {self.label(obj)} · {obj.price}")
        return obj


def _rule_cols(extra):
    return [Col("route", "Trajet", value=lambda o: o.route.code if o.route_id else "Tous"),
            Col("fare_class", "Catégorie", value=lambda o: o.fare_class.code if o.fare_class_id else "Tous"),
            Col("partner", "Partenaire", value=lambda o: o.partner.code if o.partner_id else "Tous"),
            Col("vehicle", "Véhicule", value=lambda o: o.vehicle.plate if o.vehicle_id else "Tous"),
            Col("priority", "Priorité", "num", sort="priority")] + extra


class CommissionScreen(BkScreen):
    id, menu, title, base, function = "bk-commissions", "t-conf", "Commissions", "transport/configuration/commissions", "commissions"
    model, form_class = CommissionRule, F.CommissionForm
    columns = _rule_cols([Col("rate", "Taux", value=lambda o: f"{o.rate:g} %"), Col("active", "Actif", "bool")])

    def label(self, o):
        return f"Commission {o.rate:g} % · priorité {o.priority}"


class RoadFeeScreen(BkScreen):
    id, menu, title, base, function = "bk-frais", "t-conf", "Frais de route", "transport/configuration/frais-de-route", "fraisroute"
    model, form_class = RoadFeeRule, F.RoadFeeForm
    columns = [Col("fee_type", "Type de frais", "code", value=lambda o: o.fee_type.code)] + _rule_cols(
        [Col("amount", "Montant", "money", sort="amount"), Col("active", "Actif", "bool")])

    def label(self, o):
        return f"{o.fee_type.label} · {o.amount}"


class OperationTypeScreen(BkScreen):
    id, menu, title, base, function = "bk-typesop", "t-conf", "Types d'opération", "transport/configuration/types-operation", "typesop"
    model, form_class = OperationType, F.OperationTypeForm
    search_fields = ["code", "label", "gl_account"]
    filter_field = "group"
    filter_values = OperationType.GROUPS
    columns = [Col("kind", "Type", "chip"), Col("group", "Groupe"), Col("code", "Code", "code", sort="code"),
               Col("label", "Libellé", sort="label"), Col("gl_account", "Compte", "code"),
               Col("default_amount", "Montant par défaut", "money"), Col("receipt_required", "Pièce requise", "bool"),
               Col("active", "Actif", "bool")]

    def label(self, o):
        return o.label

    def can_delete(self, o):
        return (False, "Type système") if o.is_system else (True, "")

    def perform_save(self, request, form, is_new):
        obj = form.save(commit=False)
        obj.code = obj.code.upper()
        if is_new:
            obj.company = request.company
        self.check_code(request, obj, OperationType, group=obj.group)
        obj.save()
        bk_emit("typesop", "create" if is_new else "edit", obj=obj, label=f"Type d'opération {obj.code}")
        return obj


SCREENS = [SeatMapScreen(), StationScreen(), FareClassScreen(), NatureScreen(), ParcelTypeScreen(), RouteScreen(),
           FareScreen(), CommissionScreen(), RoadFeeScreen(), OperationTypeScreen()]


class TimeBandScreen(SimpleCodeScreen):
    id, menu, title, base, function = "bk-plages", "t-conf", "Plages horaires", "transport/configuration/plages-horaires", "plages"
    model, form_class = TimeBand, F.TimeBandForm
    columns = SimpleCodeScreen.columns + [Col("start_time", "Début"), Col("end_time", "Fin"), Col("display_order", "Ordre", "num")]


class VoyageTypeScreen(SimpleCodeScreen):
    id, menu, title, base, function = "bk-typesvoyage", "t-conf", "Types de voyage", "transport/configuration/types-voyage", "typesvoyage"
    model, form_class = VoyageType, F.VoyageTypeForm
    columns = SimpleCodeScreen.columns + [Col("is_default", "Par défaut", "bool"), Col("active", "Actif", "bool")]

    def perform_save(self, request, form, is_new):
        from apps.tenancy import db as transaction
        with transaction.atomic():
            # Lock company to serialize simultaneous changes to the default.
            from apps.core.models import Company
            Company.objects.select_for_update().get(pk=request.company.pk)
            if form.cleaned_data.get("is_default"):
                VoyageType.objects.filter(company=request.company, is_default=True).exclude(pk=form.instance.pk).update(is_default=False)
            return super().perform_save(request, form, is_new)


class LoyaltyRuleScreen(BkScreen):
    id, menu, title, base, function = "bk-reglesfidelite", "t-conf", "Règles de fidélité", "transport/configuration/regles-fidelite", "reglesfidelite"
    model, form_class = LoyaltyRule, F.LoyaltyRuleForm
    search_fields = ["label", "gift_label"]
    columns = [Col("label", "Libellé"), Col("valid_from", "Du", "date"), Col("valid_to", "Au", "date"),
               Col("points_one_way", "Aller simple", "num"), Col("points_return", "Aller-retour", "num"),
               Col("points_for_gift", "Seuil cadeau", "num"), Col("priority", "Priorité", "num"), Col("active", "Actif", "bool")]

    def label(self, obj):
        return obj.label


SCREENS += [TimeBandScreen(), VoyageTypeScreen(), LoyaltyRuleScreen()]
