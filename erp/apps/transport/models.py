"""Transvia — configuration : paramétrage de la gare, stations, plans des bus,
catégories, natures et types de colis, types d'opération, trajets et tarifs."""
import re
import uuid

from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils import timezone

from apps.core.models_base import BaseModel

CODE_RE = r"^[A-Z0-9_-]+$"
TRIP_TYPES = [("ONE_WAY", "Aller simple"), ("RETURN", "Aller-retour")]


class Settings(models.Model):
    """Paramétrage du module (une ligne par société)."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.OneToOneField("core.Company", on_delete=models.CASCADE, related_name="booking_settings")
    # Numérotation
    ticket_format = models.CharField("Format n° billet", max_length=30, default="%a%n/%y")
    ticket_size = models.PositiveSmallIntegerField("Taille n° billet", default=5, validators=[MinValueValidator(3), MaxValueValidator(10)])
    baggage_format = models.CharField("Format n° bagage", max_length=30, default="%a%n/%y")
    baggage_size = models.PositiveSmallIntegerField("Taille n° bagage", default=5, validators=[MinValueValidator(3), MaxValueValidator(10)])
    parcel_format = models.CharField("Format n° colis", max_length=30, default="%a%n/%y")
    parcel_size = models.PositiveSmallIntegerField("Taille n° colis", default=5, validators=[MinValueValidator(3), MaxValueValidator(10)])
    trip_format = models.CharField("Format n° voyage", max_length=30, default="%a%n/%y")
    trip_size = models.PositiveSmallIntegerField("Taille n° voyage", default=4, validators=[MinValueValidator(3), MaxValueValidator(10)])
    customer_format = models.CharField("Format n° client", max_length=30, default="CLT-%n")
    customer_size = models.PositiveSmallIntegerField("Taille n° client", default=6, validators=[MinValueValidator(3), MaxValueValidator(10)])
    session_format = models.CharField("Format n° session", max_length=30, default="SESS%n/%y")
    session_size = models.PositiveSmallIntegerField("Taille n° session", default=3, validators=[MinValueValidator(1), MaxValueValidator(10)])
    explanation_format = models.CharField("Format n° demande d'explication", max_length=30, default="DEM%n/%y")
    explanation_size = models.PositiveSmallIntegerField("Taille n° demande", default=3, validators=[MinValueValidator(1), MaxValueValidator(10)])
    # Fidélité
    loyalty_enabled = models.BooleanField("Programme de fidélité", default=True)
    points_one_way = models.PositiveSmallIntegerField("Points par aller simple", default=2)
    points_return = models.PositiveSmallIntegerField("Points par aller-retour", default=5)
    points_for_gift = models.PositiveSmallIntegerField("Points pour un cadeau", default=100, validators=[MinValueValidator(1)])
    gift_label = models.CharField("Cadeau offert", max_length=120, default="Billet aller simple offert")
    # Archivage
    archiving_enabled = models.BooleanField("Archivage automatique", default=True)
    archive_days_trip = models.PositiveSmallIntegerField("Délai voyages (jours)", default=90, validators=[MinValueValidator(7)])
    archive_days_ticket = models.PositiveSmallIntegerField("Délai billets (jours)", default=90, validators=[MinValueValidator(7)])
    archive_days_baggage = models.PositiveSmallIntegerField("Délai bagages (jours)", default=90, validators=[MinValueValidator(7)])
    archive_days_parcel = models.PositiveSmallIntegerField("Délai colis (jours)", default=180, validators=[MinValueValidator(7)])
    # Comptes comptables
    gl_ticket = models.CharField("Recette billets", max_length=20, default="7061")
    gl_baggage = models.CharField("Recette bagages", max_length=20, default="7062")
    gl_parcel = models.CharField("Recette colis", max_length=20, default="7063")
    gl_third_party = models.CharField("Recette brute tiers", max_length=20, default="4011")
    gl_commission = models.CharField("Commission", max_length=20, default="6324")
    gl_retention = models.CharField("Retenue", max_length=20, default="7068")
    gl_surplus = models.CharField("Excédent de caisse", max_length=20, default="7581")
    gl_shortage = models.CharField("Manquant de caisse", max_length=20, default="6581")
    # Caisse
    label_session_open = models.CharField("Libellé ouverture", max_length=80, default="Ouverture de caisse")
    label_session_close = models.CharField("Libellé fermeture", max_length=80, default="Fermeture de caisse")
    surplus_tolerance = models.PositiveIntegerField("Excédent toléré (XAF)", default=2000)
    shortage_tolerance = models.PositiveIntegerField("Manquant toléré (XAF)", default=2000)
    explanation_due_hours = models.PositiveSmallIntegerField("Délai de réponse (h)", default=48, validators=[MinValueValidator(1), MaxValueValidator(720)])
    max_pending_explanations = models.PositiveSmallIntegerField("Demandes max avant blocage de la caisse", default=3, validators=[MinValueValidator(1)])
    subject_surplus = models.CharField("Objet excédent", max_length=120, default="Excédent de caisse")
    subject_shortage = models.CharField("Objet manquant", max_length=120, default="Manquant de caisse")
    # Vente
    auto_print_ticket = models.BooleanField("Impression automatique du ticket", default=True)
    auto_sms = models.BooleanField("SMS automatique au client", default=False)
    ticket_expiry_days = models.PositiveSmallIntegerField("Validité du billet (jours, 0 = illimitée)", default=0)
    return_validity_days = models.PositiveSmallIntegerField("Validité du retour ouvert (jours après l’aller, 0 = illimitée)", default=90)
    return_change_fee = models.PositiveIntegerField("Frais de changement d’un retour planifié (XAF, 0 = gratuit)", default=0)
    departure_delay_hours = models.DecimalField("Délai de démarrage automatique (h)", max_digits=7, decimal_places=3, null=True, blank=True, validators=[MinValueValidator(0)], help_text="Vide : utiliser le retard toléré en minutes.")
    arrival_delay_hours = models.DecimalField("Délai d'arrêt automatique (h)", max_digits=7, decimal_places=3, default=0, validators=[MinValueValidator(0)])
    late_tolerance_minutes = models.PositiveSmallIntegerField("Retard toléré (min)", default=15)
    release_unpaid_minutes = models.PositiveSmallIntegerField("Libération des sièges non payés (min avant départ)", default=30)
    unpaid_reservations_per_trip = models.PositiveSmallIntegerField("Réservations sans paiement par voyage", default=5)
    default_transit_fee = models.PositiveIntegerField("Frais de transit par défaut (XAF)", default=500)
    free_baggage_kg = models.PositiveSmallIntegerField("Franchise bagage (kg)", default=20)
    predeparture_check_required = models.BooleanField("Contrôle avant départ obligatoire", default=True)
    driver_required = models.BooleanField("Chauffeur affecté obligatoire au départ", default=True)
    courier_vat_rate = models.DecimalField("Taux de TVA messagerie (%)", max_digits=6, decimal_places=3, default=19.25)
    # Annulation (pénalités) — grille par délai avant départ
    penalty_over_24h = models.DecimalField("Pénalité d'annulation ≥ 24 h avant départ (%)", max_digits=6, decimal_places=3, default=0)
    penalty_under_24h = models.DecimalField("Pénalité d'annulation < 24 h avant départ (%)", max_digits=6, decimal_places=3, default=10)
    penalty_after_departure = models.DecimalField("Pénalité après départ / non-partant (%)", max_digits=6, decimal_places=3, default=100)
    # Tarification des colis
    parcel_price_per_kg = models.PositiveIntegerField("Colis : prix par kg au-delà du 1er (XAF)", default=200)
    parcel_value_rate = models.DecimalField("Colis : part de la valeur déclarée (%)", max_digits=6, decimal_places=3, default=1)
    parcel_long_distance_km = models.PositiveIntegerField("Colis : seuil longue distance (km)", default=400)
    parcel_long_distance_factor = models.DecimalField("Colis : coefficient longue distance", max_digits=5, decimal_places=2, default=1.4)
    baggage_extra_piece_price = models.PositiveIntegerField("Bagage : prix par pièce supplémentaire (XAF)", default=1000)
    updated_at = models.DateTimeField(auto_now=True)
    version = models.PositiveIntegerField(default=1)

    class Meta:
        verbose_name = "Paramétrage Transvia"


class Station(BaseModel):
    branch = models.ForeignKey("core.Branch", null=True, blank=True, on_delete=models.SET_NULL, related_name="stations",
                               verbose_name="Agence")
    code = models.CharField("Code", max_length=20)
    label = models.CharField("Libellé", max_length=120)
    latitude = models.DecimalField("Latitude", max_digits=9, decimal_places=6, null=True, blank=True,
                                   validators=[MinValueValidator(-90), MaxValueValidator(90)])
    longitude = models.DecimalField("Longitude", max_digits=9, decimal_places=6, null=True, blank=True,
                                    validators=[MinValueValidator(-180), MaxValueValidator(180)])
    address = models.TextField("Adresse", blank=True)
    active = models.BooleanField("Active", default=True)

    class Meta:
        ordering = ["code"]
        constraints = [models.UniqueConstraint(fields=["company", "code"], condition=models.Q(is_deleted=False),
                                               name="uniq_station_code")]

    def __str__(self):
        return self.label

    @property
    def short(self):
        return self.label.split(" (")[0]


def parse_layout(layout):
    """Normalise une grille : cellules numérotées 1..n dans l'ordre de lecture."""
    rows, n = [], 0
    for r in layout or []:
        cells = r.split("|") if isinstance(r, str) else list(r)
        out = []
        for c in cells:
            c = str(c).strip()
            if re.fullmatch(r"\d+|S", c):
                n += 1
                out.append(str(n))
            elif c in ("C", "P", "_"):
                out.append(c)
            else:
                out.append(".")
        rows.append(out)
    return rows, n


