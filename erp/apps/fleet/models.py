"""Flotte : partenaires (propriétaires), véhicules, documents, pannes, personnels navigants."""
from datetime import timedelta

from django.core.exceptions import ValidationError
from django.db.models import Q
from apps.fleet.catalog_models import (ScopedFleetModel, VehicleBrand, VehicleCategory, FuelType, TransmissionType, TractionType, VehicleTag, ParkingLocation, VehicleModel, DocumentType, InterventionType, CrewType, FleetSettings, Intervention, warning_days)

from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils import timezone

RATE = [MinValueValidator(0), MaxValueValidator(100)]


class Partner(ScopedFleetModel):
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


class Vehicle(ScopedFleetModel):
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

    code = models.CharField('Code véhicule', max_length=30, blank=True)
    color = models.CharField('Couleur', max_length=50, blank=True)
    vin = models.CharField('N° de châssis', max_length=50, blank=True)
    manufacture_year = models.PositiveSmallIntegerField('Année de fabrication', null=True, blank=True, validators=[MinValueValidator(1886), MaxValueValidator(2200)])
    registration_date = models.DateField("Date d'immatriculation", null=True, blank=True)
    brand_catalog = models.ForeignKey(VehicleBrand, verbose_name='Marque catalogue', null=True, blank=True, on_delete=models.PROTECT)
    vehicle_model = models.ForeignKey(VehicleModel, verbose_name='Modèle', null=True, blank=True, on_delete=models.PROTECT)
    category = models.ForeignKey(VehicleCategory, verbose_name='Catégorie', null=True, blank=True, on_delete=models.PROTECT)
    fuel_type = models.ForeignKey(FuelType, verbose_name='Carburant catalogue', null=True, blank=True, on_delete=models.PROTECT)
    transmission = models.ForeignKey(TransmissionType, verbose_name='Transmission', null=True, blank=True, on_delete=models.PROTECT)
    traction = models.ForeignKey(TractionType, verbose_name='Traction', null=True, blank=True, on_delete=models.PROTECT)
    parking = models.ForeignKey(ParkingLocation, verbose_name='Parking', null=True, blank=True, on_delete=models.PROTECT)
    tags = models.ManyToManyField(VehicleTag, verbose_name='Étiquettes', blank=True)
    doors = models.PositiveSmallIntegerField('Portes', null=True, blank=True)
    horsepower = models.PositiveSmallIntegerField('Puissance (ch)', null=True, blank=True)
    payload_kg = models.PositiveIntegerField('Charge utile (kg)', null=True, blank=True)
    catalog_value = models.DecimalField('Valeur catalogue', max_digits=18, decimal_places=2, null=True, blank=True, validators=[MinValueValidator(0)])
    purchase_value = models.DecimalField('Valeur d’achat', max_digits=18, decimal_places=2, null=True, blank=True, validators=[MinValueValidator(0)])
    residual_value = models.DecimalField('Valeur résiduelle', max_digits=18, decimal_places=2, null=True, blank=True, validators=[MinValueValidator(0)])
    fiscal_horsepower = models.DecimalField('Puissance fiscale', max_digits=18, decimal_places=2, null=True, blank=True, validators=[MinValueValidator(0)])
    ticket_retention_rate = models.DecimalField('Taux retenu billets', max_digits=6, decimal_places=3, null=True, blank=True, validators=RATE)
    parcel_retention_rate = models.DecimalField('Taux retenu colis', max_digits=6, decimal_places=3, null=True, blank=True, validators=RATE)
    baggage_retention_rate = models.DecimalField('Taux retenu bagages', max_digits=6, decimal_places=3, null=True, blank=True, validators=RATE)

    class Meta:
        ordering = ["plate"]
        constraints = [models.UniqueConstraint(fields=["company", "plate"], condition=models.Q(is_deleted=False),
                                               name="uniq_vehicle_plate"), models.UniqueConstraint(fields=["company", "code"], condition=Q(is_deleted=False) & ~Q(code=""), name="uniq_vehicle_code")]

    def __str__(self):
        return self.plate

    def clean(self):
        super().clean()
        if self.vehicle_model_id and self.brand_catalog_id and self.vehicle_model.brand_id != self.brand_catalog_id:
            raise ValidationError({'vehicle_model': 'Ce modèle appartient à une autre marque.'})

    def save(self, *args, **kwargs):
        if self.vehicle_model_id:
            model = self.vehicle_model
            if not self.brand_catalog_id:
                self.brand_catalog_id = model.brand_id
            for field in ('fuel_type', 'transmission', 'traction', 'doors', 'horsepower', 'payload_kg'):
                attr = field + '_id' if field in ('fuel_type', 'transmission', 'traction') else field
                if getattr(self, attr) is None:
                    setattr(self, attr, getattr(model, attr))
        if self.brand_catalog_id:
            self.brand = self.brand_catalog.label
        super().save(*args, **kwargs)

    def revenue_share(self, kind):
        field = {'TICKET': 'ticket_retention_rate', 'PARCEL': 'parcel_retention_rate', 'BAGGAGE': 'baggage_retention_rate'}[kind]
        value = getattr(self, field)
        if value is not None:
            return value
        return self.retention_rate if self.retention_rate is not None else self.partner.retention_rate

    def has_open_breakdown(self):
        return self.breakdowns.filter(status="OPEN").exists()

    def expired_documents(self, on=None):
        on = on or timezone.localdate()
        mandatory = Q(document_type__mandatory=True) | Q(document_type__isnull=True, kind__in=VehicleDocument.MANDATORY)
        return list(self.documents.filter(mandatory, expires_on__lt=on))


