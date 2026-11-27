"""Flotte : partenaires (propriétaires), véhicules, documents, pannes, personnels navigants."""
from datetime import timedelta

from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils import timezone

from apps.core.models_base import BaseModel

RATE = [MinValueValidator(0), MaxValueValidator(100)]


class Partner(BaseModel):
    PERSON, COMPANY = "PERSON", "COMPANY"
    branch = models.ForeignKey("core.Branch", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                               verbose_name="Agence")
    code = models.CharField("Code", max_length=20)
    label = models.CharField("Nom", max_length=160)
    kind = models.CharField("Type", max_length=8, choices=[(PERSON, "Physique"), (COMPANY, "Morale")], default=COMPANY)
    gl_account = models.CharField("Compte", max_length=20, blank=True)
    retention_rate = models.DecimalField("Taux retenu", max_digits=6, decimal_places=3, default=0, validators=RATE,
                                         help_text="Part conservée par la compagnie sur la recette.")
    is_own_fleet = models.BooleanField("Flotte propre (la compagnie)", default=False)
    po_box = models.CharField("Boîte postale", max_length=40, blank=True)
    phone = models.CharField("Téléphone", max_length=20, blank=True)
    email = models.EmailField("E-mail", blank=True)
    tax_id = models.CharField("NIU", max_length=20, blank=True)
    trade_register = models.CharField("RCCM", max_length=40, blank=True)
    address = models.TextField("Adresse", blank=True)

    class Meta:
        ordering = ["code"]
        constraints = [models.UniqueConstraint(fields=["company", "code"], condition=models.Q(is_deleted=False),
                                               name="uniq_partner_code")]

    def __str__(self):
        return self.label


class Vehicle(BaseModel):
    IN_SERVICE, OUT_OF_SERVICE = "IN_SERVICE", "OUT_OF_SERVICE"
    KINDS = [("STANDARD", "Classique"), ("VIP", "VIP"), ("MINIBUS", "Minibus"), ("TRUCK", "Camion")]
    plate = models.CharField("Immatriculation", max_length=20)
    name = models.CharField("Désignation", max_length=80, blank=True)
    brand = models.CharField("Marque", max_length=80, blank=True)
    kind = models.CharField("Type", max_length=10, choices=KINDS, default="STANDARD")
    fuel = models.CharField("Carburant", max_length=8, choices=[("DIESEL", "Diesel"), ("PETROL", "Essence")], default="DIESEL")
    tank_litres = models.PositiveSmallIntegerField("Réservoir", null=True, blank=True)
    partner = models.ForeignKey(Partner, on_delete=models.PROTECT, related_name="vehicles", verbose_name="Partenaire")
    seat_map = models.ForeignKey("transport.SeatMap", on_delete=models.PROTECT, related_name="vehicles", verbose_name="Plan")
    retention_rate = models.DecimalField("Taux retenu", max_digits=6, decimal_places=3, null=True, blank=True,
                                         validators=RATE, help_text="Remplace le taux du partenaire si renseigné.")
    status = models.CharField("Statut", max_length=16, choices=[(IN_SERVICE, "En service"), (OUT_OF_SERVICE, "Hors service")],
                              default=IN_SERVICE)
    out_of_service_reason = models.TextField(blank=True)
    odometer_km = models.PositiveIntegerField("Kilométrage", null=True, blank=True)

    class Meta:
        ordering = ["plate"]
        constraints = [models.UniqueConstraint(fields=["company", "plate"], condition=models.Q(is_deleted=False),
                                               name="uniq_vehicle_plate")]

    def __str__(self):
        return self.plate

    def expired_documents(self, on=None):
        on = on or timezone.localdate()
        return [d for d in self.documents.filter(kind__in=VehicleDocument.MANDATORY) if d.expires_on and d.expires_on < on]


class VehicleDocument(BaseModel):
    KINDS = [("REGISTRATION", "Carte grise"), ("INSURANCE", "Assurance"), ("INSPECTION", "Visite technique"),
             ("BLUE_CARD", "Carte bleue"), ("PATENT", "Patente"), ("TRANSPORT_LICENCE", "Licence de transport")]
    MANDATORY = ["REGISTRATION", "INSURANCE", "INSPECTION"]
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name="documents", verbose_name="Véhicule")
    kind = models.CharField("Document", max_length=20, choices=KINDS)
    number = models.CharField("N°", max_length=40)
    issued_on = models.DateField("Délivré le", null=True, blank=True)
    expires_on = models.DateField("Expire le", null=True, blank=True)

    class Meta:
        ordering = ["vehicle__plate", "kind"]

    @property
    def state(self):
        if not self.expires_on:
            return "PERMANENT"
        today = timezone.localdate()
        if self.expires_on < today:
            return "EXPIRED"
        if self.expires_on < today + timedelta(days=30):
            return "TO_RENEW"
        return "VALID"

    STATE_LABELS = {"VALID": "Valide", "TO_RENEW": "À renouveler", "EXPIRED": "Expiré", "PERMANENT": "Permanent"}

    @property
    def state_label(self):
        return self.STATE_LABELS[self.state]

    def __str__(self):
        return f"{self.get_kind_display()} · {self.vehicle.plate}"


class Breakdown(BaseModel):
    OPEN, FIXED = "OPEN", "FIXED"
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name="breakdowns", verbose_name="Véhicule")
    diagnosed_on = models.DateField("Diagnostic", default=timezone.localdate)
    fixed_on = models.DateField("Dépannage", null=True, blank=True)
    status = models.CharField("État", max_length=6, choices=[(OPEN, "Non traitée"), (FIXED, "Traitée")], default=OPEN)
    description = models.TextField("Description")

    class Meta:
        ordering = ["-diagnosed_on"]

    def __str__(self):
        return f"Panne {self.vehicle.plate} · {self.diagnosed_on:%d/%m/%Y}"


class CrewMember(BaseModel):
    DRIVER, ATTENDANT, COURIER = "DRIVER", "ATTENDANT", "COURIER"
    ROLES = [(DRIVER, "Chauffeur"), (ATTENDANT, "Convoyeur"), (COURIER, "Moto boy")]
    name = models.CharField("Nom", max_length=160)
    sex = models.CharField("Sexe", max_length=1, choices=[("M", "Masculin"), ("F", "Féminin")], default="M")
    role = models.CharField("Poste", max_length=10, choices=ROLES, default=DRIVER)
    phone = models.CharField("Téléphone", max_length=20)
    id_number = models.CharField("Pièce d'identité", max_length=40, blank=True)
    licence_number = models.CharField("Permis", max_length=40, blank=True)
    status = models.CharField("Statut", max_length=8, choices=[("ACTIVE", "Actif"), ("INACTIVE", "Inactif")], default="ACTIVE")
    address = models.TextField("Adresse", blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} ({self.get_role_display()})"