class SeatMap(BaseModel):
    code = models.CharField("Code", max_length=20)
    label = models.CharField("Libellé", max_length=120)
    layout = models.JSONField("Plan", default=list, help_text="Rangées de cellules : n° de siège, _ allée, C chauffeur, P porte, . vide")
    seats_count = models.PositiveSmallIntegerField("Sièges", default=0)
    active = models.BooleanField("Actif", default=True)

    class Meta:
        ordering = ["code"]
        constraints = [models.UniqueConstraint(fields=["company", "code"], condition=models.Q(is_deleted=False),
                                               name="uniq_seatmap_code")]

    def __str__(self):
        return f"{self.label} ({self.seats_count} places)"

    def normalize(self):
        rows, n = parse_layout(self.layout)
        self.layout = rows
        self.seats_count = n


class FareClass(BaseModel):
    code = models.CharField("Code", max_length=20)
    label = models.CharField("Libellé", max_length=80)
    active = models.BooleanField(default=True)

    class Meta:
        ordering = ["code"]
        constraints = [models.UniqueConstraint(fields=["company", "code"], condition=models.Q(is_deleted=False),
                                               name="uniq_fareclass_code")]

    def __str__(self):
        return self.label


class ParcelNature(BaseModel):
    code = models.CharField("Code", max_length=20)
    label = models.CharField("Libellé", max_length=80)
    active = models.BooleanField(default=True)

    class Meta:
        ordering = ["code"]
        constraints = [models.UniqueConstraint(fields=["company", "code"], condition=models.Q(is_deleted=False),
                                               name="uniq_nature_code")]

    def __str__(self):
        return self.label