class VehicleDocument(ScopedFleetModel):
    KINDS = [("REGISTRATION", "Carte grise"), ("INSURANCE", "Assurance"), ("INSPECTION", "Visite technique"),
             ("BLUE_CARD", "Carte bleue"), ("PATENT", "Patente"), ("TRANSPORT_LICENCE", "Licence de transport")]
    MANDATORY = ["REGISTRATION", "INSURANCE", "INSPECTION"]
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name="documents", verbose_name="Véhicule")
    document_type = models.ForeignKey(DocumentType, verbose_name="Type configurable", null=True, blank=True, on_delete=models.PROTECT)
    kind = models.CharField("Document historique", max_length=20, choices=KINDS, blank=True)
    number = models.CharField("N°", max_length=40)
    issued_on = models.DateField("Délivré le", null=True, blank=True)
    expires_on = models.DateField("Expire le", null=True, blank=True)

    class Meta:
        ordering = ["vehicle__plate", "kind"]

    @property
    def document_label(self):
        return self.document_type.label if self.document_type_id else dict(self.KINDS).get(self.kind, self.kind)

    def get_kind_display(self):
        # Keep existing trip guards and document/report consumers useful for custom types.
        return self.document_label

    def clean(self):
        super().clean()
        errors = {}
        if not self.document_type_id and not self.kind:
            errors['kind'] = 'Choisissez un type de document.'
        if self.document_type_id and self.document_type.requires_expiration and not self.expires_on:
            errors['expires_on'] = "L'expiration est requise pour ce type."
        if self.issued_on and self.expires_on and self.expires_on <= self.issued_on:
            errors['expires_on'] = "L'expiration doit suivre la délivrance."
        if errors:
            raise ValidationError(errors)

    @property
    def state(self):
        if not self.expires_on:
            return "PERMANENT"
        today = timezone.localdate()
        if self.expires_on < today:
            return "EXPIRED"
        if self.expires_on < today + timedelta(days=warning_days(self.company_id)):
            return "TO_RENEW"
        return "VALID"

    STATE_LABELS = {"VALID": "Valide", "TO_RENEW": "À renouveler", "EXPIRED": "Expiré", "PERMANENT": "Permanent"}

    @property
    def state_label(self):
        return self.STATE_LABELS[self.state]

    def __str__(self):
        return f"{self.document_type if self.document_type_id else self.get_kind_display()} · {self.vehicle.plate}"


class Breakdown(ScopedFleetModel):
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


class CrewMember(ScopedFleetModel):
    DRIVER, ATTENDANT, COURIER = "DRIVER", "ATTENDANT", "COURIER"
    ROLES = [(DRIVER, "Chauffeur"), (ATTENDANT, "Convoyeur"), (COURIER, "Moto boy")]
    branch = models.ForeignKey("core.Branch", verbose_name="Agence", null=True, blank=True, on_delete=models.PROTECT)
    crew_type = models.ForeignKey(CrewType, verbose_name="Type de personnel", null=True, blank=True, on_delete=models.PROTECT, related_name="members")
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

    @property
    def is_driver(self):
        return self.crew_type.is_driver if self.crew_type_id else self.role == self.DRIVER

    def clean(self):
        super().clean()
        if self.is_driver and not self.licence_number:
            raise ValidationError({'licence_number': 'Permis obligatoire pour un chauffeur.'})

    def save(self, *args, **kwargs):
        if self.crew_type_id:
            if self.crew_type.is_driver:
                self.role = self.DRIVER
            elif self.role == self.DRIVER:
                self.role = self.ATTENDANT
            if kwargs.get('update_fields') is not None:
                kwargs['update_fields'] = set(kwargs['update_fields']) | {'role'}
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.crew_type if self.crew_type_id else self.get_role_display()})"
