"""Voyages : règles par critères (commissions, frais de route), grille horaire,
voyages (cycle de vie), contrôle avant départ, journal des événements."""
import uuid

from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils import timezone

from apps.core.models_base import BaseModel

RATE = [MinValueValidator(0), MaxValueValidator(100)]


class RuleCriteria(BaseModel):
    """Critères optionnels (vide = « Tous ») partagés par les règles."""
    route = models.ForeignKey("transport.Route", null=True, blank=True, on_delete=models.CASCADE, related_name="+",
                              verbose_name="Trajet")
    from_station = models.ForeignKey("transport.Station", null=True, blank=True, on_delete=models.CASCADE,
                                     related_name="+", verbose_name="Départ")
    to_station = models.ForeignKey("transport.Station", null=True, blank=True, on_delete=models.CASCADE,
                                   related_name="+", verbose_name="Arrivée")
    fare_class = models.ForeignKey("transport.FareClass", null=True, blank=True, on_delete=models.CASCADE,
                                   related_name="+", verbose_name="Catégorie")
    partner = models.ForeignKey("fleet.Partner", null=True, blank=True, on_delete=models.CASCADE, related_name="+",
                                verbose_name="Partenaire")
    seat_map = models.ForeignKey("transport.SeatMap", null=True, blank=True, on_delete=models.CASCADE,
                                 related_name="+", verbose_name="Plan de bus")
    vehicle = models.ForeignKey("fleet.Vehicle", null=True, blank=True, on_delete=models.CASCADE, related_name="+",
                                verbose_name="Véhicule")
    priority = models.PositiveSmallIntegerField("Priorité", default=1, validators=[MinValueValidator(1)],
                                                help_text="1 = la plus forte.")
    active = models.BooleanField("Actif", default=True)

    CRITERIA = ["route", "from_station", "to_station", "fare_class", "partner", "seat_map", "vehicle"]

    class Meta:
        abstract = True

    @property
    def specificity(self):
        return sum(1 for c in self.CRITERIA if getattr(self, c + "_id"))


class CommissionRule(RuleCriteria):
    rate = models.DecimalField("Taux", max_digits=6, decimal_places=3, validators=RATE)

    class Meta:
        ordering = ["priority"]


class RoadFeeRule(RuleCriteria):
    fee_type = models.ForeignKey("transport.OperationType", on_delete=models.PROTECT, related_name="+",
                                 verbose_name="Type de frais")
    amount = models.PositiveIntegerField("Montant")

    class Meta:
        ordering = ["fee_type__code", "priority"]


WEEKDAYS = [(1, "Lundi"), (2, "Mardi"), (3, "Mercredi"), (4, "Jeudi"), (5, "Vendredi"), (6, "Samedi"), (7, "Dimanche")]


class ScheduleSlot(BaseModel):
    time_band = models.ForeignKey("transport.TimeBand", null=True, blank=True, on_delete=models.PROTECT, related_name="+", verbose_name="Plage horaire")
    voyage_type = models.ForeignKey("transport.VoyageType", null=True, blank=True, on_delete=models.PROTECT, related_name="+", verbose_name="Type opérationnel")
    valid_from = models.DateField("Valide à partir du", null=True, blank=True)
    valid_to = models.DateField("Valide jusqu'au", null=True, blank=True)

    route = models.ForeignKey("transport.Route", on_delete=models.PROTECT, related_name="+", verbose_name="Trajet")
    fare_class = models.ForeignKey("transport.FareClass", on_delete=models.PROTECT, related_name="+", verbose_name="Catégorie")
    seat_map = models.ForeignKey("transport.SeatMap", on_delete=models.PROTECT, related_name="+", verbose_name="Plan")
    vehicle = models.ForeignKey("fleet.Vehicle", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                verbose_name="Véhicule")
    weekdays = models.JSONField("Jours", default=list)
    departs_at = models.TimeField("Départ")
    arrives_at = models.TimeField("Arrivée")
    status = models.CharField("Statut", max_length=8, choices=[("ACTIVE", "Actif"), ("INACTIVE", "Inactif")], default="ACTIVE")
    crew = models.ManyToManyField("fleet.CrewMember", blank=True, related_name="+", verbose_name="Personnels")

    class Meta:
        ordering = ["route__code", "departs_at"]

    def __str__(self):
        return f"{self.route.code} · {self.departs_at:%H:%M}"

    @property
    def weekdays_label(self):
        d = dict(WEEKDAYS)
        return ", ".join(d[int(x)][:3].lower() + "." for x in sorted(int(x) for x in self.weekdays or []))