class ParcelType(BaseModel):
    ALL, PARCEL, BAGGAGE = "ALL", "PARCEL", "BAGGAGE"
    APPLIES = [(ALL, "Tous"), (PARCEL, "Colis"), (BAGGAGE, "Bagage")]
    code = models.CharField("Code", max_length=20)
    label = models.CharField("Libellé", max_length=120)
    label_en = models.CharField("Libellé anglais", max_length=120, blank=True)
    max_weight_kg = models.DecimalField("Poids maximal (kg)", max_digits=12, decimal_places=3, null=True, blank=True, validators=[MinValueValidator(0.001)])
    max_volume_m3 = models.DecimalField("Volume maximal (m³)", max_digits=12, decimal_places=3, null=True, blank=True, validators=[MinValueValidator(0.001)])
    applies_to = models.CharField("S'applique à", max_length=8, choices=APPLIES, default=ALL)
    min_price = models.PositiveIntegerField("Prix minimum", default=0)
    max_price = models.PositiveIntegerField("Prix maximum", default=0)
    is_default = models.BooleanField("Par défaut", default=False)
    price_editable = models.BooleanField("Prix modifiable dans la fourchette", default=True)
    description = models.TextField("Description", blank=True)
    active = models.BooleanField(default=True)

    class Meta:
        ordering = ["code"]
        constraints = [models.UniqueConstraint(fields=["company", "code"], condition=models.Q(is_deleted=False),
                                               name="uniq_parceltype_code"),
                       models.CheckConstraint(condition=models.Q(max_price__gte=models.F("min_price")),
                                              name="parceltype_min_max")]

    def __str__(self):
        return self.label

    def clamp(self, price):
        if not self.price_editable:
            return self.min_price
        hi = self.max_price or price
        return max(self.min_price, min(hi, price))


class OperationType(BaseModel):
    EXPENSE, RECEIPT = "EXPENSE", "RECEIPT"
    KINDS = [(EXPENSE, "Dépense"), (RECEIPT, "Recette")]
    GROUPS = [("TRIP", "Voyage"), ("BRANCH", "Agence"), ("VEHICLE", "Véhicule"), ("COURIER", "Messagerie"),
              ("REFUND", "Remboursement")]
    kind = models.CharField("Type", max_length=8, choices=KINDS, default=EXPENSE)
    group = models.CharField("Groupe", max_length=8, choices=GROUPS, default="BRANCH")
    code = models.CharField("Code", max_length=20)
    label = models.CharField("Libellé", max_length=120)
    gl_account = models.CharField("Compte", max_length=20, blank=True)
    default_amount = models.PositiveIntegerField("Montant par défaut", null=True, blank=True)
    receipt_required = models.BooleanField("Pièce requise", default=False)
    is_system = models.BooleanField(default=False, editable=False)
    active = models.BooleanField("Actif", default=True)

    class Meta:
        ordering = ["group", "code"]
        constraints = [models.UniqueConstraint(fields=["company", "group", "code"], condition=models.Q(is_deleted=False),
                                               name="uniq_optype_code")]

    def __str__(self):
        return self.label


class Route(BaseModel):
    code = models.CharField("Code", max_length=20)
    label = models.CharField("Libellé", max_length=120)
    distance_km = models.PositiveSmallIntegerField("Kilométrage", default=0)
    from_station = models.ForeignKey(Station, on_delete=models.PROTECT, related_name="+", verbose_name="Départ")
    to_station = models.ForeignKey(Station, on_delete=models.PROTECT, related_name="+", verbose_name="Arrivée")
    active = models.BooleanField(default=True)

    class Meta:
        ordering = ["code"]
        constraints = [models.UniqueConstraint(fields=["company", "code"], condition=models.Q(is_deleted=False),
                                               name="uniq_route_code")]

    def __str__(self):
        return f"{self.code} · {self.label}"

    def stop_stations(self):
        return [s.station for s in self.stops.select_related("station").order_by("position")]

    def destinations(self):
        """Destinations vendables : escales (dans l'ordre) + station d'arrivée."""
        return self.stop_stations() + [self.to_station]

    def serves(self, station):
        return station.pk in {s.pk for s in self.destinations()}