class Trip(BaseModel):
    time_band = models.ForeignKey("transport.TimeBand", null=True, blank=True, on_delete=models.PROTECT, related_name="+", verbose_name="Plage horaire")
    voyage_type = models.ForeignKey("transport.VoyageType", null=True, blank=True, on_delete=models.PROTECT, related_name="+", verbose_name="Type opérationnel")
    revenue_rates = models.JSONField(default=dict, blank=True, editable=False)

    SCHEDULED, DEPARTED, ARRIVED, SUSPENDED, CANCELLED = "SCHEDULED", "DEPARTED", "ARRIVED", "SUSPENDED", "CANCELLED"
    STATUS = [(SCHEDULED, "En attente"), (DEPARTED, "Démarré"), (ARRIVED, "Arrivé"), (SUSPENDED, "Suspendu"),
              (CANCELLED, "Annulé")]
    OPEN_FOR_SALE = (SCHEDULED,)
    MODES = [("AUTO", "Automatique"), ("MANUAL", "Manuel")]

    branch = models.ForeignKey("core.Branch", null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
    number = models.CharField("N° voyage", max_length=30, blank=True)
    code = models.CharField("Code", max_length=30, blank=True)
    route = models.ForeignKey("transport.Route", on_delete=models.PROTECT, related_name="trips", verbose_name="Trajet")
    fare_class = models.ForeignKey("transport.FareClass", on_delete=models.PROTECT, related_name="+", verbose_name="Catégorie")
    schedule_slot = models.ForeignKey(ScheduleSlot, null=True, blank=True, on_delete=models.SET_NULL, related_name="trips")
    seat_map = models.ForeignKey("transport.SeatMap", on_delete=models.PROTECT, related_name="+", verbose_name="Plan")
    vehicle = models.ForeignKey("fleet.Vehicle", null=True, blank=True, on_delete=models.PROTECT, related_name="trips",
                                verbose_name="Véhicule")
    seat_layout = models.JSONField(default=list, editable=False)  # instantané du plan
    seats_count = models.PositiveSmallIntegerField(default=0, editable=False)
    departs_at = models.DateTimeField("Départ")
    arrives_at = models.DateTimeField("Arrivée")
    status = models.CharField("Statut", max_length=10, choices=STATUS, default=SCHEDULED)
    status_mode = models.CharField("Statut", max_length=6, choices=MODES, default="MANUAL")
    road_fee_mode = models.CharField("Frais de route", max_length=6, choices=MODES, default="MANUAL")
    road_fee_treasury = models.ForeignKey("treasury.Treasury", null=True, blank=True, on_delete=models.SET_NULL,
                                          related_name="+", verbose_name="Caisse des frais de route")
    seats_on_sale = models.PositiveSmallIntegerField("Places en vente", default=0)
    reservations_allowed = models.PositiveSmallIntegerField("Réservations sans paiement", default=5)
    blocked_seats = models.JSONField("Sièges bloqués", default=list, blank=True)
    seat_assignment = models.CharField("Attribution des sièges", max_length=6, choices=[("MANUAL", "Manuel"), ("AUTO", "Automatique")],
                                       default="MANUAL")
    retention_rate = models.DecimalField("Taux retenu", max_digits=6, decimal_places=3, null=True, blank=True, validators=RATE)
    delay_minutes = models.PositiveSmallIntegerField(null=True, blank=True)
    delay_reason = models.TextField(blank=True)
    suspension_reason = models.TextField(blank=True)
    cancellation_reason = models.TextField(blank=True)
    started_at = models.DateTimeField(null=True, blank=True)
    arrived_at = models.DateTimeField(null=True, blank=True)
    cancelled_at = models.DateTimeField(null=True, blank=True)
    crew = models.ManyToManyField("fleet.CrewMember", blank=True, related_name="trips", verbose_name="Personnels")

    class Meta:
        ordering = ["departs_at", "route__code"]
        indexes = [models.Index(fields=["company", "departs_at"]), models.Index(fields=["vehicle", "departs_at"])]

    def __str__(self):
        return f"{self.number} · {timezone.localtime(self.departs_at):%d/%m %H:%M}"

    @property
    def is_delayed(self):
        return self.status == self.SCHEDULED and bool(self.delay_minutes)

    @property
    def display_status(self):
        return "LATE" if self.is_delayed else self.status

    @property
    def display_status_label(self):
        return "En retard" if self.is_delayed else self.get_status_display()

    @property
    def local_departure(self):
        return timezone.localtime(self.departs_at)

    @property
    def hour(self):
        return self.local_departure.strftime("%H:%M")


class PredepartureCheck(models.Model):
    COMPLIANT, NON_COMPLIANT = "COMPLIANT", "NON_COMPLIANT"
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name="checks")
    items = models.JSONField(default=dict)
    verdict = models.CharField(max_length=14, choices=[(COMPLIANT, "Conforme"), (NON_COMPLIANT, "Non conforme")])
    blocking_items = models.JSONField(default=list)
    warning_items = models.JSONField(default=list)
    checked_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    checked_at = models.DateTimeField(default=timezone.now)
    forced = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-checked_at"]


class TripEvent(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name="events")
    kind = models.CharField(max_length=30)
    note = models.TextField(blank=True)
    payload = models.JSONField(default=dict, blank=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-at"]