class RouteStop(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    route = models.ForeignKey(Route, on_delete=models.CASCADE, related_name="stops")
    station = models.ForeignKey(Station, on_delete=models.PROTECT, related_name="+")
    position = models.PositiveSmallIntegerField(default=1)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["position"]
        constraints = [models.UniqueConstraint(fields=["route", "station"], name="uniq_route_stop"),
                       models.UniqueConstraint(fields=["route", "position"], name="uniq_route_stop_pos")]


class Fare(BaseModel):
    route = models.ForeignKey(Route, on_delete=models.PROTECT, related_name="fares", verbose_name="Trajet")
    from_station = models.ForeignKey(Station, on_delete=models.PROTECT, related_name="+", verbose_name="Départ")
    to_station = models.ForeignKey(Station, on_delete=models.PROTECT, related_name="+", verbose_name="Destination")
    fare_class = models.ForeignKey(FareClass, on_delete=models.PROTECT, related_name="+", verbose_name="Catégorie")
    trip_type = models.CharField("Type de voyage", max_length=8, choices=TRIP_TYPES, default="ONE_WAY")
    currency = models.CharField("Devise", max_length=3, default="XAF")
    price = models.PositiveIntegerField("Tarif (TTC)", validators=[MinValueValidator(1)])
    vat_rate = models.DecimalField("TVA (%)", max_digits=6, decimal_places=3, default=0)
    transit_fee = models.PositiveIntegerField("Frais de transit", default=0)
    active = models.BooleanField("Actif", default=True)
    valid_from = models.DateField(null=True, blank=True)
    valid_to = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ["route__code", "to_station__code", "fare_class__code", "trip_type"]

    def __str__(self):
        return f"{self.route.code} → {self.to_station.code} · {self.fare_class.code} · {self.price}"


class DatedRule(BaseModel):
    valid_from = models.DateField("Valide à partir du", null=True, blank=True)
    valid_to = models.DateField("Valide jusqu'au", null=True, blank=True)

    class Meta:
        abstract = True

    def clean(self):
        super().clean()
        if self.valid_from and self.valid_to and self.valid_to < self.valid_from:
            raise ValidationError({"valid_to": "La fin doit suivre le début"})


class TimeBand(BaseModel):
    code = models.CharField("Code", max_length=20)
    label = models.CharField("Libellé", max_length=120)
    start_time = models.TimeField("Début")
    end_time = models.TimeField("Fin")
    display_order = models.PositiveSmallIntegerField("Ordre", default=0)
    active = models.BooleanField("Actif", default=True)

    class Meta:
        ordering = ["display_order", "start_time", "code"]
        constraints = [models.UniqueConstraint(fields=["company", "code"], condition=models.Q(is_deleted=False), name="uniq_timeband_code")]

    def __str__(self):
        return self.label

    def contains(self, value):
        if self.start_time <= self.end_time:
            return self.start_time <= value <= self.end_time
        return value >= self.start_time or value <= self.end_time


class VoyageType(BaseModel):
    code = models.CharField("Code", max_length=20)
    label = models.CharField("Libellé", max_length=120)
    is_default = models.BooleanField("Par défaut", default=False)
    active = models.BooleanField("Actif", default=True)

    class Meta:
        ordering = ["code"]
        constraints = [models.UniqueConstraint(fields=["company", "code"], condition=models.Q(is_deleted=False), name="uniq_voyagetype_code")]

    def __str__(self):
        return self.label

    def save(self, *args, **kwargs):
        from apps.tenancy import db as transaction
        from apps.core.models import Company
        with transaction.atomic():
            if self.company_id and self.is_default:
                Company.objects.select_for_update().get(pk=self.company_id)
                VoyageType.objects.filter(company_id=self.company_id, is_default=True).exclude(pk=self.pk).update(is_default=False)
            super().save(*args, **kwargs)


class LoyaltyRule(DatedRule):
    label = models.CharField("Libellé", max_length=120)
    points_one_way = models.PositiveSmallIntegerField("Points aller simple", default=2)
    points_return = models.PositiveSmallIntegerField("Points aller-retour", default=5)
    points_for_gift = models.PositiveSmallIntegerField("Seuil cadeau", default=100, validators=[MinValueValidator(1)])
    gift_label = models.CharField("Cadeau", max_length=120, default="Billet aller simple offert")
    priority = models.PositiveSmallIntegerField("Priorité", default=1, help_text="La plus petite priorité gagne, puis le début le plus récent.")
    active = models.BooleanField("Actif", default=True)

    class Meta:
        ordering = ["priority", "-valid_from", "label", "id"]

    def __str__(self):
        return self.label
